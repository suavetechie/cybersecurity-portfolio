# Detecting Encoded PowerShell Commands via Script Block Logging

A lightweight detection that flags Base64-encoded commands executed through PowerShell, using Windows Event ID 4104 (Script Block Logging). Useful as a hunting query, an SOC alert source, or a building block for a broader obfuscation detection pipeline.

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

PowerShell accepts the `-EncodedCommand` parameter (aliases `-e`, `-enc`, `-encodedcommand`), which takes a Base64-encoded UTF-16LE string and executes it directly. Attackers abuse this to:

- Bypass naive command-line logging (Event ID 4688) and string-based allow/deny lists
- Hide intent from analysts who only inspect decoded output
- Evade simple regex detections on suspicious verbs (`IEX`, `DownloadString`, `Invoke-Mimikatz`)

Because the encoded payload exists only inside the script block content, classic process command-line logging often records an opaque blob. Script Block Logging captures the actual content executed, including the encoded string, which makes Event ID 4104 the most reliable source for this detection.

## Scope

- **OS**: Windows 7 / Server 2008 R2 and newer with PowerShell v5+
- **Log**: `Microsoft-Windows-PowerShell/Operational`
- **Event**: ID 4104 (Script Block) — the primary content source
- **Applies to**: interactive `powershell.exe`, `powershell.exe -EncodedCommand`, and PowerShell embedded in other hosts (e.g. Exchange, M365 DSC, installers)

## Impact

Undetected encoded execution can hide:

- Fileless loaders (`IEX (New-Object Net.WebClient).DownloadString(...)`)
- Credential theft wrappers around Mimikatz or LSASS access via .NET
- Lateral movement primitives (WMI, WinRM, scheduled task abuse)
- C2 staging and reflective assembly loading

Without Script Block Logging, encoded commands may leave no human-readable artifact beyond the Base64 blob itself.

## Prerequisites

1. Enable **PowerShell Script Block Logging** via GPO or registry:
   - GPO: `Computer Configuration → Administrative Templates → Windows Components → Windows PowerShell → Turn on PowerShell Script Block Logging`
   - Registry: `HKLM\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging → EnableScriptBlockLogging = 1`
2. The account running the detection must have **Read** access to the operational log (Administrators and Event Log Readers by default).
3. Optional: enable Event ID 4103 (Module Logging) for broader coverage of imported modules.

## What It Does

- Queries Event ID 4104 from the PowerShell operational log
- Matches script block content against an anchored Base64 pattern (40+ characters from the Base64 alphabet, optional `=` padding, not adjacent to other Base64 characters)
- Decodes matches as **UTF-16LE** (PowerShell `-EncodedCommand` default), falling back to **UTF-8**
- Emits a CSV with timestamp, user, PID, encoded snippet (truncated), and a 250-character decoded preview
- Reports only events that **successfully decode**, which keeps the false-positive rate low

## What It Does Not Do

- Does **not** analyze the decoded payload for malicious intent (entropy, IOC match, AMSI hooking)
- Does **not** detect other obfuscation styles — XOR, character substitution, `IEX`-string reversal, Base64 run via `certutil -decode`, Gzip+Base64
- Does **not** correlate across hosts — run it per host or forward 4104 events to a SIEM
- Does **not** surface activity if Script Block Logging is disabled
- Does **not** inspect `powershell.exe` command-line arguments in Event ID 4688 (use a separate query)
- Does **not** cover very short encoded commands (< 40 Base64 chars) by design, to limit noise

## Detection Script

