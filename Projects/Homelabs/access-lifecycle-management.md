# Access Lifecycle Management with Keycloak

*Onboarding, role changes, and offboarding in a small single-sign-on lab.*

**Skills shown:** Keycloak administration · OIDC / single sign-on · role-based access control · MFA enforcement (TOTP) · access auditing · Docker Compose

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

I built a small single-sign-on lab — Keycloak as the identity provider (IdP) plus two applications that trust it, Grafana and a tiny internal status page — to practice managing the full life of a user's access the way a small company should: roles and groups defined once, permissions granted only through them, MFA for everyone, and every login and access change logged.

The security problem it addresses: in small setups, each application manages its own local accounts, permissions are granted directly to individuals "to save time", there is no second factor, and offboarding means hoping someone remembers to delete the account. This project replaces that per-app model with centralized, role-based access, then proves the lifecycle works — onboarding, a role change, and offboarding — with repeatable tests and event-log evidence, including proof that a removed user cannot keep using their account.

## Scenario and Security Question

A small team needs three roles: a **viewer** who only reads dashboards, a **developer** who builds dashboards and uses an internal tool, and a **platform admin** who manages the Grafana organization. Everyone signs in once through Keycloak and gets exactly the access their current role requires.

The three security questions this project answers:

1. **Least privilege** — does every account have only the access its role requires, and nothing more?
2. **Lifecycle correctness** — do onboarding and role changes actually take effect, and can an offboarded user really not get back in or stay logged in?
3. **Accountability** — is every login and every access change recorded and attributable?

## Scope and Safety Boundaries

**In scope:** Keycloak realm administration (users, groups, required actions, events), OIDC client configuration for Grafana and oauth2-proxy, group-to-role mapping, TOTP MFA, brute-force detection, and lifecycle testing.

**Out of scope:** multi-realm or enterprise federation, SAML, SCIM / HR-driven provisioning, and any offensive tooling. This is a defensive configuration and validation exercise only.

**Isolation:** everything runs as Docker containers on a single Ubuntu Server VM on a VirtualBox host-only network (`192.168.60.0/24`) with no internet access once the images are pulled. The realm `homelab` is disposable, uses lab-only passwords, contains no real personal data, and the VM has a clean snapshot to roll back to.

## Prerequisites

- Host machine with ~8 GB RAM and ~40 GB free disk
- VirtualBox (free) and an Ubuntu Server 22.04+ ISO; Docker Engine with the Compose plugin
- Basic familiarity with Linux containers, the OAuth/OIDC flow at a high level, and a browser with dev tools
- Time: about a weekend — 2–3 hours to build, 1–2 hours to run the lifecycle tests

## Architecture Diagram

```mermaid
%%{init: {"flowchart": {"padding": 32, "nodeSpacing": 80, "rankSpacing": 80}}}%%
flowchart TB
    subgraph LAB["homelab realm — Docker network iam-lab on VM 192.168.60.10 (isolated)"]
        direction TB
        KC["keycloak · :8080<br/>IdP — users, groups, TOTP MFA, events"]
        DB["keycloak-db · PostgreSQL 16<br/>realm persistence"]
        GRAF["grafana · :3000<br/>OIDC client — role from groups claim"]
        OAP["oauth2-proxy · :4180<br/>OIDC gateway — group allow list"]
        APP["status-app · :80<br/>protected internal page"]
        USER["lab browser on the host"]
        USER -->|"dashboard login"| GRAF
        USER -->|"internal app login"| OAP
        GRAF -->|"OIDC redirect"| KC
        OAP -->|"OIDC redirect"| KC
        OAP --> APP
        KC --- DB
    end
    INET["Internet — blocked for lab VM"] -.-x LAB

    classDef idp fill:#EFF6FF,stroke:#4C6EF5,stroke-width:2px,color:#243447
    classDef app fill:#F8FAFC,stroke:#94A3B8,stroke-width:1.5px,color:#243447
    classDef blocked fill:#F1F5F9,stroke:#94A3B8,stroke-width:1px,color:#64748B,stroke-dasharray:4 3
    class KC,DB idp
    class GRAF,OAP,APP,USER app
    class INET blocked
```

