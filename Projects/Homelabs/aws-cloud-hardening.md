# Hardening a HomeLab Cloud Sandbox

*Least privilege, private storage, and audit logging in a small personal cloud environment.*

**Skills shown:** AWS core services (IAM, S3, EC2, CloudTrail) · least-privilege IAM design · S3 access controls · security groups and network access control · CloudTrail log review · cloud cost hygiene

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

I built a small personal cloud environment — one IAM user, one private S3 bucket, one hardened EC2 instance, and a CloudTrail trail — to practice securing cloud infrastructure the way a small team should: a least-privilege identity, storage that cannot be exposed publicly, network access restricted to known paths, and an audit trail of every important action. Everything ran inside a Free Tier account I own, with a budget alert as a guardrail and a strict teardown routine when finished.

The security problem it addresses: cloud accounts drift into risky states because fast, permissive choices are the path of least resistance. Quick-start setups use over-broad IAM policies, buckets that can be made public with one policy change, security groups open to the world, and no easy answer to "who did what, when?". This project moves the lab from that state to a hardened one, and proves the difference with repeatable tests and before/after evidence.

## Scenario and Security Question

A one-person "team" needs a sandbox that mirrors how a small business uses the cloud: one operator, a private data store, one workload that reads that data, and a requirement that everything done in the account is attributable.

The three security questions this project answers:

1. **Least privilege** — does the operator identity have only the access its role requires, and nothing more?
2. **Private by default** — is private data provably unreachable from the public internet, both at the storage layer and the network layer?
3. **Accountability** — is every important action (API call, console sign-in, denied request) recorded with who, what, when, and from where?

## Scope and Safety Boundaries

**In scope:** IAM least-privilege policies, S3 Block Public Access and bucket policies, VPC security groups, CloudTrail management-event logging, AWS Budgets alerts, and teardown hygiene.

**Out of scope:** production workloads, real or personal data, other people's accounts, multi-account landing zones, and any offensive tooling. This is a defensive configuration and validation exercise only.

**Isolation:** everything runs in a personal Free Tier sandbox account that I own, in a single region (`us-east-1`), holding only synthetic test files. The account contains nothing real to leak, is disposable by design, and the root user is protected with MFA and never used for daily work.

## Prerequisites

- A personal AWS account with Free Tier eligibility (a local cloud emulator such as LocalStack can substitute at zero cost, though console screenshots below are from real AWS)
- AWS CLI v2 installed and configured with a named profile
- Basic familiarity with Linux administration and JSON
- Time: roughly a weekend — about 2 hours to build, 2 hours to harden, test, and collect evidence

## Architecture Diagram

```mermaid
%%{init: {"flowchart": {"padding": 32, "nodeSpacing": 80, "rankSpacing": 80}}}%%
flowchart TB
    subgraph ACCT["Personal AWS account — sandbox, us-east-1"]
        direction TB
        IAM["IAM · lab-operator user<br/>scoped policies · root unused"]
        S3["S3 · lab-private-bucket<br/>Block Public Access · SSE-S3"]
        VPC["VPC · 10.0.0.0/16<br/>default security group emptied"]
        EC2["EC2 · lab workload (t3.micro)<br/>SG: SSH from admin IP only · IMDSv2"]
        CT["CloudTrail · trail<br/>management events · all regions"]
    end
    ADMIN["Administrator workstation"] -->|"SSH from one allowed IP"| EC2
    ADMIN -->|"CLI / console as lab-operator"| IAM
    EC2 -->|"s3:GetObject via lab-app-role"| S3
    IAM -.->|"logged by"| CT
    EC2 -.->|"logged by"| CT
    INTERNET["Public internet"] -.-x|"no path to private data"| ACCT

    classDef aws fill:#EFF6FF,stroke:#4C6EF5,stroke-width:2px,color:#243447
    classDef external fill:#F8FAFC,stroke:#94A3B8,stroke-width:1.5px,color:#243447
    classDef blocked fill:#F1F5F9,stroke:#94A3B8,stroke-width:1px,color:#64748B,stroke-dasharray:4 3
    class IAM,S3,VPC,EC2,CT aws
    class ADMIN external
    class INTERNET blocked
```