Run elevated from any Windows host with Script Block Logging enabled (see [Prerequisites](#prerequisites)); it writes a timestamped CSV to the working directory.

```powershell
<#
.SYNOPSIS
    Detects Base64-encoded content in PowerShell script blocks (Event ID 4104).

.DESCRIPTION
    Queries Microsoft-Windows-PowerShell/Operational for script block events,
    identifies Base64-like substrings, decodes them (UTF-16LE first, UTF-8 fallback),
    and writes suspicious events to a timestamped CSV.

.NOTES
    Requires PowerShell v5+ and Script Block Logging enabled.
    Run with an account that has Read access to the PowerShell operational log.
#>

$ErrorActionPreference = 'SilentlyContinue'

# Anchored Base64 pattern: 40+ chars from the Base64 alphabet, optional padding,
# not adjacent to other Base64 chars (reduces matches on hashes/GUIDs).
$encodedPattern = '(?<![A-Za-z0-9+/=])[A-Za-z0-9+/]{40,}={0,2}(?![A-Za-z0-9+/=])'

$events = Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-PowerShell/Operational'
    Id      = 4104
}

$findings = foreach ($evt in $events) {
    $scriptBlock = $evt.Properties[2].Value
    if (-not $scriptBlock) { continue }

    if ($scriptBlock -match $encodedPattern) {
        $candidate = ($matches[0] -replace '\s', '')
        $decoded   = $null

        # PowerShell -EncodedCommand uses UTF-16LE; fall back to UTF-8 for other contexts.
        try {
            $decoded = [System.Text.Encoding]::Unicode.GetString(
                [Convert]::FromBase64String($candidate)
            )
        } catch {
            try {
                $decoded = [System.Text.Encoding]::UTF8.GetString(
                    [Convert]::FromBase64String($candidate)
                )
            } catch { $decoded = $null }
        }

        if ($decoded) {
            [PSCustomObject]@{
                TimeCreated = $evt.TimeCreated
                User        = $evt.Properties[0].Value
                ProcessId   = $evt.ProcessId
                EncodedCmd  = $candidate.Substring(0, [Math]::Min(120, $candidate.Length))
                Decoded     = $decoded.Substring(0, [Math]::Min(250, $decoded.Length))
            }
        }
    }
}

if ($findings) {
    $outFile = "EncodedPowerShell_Alert_$(Get-Date -Format 'yyyyMMdd_HHmmss').csv"
    $findings | Export-Csv $outFile -NoTypeInformation
    Write-Host "$($findings.Count) suspicious event(s) written to $outFile"
} else {
    Write-Host "No encoded PowerShell activity detected."
}
```

## Sample Output

Example CSV rows from a lab run simulating two common obfuscated loaders (truncated for display):

```text
TimeCreated           User         ProcessId EncodedCmd             Decoded
2026-11-10 14:22:08    CORP\jdoe   4812      SQBFAFIAKAAo...        IEX (New-Object Net.WebClient)...
2026-11-10 15:05:41    CORP\srv    9921     YgBpAG4AZAB...         bind iex ((New-Object Net.Sockets...
```

## Mitigation

Pair the script above with these rules to move from host-level hunting to centralized alerting; Sigma is the natural starting point for any SIEM that ingests Windows event logs.

### Sigma Rule

```yaml
title: Suspicious Encoded PowerShell Command via Script Block Logging
id: 8e0d4f5a-1b2c-4d3e-9f7a-6a5b4c3d2e1f
status: experimental
description: >
  Detects Base64-encoded content in PowerShell script block events (ID 4104),
  indicating possible use of -EncodedCommand for obfuscation.
author: Portfolio Detection
date: 2026-11-10
logsource:
    product: windows
    service: microsoft-windows-powershell/operational
detection:
    selection:
        EventID: 4104
    filter:
        ScriptBlockText|re: '[A-Za-z0-9+/]{40,}={0,2}'
    condition: selection and filter
falsepositives:
    - Legitimate administrative scripts that embed Base64 blobs (cert ops, encoded config)
level: medium
tags:
    - attack.execution
    - attack.t1059.001
    - attack.t1027
```

### Splunk SPL

```spl
index=wineventlog source="Microsoft-Windows-PowerShell/Operational" EventCode=4104
| regex Message="[A-Za-z0-9+/]{40,}={0,2}"
| eval EncodedMatch=if(match(Message, "[A-Za-z0-9+/]{40,}={0,2}"), 1, 0)
| where EncodedMatch=1
| table _time, host, user, ComputerName, ProcessID, Message
| sort - _time
```

### YARA

> YARA is file-oriented and does not consume Windows Event Log channels directly. Use the rule below against dropped `.ps1` files, script repositories, or captured script block exports — not against the live log.

```yara
rule PowerShell_EncodedCommand_Blob
{
    meta:
        description = "Base64-encoded command blob characteristic of -EncodedCommand usage"
        author      = "Portfolio Detection"
        date        = "2026-11-10"
    strings:
        $encflag   = /-e(nc(odedcommand)?)?\s+[A-Za-z0-9+\/]{40,}={0,2}/i
        $psloader  = "IEX" nocase
        $netclient = "Net.WebClient" nocase
        $invoke    = "Invoke-" nocase
    condition:
        $encflag and any of ($psloader, $netclient, $invoke)
}
```

## References

- Microsoft — [About Logging - Windows PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows)
- MITRE ATT&CK — [T1059.001 PowerShell](https://attack.mitre.org/techniques/T1059/001/)
- MITRE ATT&CK — [T1027 Obfuscated Files or Information](https://attack.mitre.org/techniques/T1027/)