| System | Role | Purpose |
| --- | --- | --- |
| keycloak | Keycloak 26 — IdP (`:8080`) | realm `homelab`: users, groups, MFA, events |
| keycloak-db | PostgreSQL 16 | realm storage |
| grafana | Grafana 11 (`:3000`) | dashboard app; OIDC login, role derived from the `groups` claim |
| oauth2-proxy | v7 (`:4180`) | OIDC gate in front of the internal app |
| status-app | nginx (`:80`) | static page — the protected resource |

## Setup and Configuration

1. Create an Ubuntu Server VM (2 vCPU, 4 GB RAM) on a host-only network `192.168.60.0/24`, static IP `192.168.60.10`, and install Docker Engine with the Compose plugin.
2. Write a `docker-compose.yml` with the five services above on a bridge network `iam-lab`; Keycloak runs with `KC_BOOTSTRAP_ADMIN_USERNAME`/`_PASSWORD` set to lab-only values.
3. Create the realm `homelab` and turn on logging: **Realm Settings → Events** — save login events (including errors) and save admin events with representations, so every access change leaves a record.
4. Create the groups and fix the role model in one table. **Role-and-permission matrix** — roles are defined once here and enforced everywhere; permissions attach only to groups, never directly to users:

| Role | Keycloak group | Grafana (from `groups` claim) | Internal app (oauth2-proxy) | Keycloak admin | Test user |
| --- | --- | --- | --- | --- | --- |
| Viewer | `grp-viewers` | Viewer — view dashboards | **denied** | none | `carol` |
| Developer | `grp-developers` | Editor — build dashboards | **allowed** | none | `sam` |
| Platform admin | `grp-platform-admins` | Admin — manage org & datasources | **allowed** | none | `priya` |
| Break-glass | — (no app groups) | no access | **denied** | full realm admin | `kc-admin` |

5. Create two confidential OIDC clients, `grafana` and `internal-app`, and add a shared client scope with a **Group Membership mapper** (claim name `groups`) so both apps receive the user's groups in the token and userinfo.
6. Configure Grafana's generic OAuth client — role comes from the group claim, and strict mapping means *no group → no login* instead of a default role:

```ini
[auth.generic_oauth]
name = Keycloak
enabled = true
client_id = grafana
client_secret = <from realm>
auth_url = http://192.168.60.10:8080/realms/homelab/protocol/openid-connect/auth
token_url = http://192.168.60.10:8080/realms/homelab/protocol/openid-connect/token
api_url = http://192.168.60.10:8080/realms/homelab/protocol/openid-connect/userinfo
role_attribute_path = contains(info.groups[*], 'grp-platform-admins') && 'Admin' || contains(info.groups[*], 'grp-developers') && 'Editor' || contains(info.groups[*], 'grp-viewers') && 'Viewer'
role_attribute_strict = true
```

7. Run oauth2-proxy in front of the status app with a group allow list:

```bash
--provider=keycloak-oidc
--oidc-issuer-url=http://192.168.60.10:8080/realms/homelab
--client-id=internal-app
--allowed-group=grp-developers
--allowed-group=grp-platform-admins
--upstream=http://status-app
```

8. Enable MFA and lockout: set **Configure OTP** as a default required action (every user enrolls an authenticator app at first login), and turn on brute-force detection — 5 failures, 15-minute temporary lockout.
9. Create the users from the matrix (`carol`, `sam`, `priya`, plus break-glass `kc-admin` in no app groups), take a **baseline snapshot**, and export the default state of the realm and Grafana for the before/after comparison.

## Security Controls and Tests

Each lifecycle event was validated from the user's perspective, not by trusting the admin console:

