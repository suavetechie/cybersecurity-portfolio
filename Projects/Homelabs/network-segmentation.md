# Segmenting a HomeLab Network

*Zones, least-privilege traffic rules, and verified isolation in a small home lab.*

**Skills shown:** Network segmentation · pfSense firewall administration · default-deny policy design · network testing and verification · firewall log analysis · technical documentation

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

I built a segmented virtual network — one pfSense firewall/router VM and three isolated zones for user devices, servers, and guest devices — so that each class of system has only the connections its role actually needs. Traffic between zones is denied by default; every allowed path was written down as a rule first, implemented second, and proven with a test.

The security problem it addresses: in a flat home or small-office network, every device can reach every other device, so one compromised guest laptop can probe servers and workstations at will. This project divides the network into trust zones, documents the intended traffic in a rule table, and verifies with repeatable tests that approved connections work and everything else is dropped — while the whole lab stays isolated from public networks.

## Scenario and Security Question

A small home network carries three levels of trust: a daily-use workstation, a server hosting an internal web app, and untrusted devices such as a guest laptop. The network should contain the damage of any single compromised device.

The three security questions this project answers:

1. **Containment** — if a device in the guest zone is compromised, can it reach user devices or the server?
2. **Least-privilege routing** — does every zone have exactly the connections its role requires, and nothing more?
3. **Verifiability** — is every allowed and blocked path demonstrated by a repeatable test, rather than assumed?

## Scope and Safety Boundaries

**In scope:** zone design, pfSense routing and firewall rules, per-zone DHCP, inter-zone traffic testing, and firewall log evidence.

**Out of scope:** IDS/IPS, VPNs, wireless, physical switches, and VLANs. This is a defensive network-design and validation exercise; no offensive tooling beyond basic connectivity probes.

**Isolation:** every link is a VirtualBox internal network. The firewall's WAN interface is attached to an empty network with no uplink, so nothing in the lab can reach the public internet. All credentials are lab-only, and every VM is disposable with snapshots taken before changes.

## Prerequisites

- Host machine with ~8 GB RAM and ~60 GB free disk
- VirtualBox (free), plus pfSense CE, Ubuntu Server, and Windows 11 ISOs
- Basic familiarity with IP addressing, subnets, and TCP/UDP ports
- Time: roughly a weekend — about 2–3 hours to build, 2 hours to write rules and test

## Architecture Diagram

```mermaid
%%{init: {"flowchart": {"padding": 32, "nodeSpacing": 80, "rankSpacing": 80}}}%%
flowchart TB
    subgraph LAB["HomeLab — VirtualBox internal networks, no external uplink"]
        direction TB
        subgraph UZ["User zone · 192.168.10.0/24 — trusted"]
            C1["CLIENT-01 · Windows 11 workstation<br/>192.168.10.10"]
        end
        subgraph SZ["Server zone · 192.168.20.0/24 — services"]
            S1["SRV-01 · Ubuntu Server<br/>nginx + SSH · 192.168.20.10"]
        end
        subgraph GZ["Guest zone · 192.168.30.0/24 — untrusted"]
            G1["GUEST-01 · test client<br/>DHCP lease only"]
        end
        FW01["FW01 · pfSense CE<br/>stateful firewall · default deny<br/>.10.1 · .20.1 · .30.1"]
        C1 -->|"HTTP/HTTPS · admin SSH"| FW01
        FW01 -->|"replies only (stateful)"| C1
        FW01 -->|"documented traffic only"| S1
        G1 -.-x FW01
    end
    INET["Public networks — deliberately no uplink"] -.-x LAB

    classDef fw fill:#FFF7ED,stroke:#F59E0B,stroke-width:2px,color:#243447
    classDef server fill:#EFF6FF,stroke:#4C6EF5,stroke-width:2px,color:#243447
    classDef client fill:#F8FAFC,stroke:#94A3B8,stroke-width:1.5px,color:#243447
    classDef guest fill:#FEF2F2,stroke:#EF4444,stroke-width:1.5px,color:#243447
    classDef blocked fill:#F1F5F9,stroke:#94A3B8,stroke-width:1px,color:#64748B,stroke-dasharray:4 3
    class FW01 fw
    class S1 server
    class C1 client
    class G1 guest
    class INET blocked
```

