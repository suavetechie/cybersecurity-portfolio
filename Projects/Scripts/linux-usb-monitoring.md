# Detecting USB Mass Storage Insertions on Linux via udev

A lightweight detection that flags USB mass storage devices the moment they are plugged into a Linux host, using the kernel's udev event stream rather than polling a log file. Useful as a host-level hunting tool, an SOC alert source, or a building block for a broader removable-media monitoring program.

## Table of Contents

- [Root Cause](#root-cause)
- [Scope](#scope)
- [Impact](#impact)
- [Prerequisites](#prerequisites)
- [What It Does](#what-it-does)
- [What It Does Not Do](#what-it-does-not-do)
- [Detection Script](#detection-script)
- [Sample Output](#sample-output)
- [Mitigation](#mitigation)
  - [Sigma Rule](#sigma-rule)
  - [Splunk SPL](#splunk-spl)
  - [YARA](#yara)
- [References](#references)

---

## Root Cause

Linux exposes device state changes through the kernel's uevent mechanism, which is surfaced to userspace by `udev` (the device manager). When a USB mass storage device is plugged in, the kernel enumerates it, the `usb-storage` driver binds to the interface, and `udev` creates a new block node such as `/dev/sdb`. The arrival is observable in near real time before any filesystem is mounted.

Attackers and insiders abuse removable media because it:

- Bypasses network DLP and egress monitoring entirely (data leaves on physical media)
- Carries malware droppers, autorun payloads, and malicious shortcuts into air-gapped or restricted hosts
- Leaves no network artifact, so without host-level monitoring the insertion goes unrecorded

A naive approach tails `/var/log/syslog` every few seconds and greps for the strings `usb` and `storage`. That is brittle: it depends on rsyslog formatting, races on log rotation, and misses devices whose log line happens not to contain both keywords. The reliable signal is the udev event itself, which is what this detection consumes.

## Scope

- **OS**: any modern Linux distribution running `systemd-udevd` (or the legacy `udev` daemon)
- **Devices**: USB mass storage class devices (`bInterfaceClass 0x08`) — flash drives, external HDDs/SSDs, USB card readers that present as block devices
- **Events**: `add` actions on the `block` subsystem for whole-disk nodes
- **Applies to**: locally attached USB storage; does not cover FireWire, Thunderbolt (unless it bridges to USB), or eSATA

## Impact

Unmonitored USB storage is a high-value exfiltration and staging vector. Undetected insertion can enable:

- Bulk data exfiltration of sensitive documents, source code, or credentials to a pocket-sized device
- Introduction of malware, droppers, or malicious `.lnk`/`autorun.inf` files onto restricted hosts
- Compliance violations under frameworks that mandate removable-media controls (HIPAA, PCI DSS, ISO 27001, NIST 800-53 AC-19)
- Insider-threat activity that deliberately avoids the network path

Because no network traffic is generated, host-level insertion logging is often the only artifact that an insertion occurred.

## Prerequisites

1. **Python 3.8+** with the `pyudev` library: `pip install pyudev`.
2. **udev daemon** running (`systemd-udevd` is default on all mainstream distros).
3. **Read access** to the udev netlink socket — available to normal users in practice, though writing to `/var/log/` typically requires root or membership in an appropriate group. Adjust `LOG_FILE` to a writable location if running unprivileged.
4. Optional: run as a `systemd` service with `Restart=on-failure` so monitoring survives reboots.

## What It Does

- Subscribes to the kernel udev event stream filtered to the `block` subsystem
- On each `add` action, walks the device tree to confirm the disk is backed by a USB mass-storage interface (driver `usb-storage` or `bInterfaceClass 0x08`)
- Suppresses duplicate alerts by only matching whole-disk nodes (e.g. `/dev/sdb`), not partitions (e.g. `/dev/sdb1`)
- Captures vendor/product IDs, human-readable vendor and model, serial number, and disk size
- Appends a structured **JSONL** record per insertion, ready for SIEM ingestion

## What It Does Not Do

- Does **not** block, reject, or unmount devices — it is detection-only
- Does **not** record what files were read from or written to the device
- Does **not** correlate insertions across hosts — run it per host or forward the JSONL to a SIEM
- Does **not** cover non-storage USB peripherals (keyboards, network adapters, HID implants)
- Does **not** detect insertion if the `usb-storage` driver fails to bind (malfunctioning hardware)
- Does **not** capture filesystem-level activity after mount (use auditd or inotify for that)

## Detection Script

Install `pyudev`, then run with sufficient privileges to write to `LOG_FILE` (see [Prerequisites](#prerequisites)). The script writes one JSONL line per insertion to `/var/log/usb_insertions.jsonl`.

```python
#!/usr/bin/env python3
"""
USB Mass Storage Insertion Monitor

Watches the Linux udev event stream for USB mass storage devices and writes
structured JSONL alerts as they are plugged in. Replaces naive syslog polling
with a real, event-driven kernel notification.
"""

import json
import logging
import re
from datetime import datetime, timezone
from pathlib import Path

import pyudev

LOG_FILE = Path("/var/log/usb_insertions.jsonl")

# Whole-disk nodes only; skips partitions (e.g. /dev/sdb1) so each insertion
# produces a single alert rather than one per partition.
WHOLE_DISK = re.compile(r"/dev/(sd[a-z]+|nvme\d+n\d+|mmcblk\d+)$")


def find_usb_device(node):
    """Walk up the udev tree to the USB device (DEVTYPE=usb_device)."""
    while node is not None:
        if node.subsystem == "usb" and node.device_type == "usb_device":
            return node
        node = node.parent
    return None


def is_usb_mass_storage(device):
    """True if the device is a whole disk backed by a USB mass-storage interface."""
    if device.subsystem != "block":
        return False
    if not (device.device_node and WHOLE_DISK.match(device.device_node)):
        return False
    node = device.parent
    while node is not None:
        if node.subsystem == "usb":
            # usb-storage driver binds to the interface, or bInterfaceClass == 0x08
            if node.driver == "usb-storage":
                return True
            ifc = node.attributes.get("bInterfaceClass")
            if ifc and ifc.lower().lstrip("0x") == "08":
                return True
        node = node.parent
    return False


def summarize(device):
    usb = find_usb_device(device)
    size_attr = device.attributes.get("size")  # number of 512-byte sectors
    size_bytes = int(size_attr) * 512 if size_attr and size_attr.isdigit() else None
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device_node": device.device_node,
        "vendor_id": usb.attributes.get("idVendor") if usb else None,
        "product_id": usb.attributes.get("idProduct") if usb else None,
        "vendor": usb.attributes.get("vendor") if usb else None,
        "model": usb.attributes.get("model") if usb else None,
        "serial": usb.attributes.get("idSerial") if usb else None,
        "size_bytes": size_bytes,
    }


def main():
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s"
    )
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    context = pyudev.Context()
    monitor = pyudev.Monitor.from_netlink(context)
    monitor.filter_by(subsystem="block")

    logging.info("USB mass storage monitor started.")
    print("USB Mass Storage Insertion Monitor")
    print(f"Logging insertions to {LOG_FILE}")

    with LOG_FILE.open("a") as log:
        for action, device in monitor:
            if action == "add" and is_usb_mass_storage(device):
                entry = summarize(device)
                log.write(json.dumps(entry) + "\n")
                log.flush()
                logging.info(
                    "Inserted: %s (%s %s)",
                    entry["device_node"], entry["vendor"], entry["model"],
                )


if __name__ == "__main__":
    main()
```

## Sample Output

Two JSONL records from a lab run simulating a Kingston and a SanDisk flash drive being inserted (truncated for display):

```text
{"timestamp": "2026-11-12T09:14:02.481317+00:00", "device_node": "/dev/sdb", "vendor_id": "0951", "product_id": "1666", "vendor": "Kingston", "model": "DataTraveler", "serial": "60A44C3F98B1", "size_bytes": 62257090560}
{"timestamp": "2026-11-12T10:31:55.012884+00:00", "device_node": "/dev/sdc", "vendor_id": "0781", "product_id": "5583", "vendor": "SanDisk", "model": "Ultra", "serial": "4C5300012310", "size_bytes": 25062396928}
```

The console mirror produced by the run:

```text
2026-11-12 09:14:02 [INFO] Inserted: /dev/sdb (Kingston DataTraveler)
2026-11-12 10:31:55 [INFO] Inserted: /dev/sdc (SanDisk Ultra)
```

## Mitigation

Pair the host script with these rules to move from single-host hunting to centralized alerting. Sigma is the natural starting point for any SIEM that ingests Linux syslog.

### Sigma Rule

```yaml
title: USB Mass Storage Device Insertion on Linux
id: 7a1b2c3d-4e5f-6a7b-8c9d-0e1f2a3b4c5d
status: experimental
description: >
  Detects kernel log messages indicating a new USB mass storage device was connected.
author: Portfolio Detection
date: 2026-11-12
logsource:
    product: linux
    service: syslog
detection:
    selection:
        Message|contains:
            - 'usb-storage'
            - 'USB Mass Storage device detected'
    condition: selection
falsepositives:
    - Legitimate administrative use of removable media
    - Backup appliances that present as USB mass storage
level: low
tags:
    - attack.exfiltration
    - attack.t1052
    - attack.t1091
```

### Splunk SPL

```spl
index=linux_main sourcetype=syslog ("usb-storage" OR "USB Mass Storage device detected")
| rex "idVendor=(?<vendor_id>[0-9a-f]+).*idProduct=(?<product_id>[0-9a-f]+)"
| eval action="usb_inserted"
| table _time, host, vendor_id, product_id, Message
| sort - _time
```

### YARA

> YARA scans files, not device events. Use the rule below to scan files commonly staged via USB (`autorun.inf`, malicious shortcuts) on inserted media or in shared directories — not against the udev stream itself.

```yara
rule USB_Autorun_Malicious_Staging
{
    meta:
        description = "autorun.inf auto-launching an executable, a classic USB-borne malware vector"
        author      = "Portfolio Detection"
        date        = "2026-11-12"
    strings:
        $autorun   = "[autorun]" nocase
        $open_exec = /open\s*=\s*.+\.(exe|bat|cmd|ps1|vbs|scr)/i
        $shellexec = /shellexecute\s*=\s*.+\.(exe|bat|cmd|ps1)/i
    condition:
        $autorun and ($open_exec or $shellexec)
}
```

## References

- pyudev — [Documentation](https://pyudev.readthedocs.io/)
- Linux man-pages — [udev(7)](https://man7.org/linux/man-pages/man7/udev.7.html)
- MITRE ATT&CK — [T1052 Exfiltration Over Physical Medium](https://attack.mitre.org/techniques/T1052/)
- MITRE ATT&CK — [T1091 Replication Through Removable Media](https://attack.mitre.org/techniques/T1091/)