| Resource | Type | Purpose |
| --- | --- | --- |
| `lab-private-bucket` | S3 bucket | Private storage for synthetic test files; Block Public Access on, SSE-S3 encryption, versioning |
| `lab-operator` | IAM user | Day-to-day identity with scoped policies; root reserved for billing emergencies |
| `lab-app-role` | IAM role | Instance profile the workload uses to read the bucket — read-only, one bucket |
| VPC / SG | Network | Isolated lab network; security group allows SSH from one admin IP only |
| Trail | CloudTrail | Management events, all regions, read + write — the durable audit record |
| Lab budget | AWS Budgets | Email alert at a low monthly threshold so the sandbox can never run away in cost |

## Setup and Configuration

1. Enable MFA on the account root user and create the IAM operator user `lab-operator`. As in most quick-start guides, it initially received `AdministratorAccess` — the "before" state this project hardens away. Its access keys live only in a local AWS CLI named profile, never in the repository.
2. Create the VPC (`10.0.0.0/16`) with one subnet for the workload, and edit the default security group to remove all inbound rules so nothing inherits open access.
3. Create `lab-private-bucket` with all four S3 Block Public Access settings, default SSE-S3 encryption, and versioning on.
4. Create the `lab-app-role` instance profile with a tightly scoped permissions policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadOnlySpecificBucket",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:ListBucket"],
      "Resource": [
        "arn:aws:s3:::lab-private-bucket",
        "arn:aws:s3:::lab-private-bucket/*"
      ]
    }
  ]
}
```

5. Launch a `t3.micro` EC2 instance into the subnet, attach `lab-app-role`, require IMDSv2 (token-based metadata access), and apply a security group whose only inbound rule is SSH (TCP 22) from my current admin IP — the launch wizard's "Anywhere" default was explicitly replaced.
6. Create a CloudTrail trail for management events — all regions, read and write, with log file validation on. The first copy of management events is free, and Event history already provides 90 days of lookup; the trail adds the durable record.
7. Set a budget with an alert threshold at $5 for the month, so an accidentally left-running resource emails me before it costs anything real.
8. Capture the "before" state for the later comparison: the launch-wizard security group rules, the operator's attached policies, and a CloudTrail Event-history export.

## Security Controls and Tests

Each control was validated by trying to break it, not by assuming it works:

| # | Test | Method | Expected result |
| --- | --- | --- | --- |
| T1 | Over-privileged identity | As `lab-operator`, attempt `iam:CreateUser` and `iam:AttachUserPolicy` | **Denied** — operator policy grants no IAM rights |
| T2 | Public bucket exposure | As admin, attempt to attach a bucket policy granting `s3:GetObject` to `Principal: "*"` | **Denied** — Block Public Access rejects the call even for an administrator |
| T3 | Private object access | Read an object via the instance role; then fetch the same object URL from an unauthenticated host | Role read succeeds; unauthenticated request gets `403 AccessDenied` |
| T4 | Network restriction | Port-scan the instance's public IP from a network outside the allowed admin IP | All ports filtered; even SSH times out |
| T5 | Audit trail | Run the denied T1 action and an allowed S3 read, then review Event history | Both the `AccessDenied` event and the successful `GetObject` appear with identity, IP, and time |
| T6 | IMDSv2 enforcement | From the instance, request metadata without a session token | **401 Unauthorized** — IMDSv1-style requests are refused |
| T7 | Budget alert | Check the budget's threshold and confirmed notification email | Alert active at the $5 monthly threshold |

## Results and Evidence

**Before / after the hardening changes** (before values captured in setup step 8):

| Setting | Before | After |
| --- | --- | --- |
| Daily identity | `AdministratorAccess` (quick-start habit) | `lab-operator` with scoped read/write policies |
| S3 public access | Block Public Access not verified | All four settings **on**, account and bucket level |
| Security group inbound | SSH open to `0.0.0.0/0` (launch-wizard default) | SSH from **one** admin IP only |
| Instance metadata | IMDSv1 allowed | **IMDSv2 required** (token-based) |
| Audit logging | Event history only (90 days, no archive) | CloudTrail trail, all regions, read + write |
| Cost guardrail | none | Budget alert at $5/month |

**Sanitized log excerpts** (CloudTrail, trimmed to the relevant fields):

T2 — Block Public Access rejecting a public bucket policy (the `errorCode` tells the story):

```json
{
  "eventVersion": "1.10",
  "userIdentity": { "type": "IAMUser", "userName": "lab-operator" },
  "eventTime": "2026-11-14T18:03:22Z",
  "eventSource": "s3.amazonaws.com",
  "eventName": "PutBucketPolicy",
  "errorCode": "AccessDenied",
  "errorMessage": "Access Denied",
  "sourceIPAddress": "REDACTED_HOME_IP",
  "requestParameters": { "bucketName": "lab-private-bucket" }
}
```

T5 — a denied IAM action leaving a full record (the audit trail works even when the request fails):

```json
{
  "eventVersion": "1.10",
  "userIdentity": { "type": "IAMUser", "userName": "lab-operator" },
  "eventTime": "2026-11-14T18:05:41Z",
  "eventSource": "iam.amazonaws.com",
  "eventName": "CreateUser",
  "errorCode": "AccessDenied",
  "errorMessage": "User: arn:aws:iam::REDACTED-ACCOUNT:user/lab-operator is not authorized to perform: iam:CreateUser",
  "sourceIPAddress": "REDACTED_HOME_IP"
}
```

T3 — a successful read via the instance role (the intended path works):

```json
{
  "eventVersion": "1.10",
  "userIdentity": { "type": "AssumedRole", "sessionContext": { "sessionIssuer": { "userName": "lab-app-role" } } },
  "eventTime": "2026-11-14T18:12:07Z",
  "eventSource": "s3.amazonaws.com",
  "eventName": "GetObject",
  "sourceIPAddress": "REDACTED_INSTANCE_IP",
  "resources": ["arn:aws:s3:::lab-private-bucket/secret.txt"]
}
```

**Test outcomes after hardening:** T1–T7 all passed. Before hardening, T1 and T2 were the live risks: the operator's `AdministratorAccess` policy allowed both user creation and bucket-policy changes, and with Block Public Access off, the public policy attempted in T2 would have been accepted.

> Full-resolution screenshots (console pages, CLI output) and the exported CloudTrail JSON live in the `evidence/` folder of this repository, with account IDs, ARNs, and IPs scrubbed.

## Findings and Analysis

- **Broad policies are the default convenience.** The fastest way to get work done in a new account is to attach `AdministratorAccess` or use the root user; most tutorials do exactly that. The lab's "before" state was exactly that, and scoping it down took deliberate effort.
- **Public exposure is one policy change away.** With Block Public Access off, a single one-line `PutBucketPolicy` would have made the bucket world-readable. The guardrail that stops it is invisible until you try to violate it (T2) — and it holds even against an administrator, which is the point.
- **The network layer fails open by default.** The launch wizard's default source for SSH is "Anywhere" (`0.0.0.0/0`), one of the most common cloud misconfigurations. Scanning from a different network (T4) is the only honest way to prove the fix.
- **Denials are loggable, and that is the point.** CloudTrail records denied calls too, so an attacker's failed reconnaissance becomes evidence. Event history alone caps at 90 days with no archive; a trail preserves the record.

## Root Cause

The weakness was not a single misconfiguration but an incentive problem: clouds optimize for onboarding speed, not restraint. Permissive defaults and broad managed policies minimize time-to-first-success, and nothing in the console pushes back until someone deliberately enables the guardrails. Until least privilege, public-access blocks, network restrictions, and logging are chosen consciously, the account quietly runs without all four.

## Potential Impact

If the same conditions existed in a real environment:

- **Over-privileged identity** → one phished access key grants full account control, including the ability to delete the audit trail itself.
- **Public-capable storage** → one mistaken policy attach exposes data to the internet. The Capital One incident (2019) chained an SSRF against instance metadata into role credentials and exfiltrated roughly 100 million customer records from S3.
- **Open security group** → the workload is exposed to continuous scanning and brute force from the whole internet.
- **No audit trail** → an intrusion cannot be reconstructed or attributed; once the 90-day Event history window passes, the evidence is gone.
- **No cost guardrail** → crypto-mining malware in a compromised account can run up a five-figure bill in hours.

Affected parties would be anyone whose data the account holds and the account owner, who pays for both the breach and the compute.

## Mitigations and Defensive Content

Preventive changes made (details in the before/after table above):

- Operator policy scoped to specific actions and resources; no IAM or bucket-policy rights, and `AdministratorAccess` detached.
- Account-level and bucket-level S3 Block Public Access — defense in depth, so removing one layer does not re-expose the data.
- Security group narrowed to SSH from a single admin IP, and the default security group emptied so new resources inherit nothing open.
- IMDSv2 required, closing the SSRF-to-credentials path that metadata-service attacks abuse.
- CloudTrail trail with log file validation, delivering the audit record to a separate logging location.

Detection content — the CloudTrail events worth alerting on in any account:

| Event | Meaning | Why it matters |
| --- | --- | --- |
| `ConsoleLogin` with `errorMessage` set | Failed console sign-in | Credential-stuffing signal; bursts across users mean spraying |
| `AccessDenied` bursts | Repeated denials from one identity | Privilege exploration — someone is mapping what they can do |
| `PutBucketPolicy` | Bucket policy changed | The most direct path to public exposure |
| `PutAccountPublicAccessBlock` | Block Public Access modified | Watch for it being *disabled*; should be rare or never |
| `CreateUser` / `AddUserToGroup` | New identity or elevation | Classic persistence move after initial access |
| `DeleteTrail` / `StopLogging` | Audit trail tampering | An attacker covering tracks; the highest-severity signal in this list |

## Validation and Retest

After applying the changes, the full test matrix was re-executed against the hardened account:

- **T1** — `iam:CreateUser` as operator still returns `AccessDenied`, and the denial is logged.
- **T2** — the public-policy attempt is still rejected by Block Public Access, with `errorCode: AccessDenied` in the trail.
- **T3** — the instance role reads the object; the same object URL from an unauthenticated host returns `403`.
- **T4** — a port scan from an external network shows every port filtered, including SSH from the non-admin host.
- **T5** — Event history shows both the denied and successful calls with full identity, source IP, and timestamps.
- **T6** — a tokenless metadata request returns `401`; the token-based request succeeds.
- **T7** — the budget page confirms the alert is active and tied to a verified email.
- **Drift check** — the access tests were re-run a week later with unchanged results, confirming the hardening persisted.

## Limitations and Assumptions

- A single-account, single-operator sandbox; enterprise cloud security adds multi-account structure, service control policies, and centralized logging, all out of scope here.
- CloudTrail's free tier covers management events only; S3 data events would cost money and were not enabled.
- Log excerpts are trimmed and sanitized (account IDs and IPs redacted); full exports live in `evidence/`.
- Testing was manual CLI/console work, not automated drift detection; a production approach would express this environment as code.
- The "before" state is this lab's own baseline, chosen to mirror common quick-start configurations, not a scientific sample of real accounts.

## Lessons Learned and Future Improvements

**Lessons**

1. Cloud guardrails are opt-in. Every meaningful control in this project existed only because it was deliberately enabled.
2. Least privilege must be proven by attempting forbidden actions (T1), not assumed from a policy document.
3. Logging is not just for intrusions — the CloudTrail record settled two "did I actually change that?" questions during the project itself.
4. Teardown is a security control. Deleting resources when finished shrinks the attack surface to zero and the bill along with it.

**Future improvements**

- Rebuild the environment as code (Terraform or CloudFormation) so the hardening is repeatable and reviewable in diffs.
- Add GuardDuty for managed threat detection on top of the CloudTrail signal.
- Apply an SCP that denies disabling Block Public Access or CloudTrail, so the guardrails survive a compromised operator.
- Add a VPC gateway endpoint for S3 with a restrictive endpoint policy, so bucket traffic never leaves the AWS network.

## Cleanup and Teardown

1. Export anything worth keeping first: sanitized CloudTrail excerpts and console screenshots into the repository's `evidence/` folder.
2. Terminate the EC2 instance, delete its security group, and release the Elastic IP if one was used.
3. Empty and delete `lab-private-bucket` — a versioned bucket needs all object versions deleted first.
4. Delete the CloudTrail trail and its log-delivery resources, then remove the `lab-operator` user and `lab-app-role` role.
5. Delete the budget, then confirm in Cost Explorer that no charges are accruing.
6. Keep this write-up and the evidence folder — the rest of the lab is disposable by design.

## References

- [S3 Block Public Access — AWS documentation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [IAM best practices (least privilege) — AWS documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Security groups for EC2 instances — AWS documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-security-groups.html)
- [EC2 Instance Metadata Service (IMDSv2) — AWS documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html)
- [CloudTrail user guide — AWS documentation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)
- [Viewing CloudTrail Event history — AWS documentation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events-console.html)
- [Managing costs with budgets — AWS documentation](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [AWS Free Tier](https://aws.amazon.com/free/)
- [LocalStack — local cloud emulator](https://localstack.cloud/)
- [AWS Well-Architected Framework, Security Pillar](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)
- [Defense in depth against SSRF with IMDSv2 — AWS Security Blog](https://aws.amazon.com/blogs/security/defense-in-depth-open-firewalls-reverse-proxies-ssrf-vulnerabilities-ec2-instance-metadata-service/)
- [NIST SP 800-144, Guidelines on Security and Privacy in Public Cloud](https://csrc.nist.gov/pubs/sp/800/144/final)
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