| # | Lifecycle event | Test | Method | Expected result |
| --- | --- | --- | --- | --- |
| T1 | Onboarding | a new user gets exactly its role | create `carol`, add to `grp-viewers`, first login on both apps | forced TOTP enrollment; Grafana **Viewer**; internal app **403** |
| T2 | Role change | permissions follow the group, not the person | move `carol` to `grp-developers`, log in again | Grafana **Editor**; internal app **200**; user management still denied |
| T3 | Offboarding | removed users cannot keep using accounts | disable `sam`, sign out all his sessions, wait for token refresh | new login denied (`user_disabled`); open Grafana session dies at next refresh |
| T4 | MFA | a password alone is never enough | valid password, then cancel or mistype the OTP step | login blocked; correct code succeeds |
| T5 | Excessive access | no group → no access | log into Grafana as a user in no groups (`kc-admin`) | login **denied** by strict role mapping — no default Viewer |
| T6 | Audit trail | every change is recorded | open the Events page after T1–T3 | admin and login events present for every action |

## Results and Evidence

**Default state of fresh installs vs. final configuration** (defaults captured in step 9):

| Setting | Before | After |
| --- | --- | --- |
| Authentication | per-app local accounts (Grafana `admin`/`admin`) | Keycloak SSO for both apps |
| MFA | none — password only | TOTP required at first login, for every user |
| Brute-force detection | off | **5 failures → 15-minute lock** |
| Login events | not saved | saved, errors included |
| Admin events | not saved | saved, with representations |
| Grafana role for a valid login with no group | auto-assigned **Viewer** | login **denied** (`role_attribute_strict`) |
| Internal app | reachable by anyone with the URL | OIDC login + `grp-developers` / `grp-platform-admins` only |
| Offboarding | no defined process | disable → sign out all sessions → verify |

**Sample events captured after configuration** (trimmed to the relevant fields):

T1 — onboarding: account and group membership (admin events):

```text
Admin event — CREATE
  resourcePath:  users/c1a4e…  (carol)
  authDetails:   kc-admin · homelab
  2026-11-14 09:03:37

Admin event — CREATE
  resourcePath:  users/c1a4e…/groups/9d21b…  (carol → grp-viewers)
  authDetails:   kc-admin · homelab
  2026-11-14 09:04:12
```

T1 — first login, after completing the forced OTP enrollment:

```text
Event: LOGIN
  user:       carol
  clientId:   grafana
  details:    auth_method = openid-connect, username = carol
  ip:         192.168.60.1
  2026-11-14 09:07:58
```

T2 — role change: two membership events, nothing else touched:

```text
Admin event — DELETE
  resourcePath:  users/c1a4e…/groups/9d21b…  (removed from grp-viewers)
  2026-11-15 11:12:05

Admin event — CREATE
  resourcePath:  users/c1a4e…/groups/4e77f…  (added to grp-developers)
  2026-11-15 11:12:19
```

T3 — offboarding: the disable, then the denied login attempt:

```text
Admin event — UPDATE
  resourcePath:     users/77b2c…  (sam)
  representation:   { "enabled": [ "true", "false" ] }
  authDetails:      kc-admin · homelab
  2026-11-15 16:02:31

Event: LOGIN_ERROR
  error:      user_disabled
  user:       sam
  clientId:   grafana
  2026-11-15 16:09:40
```

**Test outcomes after configuration:** T1–T6 all passed. In the baseline run, T3's session check, T4, T5 and T6 all failed: a disabled user's open Grafana session kept working until its token naturally expired, login needed only a password, `kc-admin` received a Viewer account in Grafana, and the Events page was completely empty.

> Full-resolution screenshots (Event pages, access-denied responses, OTP prompts) and the exported event JSON are kept in the `evidence/` folder of this repository.

## Findings and Analysis

