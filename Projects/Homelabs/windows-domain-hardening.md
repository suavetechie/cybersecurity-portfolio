# Hardening a HomeLab Windows Domain

*Identity, least privilege, and account-change auditing in a small Active Directory lab.*

**Skills shown:** Active Directory administration · Group Policy · least-privilege design · Windows security auditing · Windows LAPS · Sigma detection rules

## Contents

1. [Summary](#summary)
2. [Scenario and Security Question](#scenario-and-security-question)
3. [Scope and Safety Boundaries](#scope-and-safety-boundaries)
4. [Prerequisites](#prerequisites)
5. [Architecture Diagram](#architecture-diagram)
6. [Setup and Configuration](#setup-and-configuration)
7. [Security Controls and Tests](#security-controls-and-tests)
8. [Results and Evidence](#results-and-evidence)
9. [Findings and Analysis](#findings-and-analysis)
10. [Root Cause](#root-cause)
11. [Potential Impact](#potential-impact)
12. [Mitigations and Defensive Content](#mitigations-and-defensive-content)
13. [Validation and Retest](#validation-and-retest)
14. [Limitations and Assumptions](#limitations-and-assumptions)
15. [Lessons Learned and Future Improvements](#lessons-learned-and-future-improvements)
16. [Cleanup and Teardown](#cleanup-and-teardown)
17. [References](#references)

## Summary

I built a small Windows domain — one domain controller (DC) and two client VMs — to practice managing identities and securing a business network the way a small company would: role-based user and admin accounts, security groups, least-privilege delegation for the helpdesk, password and account-lockout policies, auditing of important account changes, and system-state backups of the DC.

The security problem it addresses: in small environments, accounts accumulate more rights than their roles need, password and lockout defaults are weak, and account changes happen with no audit trail. This project moves the lab from that default state to a hardened one, and proves the difference with repeatable tests, before/after evidence, and event-log captures.

## Scenario and Security Question

A small office needs three roles: an HR user, an IT helpdesk technician, and a domain administrator. The helpdesk must be able to reset passwords and create staff accounts, but must **not** be able to grant administrative rights to itself or anyone else.

The three security questions this project answers:

1. **Least privilege** — does every account have only the access its role requires, and nothing more?
2. **Accountability** — is every important account change (creation, password reset, group-membership change, lockout) recorded in the DC's Security log?
3. **Recoverability** — can the domain be restored if the DC fails?

## Scope and Safety Boundaries

**In scope:** AD DS identity management, Group Policy (password, lockout, auditing), least-privilege delegation, local-administrator password rotation with Windows LAPS, and DC system-state backup.

**Out of scope:** hybrid cloud / Microsoft Entra ID, Exchange, firewalls, and any offensive tooling. This is a defensive configuration and validation exercise only.

**Isolation:** all VMs run on a VirtualBox host-only network (`192.168.50.0/24`) with no internet access. The lab domain `homelab.local` is disposable, uses lab-only passwords, contains no real personal data, and every VM has a clean pre-hardening snapshot to roll back to.

## Prerequisites

- Host machine with ~16 GB RAM and ~100 GB free disk
- VirtualBox (free), plus Windows Server 2022 and Windows 11 evaluation ISOs from the Microsoft Evaluation Center
- Basic familiarity with Windows administration, AD concepts, and PowerShell
- Time: roughly a weekend — about 3 hours to build, 2 hours to harden and test

## Architecture Diagram

```mermaid
%%{init: {"flowchart": {"padding": 32, "nodeSpacing": 80, "rankSpacing": 80}}}%%
flowchart TB
    subgraph LAB["homelab.local — isolated host-only network 192.168.50.0/24"]
        direction TB
        DC01["DC01 · Windows Server 2022<br/>AD DS · DNS · DHCP · 192.168.50.10"]
        C1["CLIENT-01 · Windows 11<br/>HR workstation (alice)"]
        C2["CLIENT-02 · Windows 11<br/>IT helpdesk workstation (dave)"]
        DC01 --- C1
        DC01 --- C2
    end
    INET["Internet — blocked for lab VMs"] -.-x LAB

    classDef server fill:#EFF6FF,stroke:#4C6EF5,stroke-width:2px,color:#243447
    classDef client fill:#F8FAFC,stroke:#94A3B8,stroke-width:1.5px,color:#243447
    classDef blocked fill:#F1F5F9,stroke:#94A3B8,stroke-width:1px,color:#64748B,stroke-dasharray:4 3
    class DC01 server
    class C1,C2 client
    class INET blocked
```

| System | OS / role | Purpose |
| --- | --- | --- |
| DC01 | Windows Server 2022 — AD DS, DNS, DHCP (static `192.168.50.10`) | Domain controller, group policy, file share, backups |
| CLIENT-01 | Windows 11 — HR workstation | Daily-use client for the HR user |
| CLIENT-02 | Windows 11 — IT workstation | Helpdesk client used for delegated administration |

## Setup and Configuration

1. In VirtualBox, create a host-only network `192.168.50.0/24` with its built-in DHCP server disabled.
2. Install Windows Server 2022 on **DC01** (2 vCPU, 4 GB RAM), set static IP `192.168.50.10`, install the AD DS and DNS roles, and promote it to a DC for a new forest, `homelab.local`.
3. Install and authorize DHCP on DC01 with a scope of `192.168.50.100–200` for the clients.
4. Create the OU structure — `HR`, `IT`, `Privileged`, `Workstations` — and redirect the default Computers container to `Workstations` with `redircmp`.
5. Create users and groups:

| Account | Role | Member of | Notes |
| --- | --- | --- | --- |
| `alice` | HR user | `GG-HR-Users` | Standard daily account |
| `dave` | IT helpdesk | `GG-Helpdesk` | Delegated rights on the HR OU only |
| `labadmin` | Domain administrator | `Domain Admins` | Used only for forest-level changes, only on DC01 |

6. On the HR OU, use the Delegation of Control wizard to grant `GG-Helpdesk` exactly two rights: **Reset Password** and **Create/Delete user objects** — nothing else.
7. Create the share `\\DC01\HR-Docs` with NTFS permissions: `GG-HR-Users`: Modify; `GG-Helpdesk`: none; `Administrators`: Full.
8. Join both clients to the domain and move their computer accounts into `Workstations`.
9. Take a **baseline snapshot** and export the "before" state (`gpresult /h`, a Default Domain Policy report, and the Security log configuration) for the before/after comparison.

## Security Controls and Tests

Each control was validated by trying to break it, not by assuming it works:

| # | Test | Method | Expected result |
| --- | --- | --- | --- |
| T1 | Helpdesk overreach | As `dave` on CLIENT-02, attempt to add `alice` to Domain Admins | **Denied** — delegated rights do not extend to privileged groups |
| T2 | Share access | `alice` maps `\\DC01\HR-Docs`; then `dave` tries | `alice` succeeds, `dave` is denied |
| T3 | Password policy | Try to set a 6-character password, then a 16-character passphrase | Short password rejected; passphrase accepted |
| T4 | Account lockout | Enter 5 wrong passwords for `alice` from CLIENT-01 | Account locks; event 4740 on the DC |
| T5 | Audit trail | `dave` creates a user and resets `alice`'s password; `labadmin` adds a user to a group | Events 4720, 4724, and 4728 appear in the DC Security log |
| T6 | Backup | Run a system-state backup of DC01 and check the catalog | Backup completes; catalog readable and restorable |

## Results and Evidence

**Before / after the hardening changes** (before values captured from the baseline snapshot in step 9):

| Setting | Before | After |
| --- | --- | --- |
| Minimum password length | 7 | **14** |
| Password history / maximum age | 24 / 90 days | unchanged |
| Account lockout threshold | 0 — lockout **disabled** | **5** invalid attempts |
| Lockout duration / reset counter | n/a | 15 / 15 minutes |
| Audit Account Management | No auditing | **Success + Failure** |
| Audit Logon/Logoff | No auditing | **Success + Failure** |
| Local admin password on clients | one shared static password | **Windows LAPS** — unique, rotated every 30 days, stored in AD |
| Helpdesk privilege model | built-in *Account Operators* (initial idea, rejected) | scoped delegation on the HR OU only |

**Sample events captured on DC01 after hardening** (trimmed to the relevant fields):

T5 — helpdesk creates an account (event 4720):

```text
Event 4720(S) — A user account was created
  New Account Name:   temp-contractor
  Display Name:       Temp Contractor
  Subject Account:    HOMELAB\dave        <- helpdesk, acting inside its delegated scope
  Computer:           DC01.homelab.local
  2026-11-08 10:31:04
```

T5 — helpdesk resets a password (event 4724):

```text
Event 4724(S) — An attempt was made to reset an account's password
  Target Account:     HOMELAB\alice
  Subject Account:    HOMELAB\dave
  Computer:           DC01.homelab.local
  2026-11-08 10:33:47
```

T4 — lockout after five failed logons from CLIENT-01 (events 4625/4771, then 4740):

```text
Event 4740(S) — A user account was locked out
  Account That Was Locked Out:  alice
  Caller Computer Name:         CLIENT-01
  Computer:                     DC01.homelab.local
  2026-11-08 10:41:58
```

**Test outcomes after hardening:** T1–T6 all passed. Before hardening, T4 and T5 failed outright: no lockout ever triggered, and account changes left zero events.

> Full-resolution screenshots (Event Viewer views, GPO reports, access-denied dialogs) and the exported `.evtx` files are kept in the `evidence/` folder of this repository.

## Findings and Analysis

- **Defaults assume a trusted interior.** The fresh domain allowed indefinite password guessing (lockout disabled) and accepted 7-character passwords. T4 proved a spray-style attack would have been limited only by the attacker's patience.
- **Silent by default.** With Account Management auditing off, an account could be created, locked, or modified with no trace — there was no way to answer "who changed what?".
- **Built-in groups are too broad for delegation.** The initial plan to put `dave` in *Account Operators* was rejected: that group grants domain-wide account-management rights and logon rights on domain controllers. A scoped delegation on a single OU achieves the same job outcome with a fraction of the reach.
- **LAPS is cheap insurance.** Because Windows LAPS is built into current Windows versions, removing the shared local-administrator password cost one GPO — eliminating the simplest path for lateral movement between clients.

## Root Cause

The weakness was not a single misconfiguration but an unmade decision: a freshly installed domain is tuned for manageability, not defense. Password, lockout, and audit policies ship at permissive defaults, and convenience groups like *Account Operators* bundle far more authority than a task requires. Until someone deliberately chooses least privilege and monitoring, the domain quietly runs without either.

## Potential Impact

If the same conditions existed in a real environment:

- **No lockout, weak length floor** → password spraying and brute force proceed invisibly against every account, including privileged ones.
- **Over-privileged helpdesk** → a single phished helpdesk credential is enough to escalate toward Domain Admins and own the entire domain.
- **Shared local admin password** → compromise of one client exposes all of them (pass-the-hash style lateral movement).
- **No audit trail** → intrusions and insider misuse are undetectable and unattributable after the fact.
- **No DC backup** → a single DC failure or ransomware event means the identity layer — and with it every user's ability to work — is unrecoverable.

Affected parties would be all domain users, the confidentiality of HR data on `\\DC01\HR-Docs`, and ultimately the whole domain as an asset.

## Mitigations and Defensive Content

Preventive changes made (details in the before/after table above):

- Default Domain Policy: minimum length 14, lockout 5/15/15 — strict enough to blunt password spraying at this lab's scale while keeping unlock requests manageable for a one-person helpdesk.
- Scoped helpdesk delegation on the HR OU instead of a built-in broad group. The equivalent from the command line:

```powershell
dsacls "OU=HR,DC=homelab,DC=local" /I:S /G "HOMELAB\GG-Helpdesk:CA;Reset Password;user"
```

- Windows LAPS enabled by GPO on the `Workstations` OU (30-day rotation, password readable only by the delegated admin group).
- Advanced audit policy: Account Management and Logon/Logoff, Success + Failure, pushed to DCs and clients.
- Weekly system-state backup of DC01 with catalog verification.

Detection content — a Sigma rule for abuse of delegated reset rights (a helpdesk account resetting many passwords in a short window):

```yaml
title: High Volume of Password Resets by a Single Operator
status: experimental
description: >
  Detects one account resetting many passwords in a short window (SIEM-side
  time window, e.g. 5 minutes), which can indicate abuse of delegated
  helpdesk rights. Tune the threshold to your onboarding patterns.
logsource:
    product: windows
    service: security
detection:
    selection:
        EventID: 4724
    condition: selection | count(TargetUserName) by SubjectUserName > 5
falsepositives:
    - Scheduled onboarding or offboarding days
    - Password-reset automation (exclude its service account)
level: medium
```

Events worth alerting on beyond this rule:

| Event ID | Meaning | Why it matters |
| --- | --- | --- |
| 4720 | User account created | New accounts outside change windows are a classic persistence move |
| 4724 | Password reset by an admin | Hijack path to any account without knowing its old password |
| 4728 / 4732 | Member added to a (global/local) group | Directly watches for privilege escalation |
| 4740 | Account locked out | Brute-force or spraying signal; the caller computer field speeds up triage |
| 4625 bursts | Repeated failed logons | Pre-lockout reconnaissance (single failures never trigger 4740) |

## Validation and Retest

After applying the changes, `gpupdate /force` was run on all machines and the full test matrix was re-executed:

- **T1** — `dave`'s attempt to modify Domain Admins still returns *Access Denied*; no 4728 event fires because no membership change occurs.
- **T2** — share permissions unchanged: `alice` in, `dave` out.
- **T3** — the 6-character password is now rejected by policy; the 16-character passphrase is accepted.
- **T4** — the fifth wrong password locks `alice`'s account and generates 4740 within seconds, with CLIENT-01 named as the caller.
- **T5** — 4720 and 4724 appear exactly for the actions `dave` performed; nothing extra is logged for actions he cannot take.
- **T6** — the backup catalog validates; a sample file restore from the HR share succeeds.
- **LAPS** — `Reset-LapsPassword` forces rotation on CLIENT-01, and `Get-LapsADPassword` returns the new password only for the delegated admin group; `dave` cannot read it.

## Limitations and Assumptions

- Scale is minimal (one DC, two clients); results may not reflect enterprise-scale behavior, e.g. lockout-policy tuning against accidental DoS.
- "Before" values are the baseline snapshot of this lab's fresh domain; defaults can vary by Windows Server version.
- No SIEM was deployed — evidence was collected with Event Viewer filtering and `wevtutil`; the Sigma rule was validated syntactically, not against a live backend.
- Event excerpts above are trimmed for readability; full exports live in `evidence/`.
- `.local` as a lab suffix is acceptable only because the domain is isolated; a real deployment should avoid it.

## Lessons Learned and Future Improvements

**Lessons**

1. Defaults are a starting point, not a posture — every meaningful control in this project existed only because it was deliberately set.
2. Least privilege must be proven by attempting to violate it (T1), not assumed from a job title.
3. Auditing isn't real until you generate an event and find it in the log; configuring the policy is only half the work.
4. Snapshots before every change turned hardening mistakes into five-minute rollbacks.

**Future improvements**

- Centralize logs with Windows Event Forwarding to a collector, so DC evidence survives a compromised DC.
- Fine-grained password policies with stricter settings for privileged accounts than for standard users.
- Compare the domain against the Microsoft baseline with Policy Analyzer (Security Compliance Toolkit) and close the gaps.
- An attack-path review of the finished domain to find what the role-based design still misses.

## Cleanup and Teardown

1. Export anything worth keeping first: copy `C:\Windows\System32\winevt\Logs\Security.evtx` from DC01 and GPO backups into the repository's `evidence/` folder.
2. Shut down and delete CLIENT-01, CLIENT-02, and DC01 in VirtualBox, including their virtual disks.
3. Remove the `192.168.50.0/24` host-only network (File → Host Network Manager).
4. Delete the evaluation ISOs; evaluation licenses require no deactivation.
5. Keep this write-up and the evidence folder — the rest of the lab is disposable by design.

## References

- [Password policy — Microsoft Learn](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/password-policy)
- [Account Lockout Policy — Microsoft Learn](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/account-lockout-policy)
- [Security auditing overview — Microsoft Learn](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/security-auditing-overview)
- [Event 4720 — A user account was created (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4720)
- [Event 4724 — An attempt was made to reset an account's password (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4724)
- [Event 4740 — A user account was locked out (Microsoft Learn)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4740)
- [Windows LAPS overview — Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)
- [Microsoft Security Compliance Toolkit — Microsoft Learn](https://learn.microsoft.com/en-us/windows/security/operating-system-security/device-management/windows-security-configuration-framework/security-compliance-toolkit-10)
- [Microsoft Evaluation Center](https://www.microsoft.com/en-us/evalcenter)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [NIST SP 800-63B, Digital Identity Guidelines (current revision)](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [SigmaHQ/sigma — detection rules repository](https://github.com/SigmaHQ/sigma)