Solid arrows show traffic that is allowed to pass; dashed cross-links are blocked paths.

| System | OS / role | Zone · address | Purpose |
| --- | --- | --- | --- |
| FW01 | pfSense CE — router + stateful firewall | gateway in all zones (`192.168.10.1` / `.20.1` / `.30.1`) | Enforces the rule table; per-zone DHCP |
| CLIENT-01 | Windows 11 workstation | User · `192.168.10.10` | Daily-use and admin workstation |
| SRV-01 | Ubuntu Server 24.04 LTS — nginx, sshd | Server · `192.168.20.10` | Internal web app; SSH management target |
| GUEST-01 | Lightweight Linux live VM | Guest · DHCP | Simulated untrusted device |

## Setup and Configuration

1. Create four VirtualBox internal networks: `lab-user`, `lab-server`, `lab-guest`, and `lab-wan` (left empty on purpose — the lab has no outside).
2. Create **FW01** (2 vCPU, 1 GB RAM) with one NIC in each network; in the pfSense wizard assign WAN = `lab-wan`, LAN (user zone) = `192.168.10.1/24`, OPT1 (server zone) = `192.168.20.1/24`, OPT2 (guest zone) = `192.168.30.1/24`.
3. Enable DHCP on each zone interface, and the DNS resolver on the firewall so the user zone can resolve names.
4. Deploy the three clients per the table above — static addresses for CLIENT-01 and SRV-01 because rules reference them, DHCP for the guest.
5. Capture the **before** state: pfSense ships with a default rule allowing the user zone (LAN) to reach *any* destination. Screenshot the rulesets and record a quick connectivity matrix first.
6. Write the rule table (next section) before touching the firewall — decide first, configure second.
7. Delete the default allow-any LAN rule, add the documented allows, and enable logging of default-deny matches so every blocked packet is visible in the log.

## Security Controls and Tests

**The documented policy** — everything not listed as *allow* is dropped by the implicit default deny at the end of each zone's ruleset:

| # | From → to | Service / ports | Action | Reason |
| --- | --- | --- | --- | --- |
| R1 | user zone → server zone | TCP 80, 443 | allow | reach the internal web app |
| R2 | `192.168.10.10` only → server zone | TCP 22 | allow | SSH management, admin station only |
| R3 | user zone → firewall itself | TCP 443, UDP/TCP 53 | allow | firewall web UI and DNS resolver |
| R4 | user zone → guest zone | any | deny | workstations have no business on guest devices |
| R5 | guest zone → any other zone | any | deny | untrusted devices get no exceptions |
| R6 | server zone → user zone | any | deny | servers answer requests; they never initiate |
| R7 | any zone → outside (WAN) | any | deny | the lab stays isolated |

**Exceptions** — the only deviations from "deny everything," both deliberate:

- **E1 — permanent:** the user zone may reach the firewall itself (R3) for DNS and the management UI; no other zone can. The server uses static host entries instead — at three hosts that is enough, and in a larger lab DNS from the server zone would become another documented exception.
- **E2 — temporary:** during setup, a one-time SMB copy (TCP 445) from the user zone to the server was needed. The rule was added, used, removed, and the path re-verified as blocked.

**Tests** — each rule was validated by probing, not by assuming it works:

| # | Test | Method | Expected result |
| --- | --- | --- | --- |
| T1 | allowed web access | from CLIENT-01: `Test-NetConnection 192.168.20.10 -Port 443` / browser | page loads, HTTP 200 |
| T2 | allowed admin access | SSH from CLIENT-01 to SRV-01 | login prompt |
| T3 | guest → server blocked | from GUEST-01: browse or ping `192.168.20.10` | timeout; block logged on firewall |
| T4 | guest → user blocked | from GUEST-01: ping `192.168.10.10` | timeout; block logged |
| T5 | server cannot initiate | from SRV-01: `ping -c 3 192.168.10.10` | fails — only stateful replies flow |
| T6 | user → guest blocked | from CLIENT-01: ping the guest address | timeout (this path was open before hardening) |
| T7 | no path outside | from every zone: ping a public IP | fails everywhere; WAN has no uplink |