- **Per-app accounts guarantee drift.** Two apps each with local accounts means two places to create, change, and forget to remove access. One IdP makes the lifecycle a single, observable transaction.
- **"Authenticated" is not "authorized".** Grafana's convenient default — any valid SSO login gets at least Viewer — hands standing access to every account that exists, including break-glass ones. T5 proved it: `kc-admin`, who should have no app access at all, got a Viewer session. Strict role mapping flipped this to deny-by-default.
- **Disabling an account is not revoking it.** Blocking new logins was instant, but tokens already issued kept working until they expired. Offboarding must actively kill sessions and refresh tokens, or "we removed access" is only true hours later.
- **The audit trail is the offboarding proof.** Without saved events there is no way to answer "did the contractor try to get back in, and when exactly did we cut them off?" With `user_disabled` login errors next to the disable event, both questions have dated answers.

## Root Cause

The weakness was not a single bug but a default posture: applications ship for convenience — local admin accounts, lenient role fallback for anyone who authenticates, MFA optional, event logging off. Access decisions end up scattered across every app, and nobody owns the lifecycle. Until access is centralized, granted only through roles, and logged, the environment quietly runs on "everyone who can log in can use it".

## Potential Impact

If the same conditions existed in a real environment:

- **Local accounts, no MFA** → one phished or reused password opens every application; there is no second factor to stop it.
- **Default-Viewer fallback** → any account — including stale and administrative ones — can read business dashboards forever.
- **Unauthenticated internal app** → anyone who can reach the network reads the internal tool.
- **No revocation step** → offboarded staff and contractors keep working access for days after their last day.
- **No events** → account misuse is invisible, and an auditor's basic question — "who lost access, and when?" — is unanswerable.

Affected parties would be the whole team (confidentiality of dashboards and internal data), the integrity of the Grafana organization's configuration, and the company's ability to demonstrate access control to auditors or customers.

## Mitigations and Defensive Content

Preventive changes made (details in the before/after table above):

- One IdP for both applications; permissions exist only as group-to-role mappings in the matrix — never as direct, per-user grants.
- Strict Grafana role mapping and an oauth2-proxy group allow list, so both apps deny by default.
- TOTP for every user and brute-force detection on the realm.
- A defined offboarding runbook: disable the account → sign out all sessions → verify from the user's side that login fails and live sessions die.

**How excessive access was avoided** — three deliberate design choices:

1. **Permissions attach only to groups.** A user's entire reach is visible in one matrix row; there is no per-user override to drift, and a role change is one group move with an audit event (T2 proved nothing extra carried over).
2. **Deny by default everywhere.** A valid login with no group gets nothing: Grafana rejects the login outright and oauth2-proxy returns 403. The default-Viewer backdoor, the classic way accounts quietly over-accumulate access, no longer exists (T5).
3. **Administrative power stays out of the apps.** The break-glass realm admin has *no* application access at all, and no app role can touch realm settings — running the IdP is not running the business.

Detection content — a Sigma rule for the highest-signal lifecycle event, a login attempt by an already-offboarded account:

```yaml
title: Login Attempt by a Disabled Keycloak Account
status: experimental
description: >
  Detects a LOGIN_ERROR with error "user_disabled" — credentials for an
  offboarded account are still being used (by a person, a saved browser
  session, or a scheduled job).
logsource:
    category: authentication
    product: keycloak
detection:
    selection:
        type: LOGIN_ERROR
        error: user_disabled
    condition: selection
falsepositives:
    - Announced offboarding not yet communicated to the user
    - Stale scripts or CLI jobs not yet cleaned up
level: high
```

Events worth alerting on beyond this rule:

| Event | Meaning | Why it matters |
| --- | --- | --- |
| LOGIN_ERROR `user_disabled` | offboarded account tried to sign in | the strongest single post-offboarding signal |
| LOGIN_ERROR `user_temporarily_disabled` | brute-force lock tripped | credential attack against a valid account |
| Admin UPDATE on a user, `enabled=false` | offboarding executed | pairs the who/when with the attempts above |
| Admin events on `users/…/groups/…` | group membership changed | the only path to a role change — watch for out-of-window edits |

## Validation and Retest

