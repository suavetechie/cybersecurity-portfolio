# Multi-Signal Suspicious Account Activity Detection on Windows

A lightweight detection bundle that surfaces three common attacker behaviors — repeated failed logons, unexpected privileged-group membership changes, and suspicious scheduled-task creation — from the Windows Security event log. Useful as a host-level hunting script, an SOC alert source, or a building block for a broader account-abuse detection pipeline.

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
  - [Windows AD / GPO Policies](#windows-ad--gpo-policies)
- [References](#references)

---

## Root Cause

Three patterns recur in almost every Windows compromise, and each maps to a distinct attacker goal:

1. **Repeated failed logons (Event ID 4625)** — the signature of brute-force or password-spraying attempts. Attackers try many passwords against one account, or one password against many accounts, betting that a single weak credential will succeed before lockout or analyst review.
2. **Privileged-group membership changes (Event IDs 4728 / 4732 / 4756)** — the moment an attacker consolidates access by adding a compromised or newly created account to a sensitive group (Domain Admins, Administrators, etc.). It is the single most reliable indicator of in-domain privilege escalation.
3. **Suspicious scheduled-task creation (Event ID 4698)** — a classic persistence and privilege-escalation primitive. Tasks can run as `SYSTEM` at boot or on a schedule, and attackers point them at payloads dropped in user-writable locations (`%Temp%`, `%AppData%`, `\Users\Public`).

None of these events is malicious on its own, but each is high-signal when paired with the right context — a threshold, a target group, or an action path.

## Scope

- **OS**: Windows 7 / Server 2008 R2 and newer (member servers and domain controllers)
- **Log**: `Security`
- **Events**: 4625, 4728, 4732, 4756, 4698
- **Applies to**: workstations, member servers, and domain controllers with the corresponding Advanced Audit subcategories enabled (see [Prerequisites](#prerequisites))

## Impact

Left undetected, these patterns enable:

- **Initial access** via a cracked or sprayed credential (a 4625 storm followed by a successful 4624)
- **Privilege escalation and persistence** via group membership abuse and scheduled tasks running as `SYSTEM`
- **Lateral movement and full domain compromise** once an attacker holds a Domain Admin-equivalent account

Together they cover the first three phases of most intrusion kill chains: initial access → escalation → persistence.

## Prerequisites

1. Enable the relevant **Advanced Audit Policy** subcategories via GPO:
   - `Audit Logon` → Success, Failure (for 4625)
   - `Audit Account Management` → Success (for 4728 / 4732 / 4756)
   - `Audit Other Object Access Events` → Success (for 4698)
2. For domain-wide coverage, forward Security logs to a central collector (Windows Event Forwarding or a SIEM agent).
3. The account running the detection must have **Read** access to the Security log (Administrators and Event Log Readers by default).

## What It Does

- Queries the Security log for the five event IDs above
- **Failed-logon detection**: groups 4625 events by target user, flags any user with ≥ 5 failures inside a rolling 15-minute window, and records source IPs/workstations
- **Privileged-group detection**: filters 4728 / 4732 / 4756 against a configurable list of sensitive groups and records the added member and the acting subject
- **Scheduled-task detection**: inspects 4698 task XML and flags tasks whose action path resolves to user-writable locations (`\Temp\`, `\AppData\`, `\Public\`)
- Emits a single CSV with detection type, timestamp, principal, source, and a short detail string

## What It Does Not Do

- Does **not** correlate a 4625 storm with the subsequent successful 4624 (run a separate hunt for that)
- Does **not** resolve SIDs in 4732 `MemberName` to friendly names automatically — unresolved SIDs are reported as-is
- Does **not** validate the binary referenced by a flagged scheduled task (no hash lookup, no signature check)
- Does **not** baseline normal group membership changes, so legitimate admin activity will trigger the privileged-group rule — tune via an allowlist
- Does **not** cover tasks created via `schtasks /create` on hosts where the audit subcategory is disabled
- Does **not** inspect command-line arguments of created tasks beyond the action path

## Detection Script

Run elevated from any Windows host with the audit policy in [Prerequisites](#prerequisites) enabled; it writes a timestamped CSV to the working directory.

```powershell
<#
.SYNOPSIS
    Detects three suspicious account-activity patterns from the Windows Security log.

.DESCRIPTION
    - Repeated failed logons (4625) — brute force / password spray.
    - Privileged-group membership additions (4728/4732/4756).
    - Suspicious scheduled-task creation (4698) referencing user-writable paths.

.NOTES
    Requires the Advanced Audit Policy subcategories in the README enabled.
    Run with an account that has Read access to the Security log.
    Property indices follow the standard Microsoft event templates.
#>

$ErrorActionPreference = 'SilentlyContinue'

# ---- Tunable thresholds ----
$failedLogonThreshold = 5      # failures per user within the window
$failedLogonWindowMin = 15     # rolling window in minutes

$privilegedGroups = @(
    'Domain Admins','Enterprise Admins','Schema Admins',
    'Administrators','Account Operators','Server Operators',
    'Backup Operators','Print Operators'
)

# Action paths inside user-writable locations.
$suspiciousPathRegex = '\\(Temp|AppData|Public)\\'

$findings = @()

# --- Detection 1: Repeated failed logons (brute force / password spray) ---
$failed = Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4625 }
if ($failed) {
    $grouped = $failed | Group-Object { $_.Properties[5].Value }   # TargetUserName
    foreach ($g in $grouped) {
        if ($g.Count -ge $failedLogonThreshold) {
            $sorted = $g.Group | Sort-Object TimeCreated
            $span   = ($sorted[-1].TimeCreated - $sorted[0].TimeCreated).TotalMinutes
            if ($span -le $failedLogonWindowMin) {
                $sources = ($g.Group | ForEach-Object { $_.Properties[19].Value } |
                            Select-Object -Unique) -join ';'
                $findings += [PSCustomObject]@{
                    DetectionType = 'RepeatedFailedLogon'
                    TimeCreated   = $sorted[-1].TimeCreated
                    Principal     = $g.Name
                    Source        = $sources
                    Details       = "$($g.Count) failures in $([Math]::Round($span,1)) min"
                }
            }
        }
    }
}

# --- Detection 2: Privileged-group membership additions ---
$memberEvents = Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=@(4728,4732,4756) }
foreach ($evt in $memberEvents) {
    $groupName = $evt.Properties[2].Value    # TargetUserName (the group)
    if ($privilegedGroups -contains $groupName) {
        $findings += [PSCustomObject]@{
            DetectionType = 'PrivilegedGroupChange'
            TimeCreated   = $evt.TimeCreated
            Principal     = $evt.Properties[0].Value    # MemberName (added account)
            Source        = $evt.Properties[6].Value    # SubjectUserName
            Details       = "Added to $groupName"
        }
    }
}

# --- Detection 3: Suspicious scheduled-task creation ---
$tasks = Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4698 }
foreach ($evt in $tasks) {
    $taskXml = $evt.Properties[5].Value    # TaskContent
    if ($taskXml -and ($taskXml -match $suspiciousPathRegex)) {
        $findings += [PSCustomObject]@{
            DetectionType = 'SuspiciousScheduledTask'
            TimeCreated   = $evt.TimeCreated
            Principal     = $evt.Properties[1].Value    # SubjectUserName
            Source        = $evt.Properties[4].Value    # TaskName
            Details       = $taskXml.Substring(0, [Math]::Min(150, $taskXml.Length))
        }
    }
}

# --- Output ---
if ($findings) {
    $outFile = "SuspiciousActivity_Alert_$(Get-Date -Format 'yyyyMMdd_HHmmss').csv"
    $findings | Export-Csv $outFile -NoTypeInformation
    Write-Host "$($findings.Count) suspicious event(s) written to $outFile"
} else {
    Write-Host "No suspicious activity detected."
}
```

## Sample Output

Example CSV rows from a lab run simulating each pattern (truncated for display):

```text
DetectionType           TimeCreated            Principal        Source           Details
RepeatedFailedLogon     2026-11-14 09:14:02    svc_backup       10.0.12.55       12 failures in 13.2 min
PrivilegedGroupChange   2026-11-14 09:18:47    CORP\jdoe        svc_installer    Added to Domain Admins
SuspiciousScheduledTask 2026-11-14 09:25:11    CORP\jdoe        \UpdateHelper    <Exec><Command>C:\Users\jdoe\AppData\Local\Temp\upd.exe...
```

## Mitigation

Pair the script above with these rules to move from host-level hunting to centralized alerting and policy enforcement.

### Sigma Rule

The privileged-group membership change is the highest-severity signal and the cleanest Sigma candidate; equivalent rules can be derived for 4625 storms and 4698 tasks.

```yaml
title: Account Added to a Privileged AD Group
id: b1f7c6a2-3d4e-4f5a-9b8c-7e6d5c4b3a2f
status: experimental
description: >
  Detects a member being added to a security-enabled privileged group
  (Domain Admins, Enterprise Admins, Administrators, etc.).
author: Portfolio Detection
date: 2026-11-14
logsource:
    product: windows
    service: security
detection:
    selection:
        EventID:
            - 4728
            - 4732
            - 4756
    privileged:
        TargetUserName:
            - 'Domain Admins'
            - 'Enterprise Admins'
            - 'Schema Admins'
            - 'Administrators'
            - 'Account Operators'
    condition: selection and privileged
falsepositives:
    - Legitimate emergency break-glass access
    - Approved group provisioning by IT operations
level: high
tags:
    - attack.persistence
    - attack.privilege_escalation
    - attack.t1098
```

### Splunk SPL

A single search covering all three detection patterns; tune the threshold and group list to the environment.

```spl
index=wineventlog source="WinEventLog:Security"
  (EventCode=4625 OR EventCode=4728 OR EventCode=4732 OR EventCode=4756 OR EventCode=4698)
| eval DetectionType=case(
    EventCode=4625, "RepeatedFailedLogon",
    EventCode IN (4728,4732,4756), "PrivilegedGroupChange",
    EventCode=4698, "SuspiciousScheduledTask")
| stats count min(_time) as first max(_time) as last
        by DetectionType, TargetUserName, SubjectUserName, IpAddress, host
| where (DetectionType="RepeatedFailedLogon" AND count>=5 AND (last-first)<=900)
     OR (DetectionType="PrivilegedGroupChange"
         AND match(TargetUserName,"(?i)Domain Admins|Enterprise Admins|Administrators"))
     OR (DetectionType="SuspiciousScheduledTask"
         AND match(Message,"(?i)Temp|AppData|Public"))
| convert ctime(first) ctime(last)
| table DetectionType, first, last, count, TargetUserName, SubjectUserName, IpAddress, host
| sort - last
```

### Windows AD / GPO Policies

Harden the environment so fewer of these events fire in the first place:

- **Account lockout policy** (`Default Domain Policy → Computer Configuration → Windows Settings → Security Settings → Account Policies → Account Lockout Policy`): threshold ≤ 5, lockout duration 30 min, reset window 15 min — turns a password spray into a self-denying action.
- **Restricted Groups** (`Computer Configuration → Windows Settings → Security Settings → Restricted Groups`): define the permitted members of `Administrators`, `Domain Admins`, `Enterprise Admins`; any addition outside the list is reverted at GPO refresh.
- **Advanced Audit Policy** (`Computer Configuration → Windows Settings → Security Settings → Advanced Audit Policy`): enable `Audit Account Management → Success` and `Audit Logon → Success, Failure` on all DCs and member servers.
- **Scheduled Task hardening**: enforce application control (WDAC / AppLocker) restricting execution from `%Temp%` and `%AppData%`, and limit task-creation rights via `User Rights Assignment`.

## References

- Microsoft — [Advanced Security Audit Policy Settings](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/advanced-security-audit-policy-settings)
- Microsoft — [Event ID 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625), [Event ID 4732](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4732), [Event ID 4698](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4698)
- MITRE ATT&CK — [T1110 Brute Force](https://attack.mitre.org/techniques/T1110/), [T1098 Account Manipulation](https://attack.mitre.org/techniques/T1098/), [T1053 Scheduled Task/Job](https://attack.mitre.org/techniques/T1053/)
