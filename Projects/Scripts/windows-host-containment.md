# Host Isolation and User Quarantine for Incident Response

A minimal incident-response tool that isolates a compromised Windows host from the network and quarantines a suspect local user account. Intended as a first-pass containment step during active IR — stop the bleeding, then hand off to forensics and eradication. Written in Python so it is readable, dependency-light, and easy to extend.

## Table of Contents

- [Root Cause](#root-cause)
- [Scope](#scope)
- [Impact](#impact)
- [Prerequisites](#prerequisites)
- [What It Does](#what-it-does)
- [What It Does Not Do](#what-it-does-not-do)
- [Containment Script](#containment-script)
- [Sample Output](#sample-output)
- [Mitigation](#mitigation)
  - [Sigma Rule](#sigma-rule)
  - [Splunk SPL](#splunk-spl)
  - [Windows AD / GPO Policies](#windows-ad--gpo-policies)
- [References](#references)

---

## Root Cause

Containment is warranted when an active threat on a host outweighs the cost of disrupting it. Typical triggers:

- Confirmed malware execution with beaconing or staging to an external C2
- Credential theft in progress (Mimikatz, LSASS access, anomalous ticket requests)
- Lateral movement from a user account to additional hosts (WMI, WinRM, SMB admin shares)
- Ransomware actively encrypting files on the endpoint

In each case the objective is the same: cut the host's network reachability so the adversary cannot exfiltrate, pivot, or receive further instructions, and revoke the compromised account's ability to stay logged in. That buys time for evidence collection, root-cause analysis, and eradication before the adversary re-establishes a foothold.

## Scope

- **OS**: Windows 10/11 and Windows Server 2016+ (relies on `netsh`, `net`, `quser`, `taskkill`, `logoff` — all present by default)
- **Account type**: local SAM accounts only (`net user`); domain accounts require a separate AD step (see [What It Does Not Do](#what-it-does-not-do))
- **Network**: all firewall profiles (Domain, Private, Public) at once
- **Role**: single-host, operator-initiated containment — not fleet-wide orchestration

## Impact

- **Network blackout**: blocking all inbound/outbound traffic stops C2 and lateral movement, but also cuts RDP, WinRM, SMB, EDR/telemetry, and monitoring agents. Recovery requires out-of-band access (hypervisor console, iLO/iDRAC, or physical) to remove the firewall rules.
- **User disruption**: killing the user's processes and logging off their sessions discards unsaved work and interrupts any service running under that account.
- **Account lockout**: disabling the local account prevents new logons by that identity on this host.
- **Operational risk**: containment is disruptive by design — run it only after the decision to contain is approved, and after any required volatile evidence is captured.

## Prerequisites

1. **Elevation**: run as a local administrator on the target host (firewall rule creation, account disable, and logoff all require it).
2. **Python 3.8+** on the host, or a PyInstaller-built `exe` if Python is not in the standard image.
3. **Out-of-band recovery path**: because isolation blocks remote admin, confirm you have console/hypervisor/OOB access *before* running `--isolate`.
4. **Local account target**: `--quarantine` accepts a local username; confirm the account exists in the local SAM (`net user` lists it).
5. **Capture evidence first** (recommended): memory dump or triage collection — do this before containment where possible.

## What It Does

- `--isolate`: creates two Windows Firewall rules (`IsolateHost-Out`, `IsolateHost-In`) that block all outbound and inbound traffic across every profile.
- `--quarantine <username>`: enumerates the user's active sessions via `quser`, disables the local account (`net user /active:no`), force-kills processes in those sessions (`taskkill /FI "SESSION eq …"`), logs each session off (`logoff`), and appends a timestamped line to `C:\IR\quarantine.log`.
- Modes are mutually exclusive (argparse group); every action is emitted through Python `logging` for an on-host audit trail alongside the log file.

## What It Does Not Do

- Does **not** disable domain accounts — `net user` touches local SAM only; use `Disable-ADAccount` from a DC for domain users.
- Does **not** preserve EDR/SIEM telemetry paths — isolation blocks them too; plan for a local-only visibility gap during containment.
- Does **not** collect forensic artifacts — capture memory and disk evidence beforehand.
- Does **not** self-recover — removing isolation means deleting the two firewall rules from an out-of-band console.
- Does **not** enforce authorization or ticketing — any local admin can invoke it; gate usage with process and the GPO controls in [Mitigation](#mitigation).
- Does **not** isolate at the network/switch level — pair with 802.1X/NAC or switch-port disable for true network quarantine.

## Containment Script

Run elevated on the target Windows host. Save as `isolate_and_quarantine.py`.

```python
#!/usr/bin/env python3
"""
isolate_and_quarantine.py — Windows host isolation & user quarantine for IR.

Usage:
    python isolate_and_quarantine.py --isolate
    python isolate_and_quarantine.py --quarantine jdoe
"""

import argparse
import logging
import subprocess
import sys
from datetime import datetime
from pathlib import Path

LOG_PATH = Path(r"C:\IR\quarantine.log")


def _run(cmd):
    """Run a command and return the CompletedProcess without raising."""
    return subprocess.run(cmd, capture_output=True, text=True, check=False)


def isolate_host():
    """Block all inbound and outbound traffic on every firewall profile."""
    for name, direction in (("IsolateHost-Out", "out"), ("IsolateHost-In", "in")):
        cmd = [
            "netsh", "advfirewall", "firewall", "add", "rule",
            f"name={name}", f"dir={direction}",
            "action=block", "enable=yes", "profile=any",
        ]
        proc = _run(cmd)
        if proc.returncode == 0:
            logging.info("firewall rule added: %s (%s)", name, direction)
        else:
            logging.error("failed to add rule %s: %s", name, proc.stderr.strip())
            return False
    return True


def _active_sessions():
    """Return [(session_id, username), ...] for every logged-on user via quser."""
    proc = _run(["quser"])
    sessions = []
    for line in proc.stdout.splitlines()[1:]:            # skip header
        tokens = line.split()
        if not tokens:
            continue
        first = tokens[0].lstrip(">")                    # quser prefixes the active row with '>'
        if not first:                                    # '>' was a standalone token
            tokens = tokens[1:]
            if not tokens:
                continue
            first = tokens[0]
        username = first
        for token in tokens[1:]:
            if token.isdigit():                          # first numeric token is the session id
                sessions.append((token, username))
                break
    return sessions


def quarantine_user(username):
    """Disable a local account, kill its processes, and log off its session(s)."""
    sessions = [s for s in _active_sessions() if s[1].lower() == username.lower()]

    proc = _run(["net", "user", username, "/active:no"])
    if proc.returncode == 0:
        logging.info("local account disabled: %s", username)
    else:
        logging.warning("could not disable account %s: %s", username, proc.stderr.strip())

    for sid, _ in sessions:
        _run(["taskkill", "/FI", f"SESSION eq {sid}", "/F"])
        logging.info("processes killed in session %s", sid)
        _run(["logoff", sid])
        logging.info("session %s logged off", sid)

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as fh:
        fh.write(f"[{datetime.now().isoformat(timespec='seconds')}] Quarantined: {username}\n")

    if sessions:
        sids = ", ".join(sid for sid, _ in sessions)
        print(f"[+] '{username}' quarantined (session(s): {sids}).")
    else:
        print(f"[+] '{username}' account disabled (no active session found).")


def main():
    parser = argparse.ArgumentParser(
        description="Windows host isolation and user quarantine (incident response)."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--isolate", action="store_true",
                      help="block all inbound/outbound host traffic")
    mode.add_argument("--quarantine", metavar="USERNAME",
                      help="quarantine a local user account")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    if args.isolate:
        ok = isolate_host()
        print("[+] host isolated: all traffic blocked." if ok
              else "[-] isolation incomplete; see logs above.")
    else:
        quarantine_user(args.quarantine)


if __name__ == "__main__":
    if sys.platform != "win32":
        sys.exit("this tool must be run on Windows.")
    main()
```

## Sample Output

```text
PS C:\IR> python isolate_and_quarantine.py --isolate
INFO firewall rule added: IsolateHost-Out (out)
INFO firewall rule added: IsolateHost-In (in)
[+] host isolated: all traffic blocked.

PS C:\IR> python isolate_and_quarantine.py --quarantine jdoe
INFO local account disabled: jdoe
INFO processes killed in session 3
INFO session 3 logged off
[+] 'jdoe' quarantined (session(s): 3).
```

Resulting `C:\IR\quarantine.log` entry:

```text
[2026-11-13T10:14:22] Quarantined: jdoe
```

## Mitigation

The script is the *response* layer. Pair it with detection rules that surface when containment is invoked (so the SOC has an audit trail and can catch rogue isolation), and with GPO hardening that reduces how often containment is needed in the first place.

### Sigma Rule

Detects the host-isolation action itself — the `netsh` call that creates the `IsolateHost` firewall rules — via Event ID 4688 (process creation with command-line logging). The activity maps to MITRE ATT&CK **T1686 (Disable or Modify System Firewall)** whether the source is authorized IR or an adversary impairing defenses.

```yaml
title: Host Isolation Invoked via netsh Firewall Rule Creation
id: c1f2a3b4-5d6e-4f7a-8b9c-0d1e2f3a4b5c
status: experimental
description: >
  Detects creation of the IsolateHost-In / IsolateHost-Out firewall rules via
  netsh, signalling host containment was invoked. Confirm the source is
  authorized incident response rather than a rogue or compromised admin.
author: Portfolio Response
date: 2026-11-13
logsource:
    product: windows
    service: security
detection:
    selection_event:
        EventID: 4688
    selection_name:
        CommandLine|contains: 'IsolateHost'
    selection_ctx:
        CommandLine|contains: 'advfirewall firewall add rule'
    condition: selection_event and selection_name and selection_ctx
falsepositives:
    - Authorized incident-response operators running the containment script
level: medium
fields:
    - ComputerName
    - SubjectUserName
    - CommandLine
tags:
    - attack.defense_impairment
    - attack.t1686
```

### Splunk SPL

```spl
index=wineventlog source="WinEventLog:Security" EventCode=4688
CommandLine="*IsolateHost*" CommandLine="*advfirewall firewall add rule*"
| table _time, host, SubjectUserName, NewProcessName, CommandLine
| sort - _time
```

### Windows AD / GPO Policies

- **Restrict local administrators** — via GPO `Computer Configuration → Policies → Windows Settings → Security Settings → Restricted Groups`, bind the local Administrators group to a vetted IR / Domain Admins set, so only authorized staff can create firewall rules or disable accounts on endpoints.
- **Account lockout policy** — GPO `Account Policies → Account Lockout Policy`: threshold ~5 attempts, lockout duration 15 min, reset window 15 min — blunts the credential-stuffing that often precedes the need for containment.
- **Mandatory command-line auditing** — enable Event 4688 command-line logging and PowerShell Script Block Logging (Event 4104) via GPO, so the containment actions (`netsh`, `net user`, `taskkill`, `logoff`) are always visible in the SIEM.
- **Delegate containment, not full admin** — grant a dedicated "IR Responders" security group only the rights needed for containment rather than broad local admin on every endpoint.

## References

- Microsoft Learn — [netsh advfirewall](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-advfirewall)
- Microsoft Learn — [quser](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/quser)
- MITRE ATT&CK — [T1686 Disable or Modify System Firewall](https://attack.mitre.org/techniques/T1686)
- NIST — [SP 800-61 Rev. 3, Incident Response Recommendations and Considerations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