After the final configuration, every test was re-run with fresh logins:

- **T1** — `carol` is prompted to enroll TOTP at first login, lands in Grafana as Viewer, and gets a 403 from the internal app.
- **T2** — after the group move and a fresh login, `carol` is Editor and can use the internal app; she still cannot manage users or datasources (that is `priya`'s Admin role alone).
- **T3** — `sam`'s login fails with `user_disabled` even with a still-valid TOTP code; his open Grafana tab stops working at its next token refresh, minutes after the disable.
- **T4** — password-only logins and mistyped codes are rejected; role changes and logins all work as before with a correct code.
- **T5** — `kc-admin` is refused by Grafana: no group means no role, and no role means no session.
- **T6** — the Events page shows every action above, attributable by user and timestamp.

Note verified along the way: role changes apply at the *next* login, not instantly inside an existing session — so the runbook for a role change is "move the group, then have the user sign in again".

## Limitations and Assumptions

- Scale is minimal (one realm, two apps, four accounts); enterprise concerns like multi-tenancy and org-to-role mapping are out of reach here.
- Keycloak runs in `start-dev` mode with plain HTTP — acceptable only on the isolated lab network; a real deployment needs TLS and a proper hostname.
- Onboarding is manual (admin console); no SCIM or HR-driven provisioning was set up.
- Evidence excerpts are trimmed for readability; full exports live in `evidence/`.
- All names, groups, and passwords are lab-only; no real personal data was used.

## Lessons Learned and Future Improvements

**Lessons**

1. An access change is only real when verified from the user's side — logging in as them — not when the admin console says "saved".
2. Deny-by-default never happens on its own; every default here granted more than any role required, and closing it took one flag per app.
3. Offboarding is a transaction — disable, revoke, verify — not a checkbox; the tokens outlive the flag unless you kill them.
4. "We have logs" is not "logs are being saved"; event saving is opt-in, and it has to be on before the day you need it.

**Future improvements**

- Automate onboarding with Keycloak's provisioning or SCIM against a mock HR source, so group assignment is never a manual click.
- Move from TOTP to WebAuthn/passkeys for phishing-resistant MFA.
- Ship events to a small SIEM or ELK stack instead of the built-in store, so evidence survives a compromised IdP.
- Add a scheduled review that lists users and groups and diffs them against the matrix — a lightweight access-certification stand-in.

## Cleanup and Teardown

1. Export anything worth keeping first: dump the saved login and admin events via the admin REST API (`/admin/realms/homelab/events` and `/admin-events`) into the repository's `evidence/` folder.
2. Run `docker compose down -v` on the VM to remove the containers and their volumes, including the realm database.
3. Shut down and delete the VM in VirtualBox, including its virtual disk, and remove the `192.168.60.0/24` host-only network.
4. Delete the Ubuntu Server ISO.
5. Keep this write-up and the evidence folder — the rest of the lab is disposable by design.

## References

- [Keycloak Server Administration Guide](https://www.keycloak.org/docs/latest/server_admin/)
- [Keycloak container guide — Running Keycloak in Docker](https://www.keycloak.org/server/containers)
- [Keycloak Events — Errors reference (API javadocs)](https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/events/Errors.html)
- [Grafana — Generic OAuth authentication setup](https://grafana.com/docs/grafana/latest/setup-grafana/configure-security/configure-authentication/generic-oauth/)
- [oauth2-proxy documentation — Keycloak provider and group restrictions](https://oauth2-proxy.github.io/oauth2-proxy/docs/)
- [Docker Compose overview](https://docs.docker.com/compose/)
- [MITRE ATT&CK T1078 — Valid Accounts](https://attack.mitre.org/techniques/T1078/)
- [MITRE ATT&CK T1098 — Account Manipulation](https://attack.mitre.org/techniques/T1098/)
- [NIST SP 800-63B, Digital Identity Guidelines (current revision)](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [SigmaHQ/sigma — detection rules repository](https://github.com/SigmaHQ/sigma)