## Results and Evidence

**Before / after** (before = out-of-the-box pfSense with its default LAN rule):

| Path | Before | After |
| --- | --- | --- |
| user → server web app | allowed | allowed — R1 |
| any user host → any port, any zone | allowed by the default rule | only R1–R3; everything else dropped |
| user → guest zone | **allowed** — flat-network behavior | **blocked** — R4 |
| guest → server / user zone | blocked (no rules on guest interface) | blocked (unchanged) |
| server → user zone (initiating) | blocked | blocked (unchanged) |
| any zone → outside | blocked (empty WAN network) | blocked (unchanged) |

**Sample firewall log entries after hardening** (Status → System Logs → Firewall, trimmed to the relevant fields):

T3 — guest device attempts the server web app:

```text
2026-11-15 14:22:07  blocked  TCP  192.168.30.106:49152 → 192.168.20.10:443
                     in on OPT2 (guest) — matched default deny
2026-11-15 14:22:11  blocked  ICMP 192.168.30.106 → 192.168.20.10
                     in on OPT2 (guest) — matched default deny
```

T6 — user workstation probes the guest zone:

```text
2026-11-15 14:31:44  blocked  ICMP 192.168.10.10 → 192.168.30.106
                     in on LAN (user) — no rule matches, default deny
```

T1 — the allowed path, for contrast:

```text
CLIENT-01:  Test-NetConnection 192.168.20.10 -Port 443
            TcpTestSucceeded : True
```

**Test outcomes after hardening:** T1–T7 all passed. Before hardening, T6 failed — the default rule let the user zone reach the guest zone, which is exactly the flat-network behavior segmentation is meant to remove.

> Full-resolution screenshots (rulesets, log views, test outputs) and the exported firewall configuration backup are kept in the `evidence/` folder of this repository.

## Findings and Analysis

- **A default rule quietly undid the design.** pfSense ships with "allow user zone to any," so out of the box the trusted zone could reach the guest zone — segmentation existed only on the other interfaces until that one rule was deleted.
- **A DHCP lease is not connectivity.** GUEST-01 received an address and gateway immediately but had zero reachability. Joining a segment grants an address, not access.
- **Stateful inspection does half the work.** Allowing user → server web (R1) did not open server → user; T5 shows that replies flow but new connections from the server are dropped.
- **Deny is silent.** Blocked probes time out rather than being refused, so timeouts alone are ambiguous — the firewall log is the ground truth for what was dropped and why.
- **Documentation first made testing objective.** Every test maps to a row in the rule table, so a pass or fail is a statement about policy, not an opinion.

## Root Cause

The weakness was structural, not a broken setting: a network without deliberate boundaries treats every host as equally trusted, and a firewall's out-of-the-box rule assumes a single inside network that only faces outward. Until someone defines the zones, writes down the intended traffic, and encodes "allow only this" as rules, the network remains flat in practice no matter how many interfaces exist.

## Potential Impact

If the same flat condition existed on a real home or small-office network:

- **Compromised guest or IoT device** → free reach into servers and workstations; the blast radius of one infection is the entire network.
- **Phished workstation** → access to every service on the server, including management ports never meant for users.
- **No containment for malware** → worm-style lateral movement has no checkpoint to cross.
- **No signal in the logs** → where "allow any" governs, nothing is ever blocked, so there is nothing anomalous to notice.

Affected parties would be everyone on the network, the confidentiality and availability of the server and its app, and — in a home setting — personal devices sharing a segment with untrusted guests.

## Mitigations and Defensive Content

Changes made (details in the rule table above):

- Three zones on separate interfaces and subnets, each with a deny-by-default ruleset.
- The default allow-any rule replaced by the documented allows R1–R3; firewall management restricted to the user zone.
- Logging enabled for default-deny matches on every interface, so every dropped packet is visible with source, destination, and interface.

Log signals worth reviewing regularly:

| Log signal | Likely meaning | Why it matters |
| --- | --- | --- |
| Blocked packets from the guest zone | a guest device trying to reach services | first sign of an infected guest device |
| Blocked connections initiated by the server | the server reaching toward user devices | classic compromised-server pattern |
| Blocked attempts at the firewall UI from server/guest zones | management probing | something hunting for the firewall itself |
| Any packet matching on the WAN path | attempted egress | isolation broken — investigate immediately |

## Validation and Retest

After removing the temporary SMB exception (E2), the full test matrix was re-executed:

- **T1** — the web app loads from CLIENT-01; `TcpTestSucceeded: True` on port 443.
- **T2** — SSH to SRV-01 works from the admin station; the rule is scoped to `192.168.10.10`.
- **T3 / T4** — guest probes time out; the firewall log shows default-deny matches on the guest interface.
- **T5** — SRV-01 cannot start a connection toward the user zone; replies to user-initiated sessions still flow.
- **T6** — user → guest is now blocked and logged; before hardening this path was open.
- **T7** — no zone reaches the outside; the WAN network is empty and no rule would pass traffic anyway.
- **E2 removal verified** — an SMB probe to the server now times out and is logged as blocked.
- **Rule review** — every active rule maps to a row in the documented table; nothing undocumented remains.

## Limitations and Assumptions

- One host per zone; a fuller lab would exercise the same policy at greater scale.
- "Outside" is an empty network — egress blocking is proven structurally (no uplink) and by rules, but not against a live internet.
- The lab runs on VirtualBox internal networks, not physical switches or VLANs; 802.1Q behavior is not exercised.
- Blocked verdicts rely on timeouts plus firewall logs; no IDS/IPS was deployed.
- The setup is pfSense-specific in its UI, though the model — per-zone interfaces, default deny, documented allows — transfers to any stateful firewall.

## Lessons Learned and Future Improvements

**Lessons**

1. Write the policy before the rules — the rule table is the design document; the firewall is just where it gets typed in.
2. Deny by default, allow by exception, and log the denials — invisible blocks cannot be investigated.
3. Test both directions: allowed paths prove nothing about blocked ones, and half-verified is not verified.
4. Exceptions need an expiry — the temporary SMB rule was only temporary because it was removed and re-tested.

**Future improvements**

- Place my AD-domain lab behind this firewall — DC in the server zone, clients in the user zone — turning the two projects into one defense-in-depth lab.
- Add a simulated WAN (NAT network) and a DMZ web server to practice secure service exposure and port forwarding.
- Run Suricata on FW01 to alert, not just log.
- Move the zones onto VLANs with a managed switch to practice 802.1Q tagging.

## Cleanup and Teardown

1. Export anything worth keeping first: the firewall configuration backup (Diagnostics → Backup & Restore, XML), rule screenshots, and log excerpts into the repository's `evidence/` folder.
2. Shut down and delete GUEST-01, SRV-01, CLIENT-01, and FW01 in VirtualBox, including their virtual disks.
3. Remove the four internal networks (File → Tools → Network Manager).
4. Delete the ISOs.
5. Keep this write-up, the rule table, and the evidence folder — the rest of the lab is disposable by design.

## References

- [Firewall — pfSense documentation](https://docs.pfsense.org/en/latest/firewall/index.html)
- [VirtualBox manual, Chapter 6: Virtual Networking](https://www.virtualbox.org/manual/ch06.html)
- [Test-NetConnection — Microsoft Learn](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection)
- [NIST SP 800-41 Rev. 1, Guidelines on Firewalls and Firewall Policy](https://csrc.nist.gov/publications/detail/sp/800-41/rev-1/final)
- [CIS Controls](https://www.cisecurity.org/controls)
- [What is network segmentation? — Cloudflare](https://www.cloudflare.com/learning/access-management/what-is-network-segmentation/)
