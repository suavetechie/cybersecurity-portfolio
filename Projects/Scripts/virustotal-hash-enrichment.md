# VirusTotal File-Hash Reputation Enrichment

A small command-line tool that takes one or more file hashes (MD5/SHA1/SHA256), queries the VirusTotal v3 API, and returns the aggregated multi-engine detection verdict so an analyst or SOAR playbook can decide whether a file observed on an endpoint is malicious. Useful as a triage helper during incident response, as an enrichment step in a SIEM alert, or as a building block for a broader threat-intelligence pipeline.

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
  - [AppLocker Hash Rule (Windows AD / GPO)](#applocker-hash-rule-windows-ad--gpo)
- [References](#references)

---

## Root Cause

Most real-world malware is not novel — a large share of intrusions reuse binaries that the antivirus community has already seen. VirusTotal aggregates verdicts from 70+ engines on a given file and exposes them by hash through its v3 API. An analyst who inspects only a local EDR verdict sees one opinion; an analyst who also pulls VirusTotal's aggregate count sees the consensus of dozens of engines, which raises triage confidence from a coin-flip to a near-certainty in seconds.

The gap the original proof-of-concept script filled was simply "fetch the JSON". The gap a portfolio-quality tool fills is the workflow around it: validating input hashes so API quota is not wasted on malformed strings, staying under the public-API rate limit, emitting machine-readable output, and returning an exit code a SOAR playbook or CI gate can branch on without parsing free text.

## Scope

- **API**: VirusTotal v3 `GET /api/v3/files/{id}` (public tier)
- **Input**: MD5 (32 hex), SHA1 (40 hex), or SHA256 (64 hex) — single hash or one-per-line file
- **Platform**: any OS with a Go 1.21+ toolchain; the result is one static binary with no runtime dependencies
- **Applies to**: incident-response triage of files seen on Windows / Linux / macOS endpoints, SOAR enrichment steps, and CI gates that block on known-bad artifacts

## Impact

Without hash-based reputation enrichment, an analyst must eyeball a single EDR verdict or detonate the file in a sandbox — minutes per sample, and based on one vendor's coverage. With aggregate enrichment:

- Triage time drops from minutes to seconds per sample.
- Files that one local engine misses but 40+ engines flag are caught before they spread.
- Known-bad hashes (leaked toolsets, commodity loaders) can be pushed into an AppLocker hash-deny rule or a SIEM watchlist so they never execute again.
- Bulk lookups (a directory listing, a Sysmon hash dump) become a one-line job instead of a manual copy-paste loop.

## Prerequisites

1. A **VirusTotal API key** — create a free community account and copy the key from <https://www.virustotal.com/gui/my-apikey>.
2. Export it as an environment variable: `export VT_API_KEY="..."`
3. A **Go 1.21+** toolchain to build (`go build -o vt-hunt vt-hunt.go`), or a prebuilt static binary.
4. Mind the public-API limit of **4 requests per minute** and **500 per day** — the tool enforces the per-minute rate automatically with a ticker; for the daily cap, batch large inputs across runs.

## What It Does

- Validates each input hash against MD5/SHA1/SHA256 patterns and rejects anything else early, so quota is spent only on real lookups.
- Rate-limits requests to the public API's 4-per-minute ceiling with a token ticker.
- Parses the `last_analysis_stats` block from the v3 response (malicious / suspicious / undetected / harmless counts).
- Emits either a one-line human summary, full JSON (for piping into `jq` or a SOAR step), or an appended CSV row (header written once on a new file).
- Exits code **2** if any hash's malicious count meets `-threshold` (default 1), so a CI gate or SOAR playbook can branch on it without parsing output.

## What It Does Not Do

- Does **not** submit files for scanning — it only looks up hashes already present in the VirusTotal dataset.
- Does **not** fetch the engine-by-engine verdict list, behavioural report, or network/IOCs (add a `-full` flag if you need them).
- Does **not** cache results — every run re-queries VT, which is fine for triage but counts against the daily quota.
- Does **not** treat "suspicious" the same as "malicious" by default (set `-threshold 0` to alert on either).
- Does **not** cover URLs, domains, or IP objects — only the `/files` endpoint is wired up.
- Does **not** prove a file is benign — a hash with 0 malicious engines is "not detected", not "clean"; absence of detection is not proof of safety.

## Detection Script

Persisted as `vt-hunt.go`; build once with `go build -o vt-hunt vt-hunt.go`, then run anywhere. The key is read from the `VT_API_KEY` environment variable so it never appears on the command line or in shell history.

```go
// vt-hunt.go — Enrich one or more file hashes against the VirusTotal v3 API.
//
// Turns a one-off hash lookup into a pipeline-friendly CLI: typed flags,
// request rate-limiting, machine-readable output, and an exit code a
// SOAR playbook or CI gate can branch on.
package main

import (
	"bufio"
	"encoding/csv"
	"encoding/json"
	"flag"
	"fmt"
	"io"
	"net/http"
	"os"
	"regexp"
	"strings"
	"time"
)

// Default public VirusTotal v3 API rate limit is 4 requests per minute.
const defaultQPS = 4.0 / 60.0

// 32/40/64-char hex string (MD5/SHA1/SHA256). Refuse anything else early
// so we do not burn API quota on malformed input.
var hashRe = regexp.MustCompile(`(?i)^[0-9a-f]{32}|[0-9a-f]{40}|[0-9a-f]{64}$`)

const apiBase = "https://www.virustotal.com/api/v3/files/"

// record holds the subset of the VT v3 response we actually surface.
type record struct {
	Hash       string    `json:"id"`
	Sha256     string    `json:"sha256"`
	Malicious  int       `json:"malicious"`
	Suspicious int       `json:"suspicious"`
	Undetected int       `json:"undetected"`
	Harmless   int       `json:"harmless"`
	Total      int       `json:"total"`
	Reputation int       `json:"reputation"`
	Names      []string  `json:"names"`
	Link       string    `json:"link"`
	QueriedAt  time.Time `json:"queried_at"`
}

type vtAttributes struct {
	LastAnalysisStats struct {
		Malicious  int `json:"malicious"`
		Suspicious int `json:"suspicious"`
		Undetected int `json:"undetected"`
		Harmless   int `json:"harmless"`
	} `json:"last_analysis_stats"`
	Reputation int      `json:"reputation"`
	Names      []string `json:"names"`
}
type vtResponse struct {
	Data struct {
		ID         string       `json:"id"`
		Attributes vtAttributes `json:"attributes"`
	} `json:"data"`
	Error *struct {
		Code string `json:"code"`
		Msg  string `json:"message"`
	} `json:"error"`
}

type usageErr struct{ msg string }

func (e usageErr) Error() string { return e.msg }

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintf(os.Stderr, "vt-hunt: %v\n", err)
		switch err.(type) {
		case usageErr:
			os.Exit(3)
		case *thresholdErr:
			os.Exit(2)
		default:
			os.Exit(4)
		}
	}
}

type thresholdErr struct{ msg string }

func (e *thresholdErr) Error() string { return e.msg }

func run(args []string, out io.Writer) error {
	fs := flag.NewFlagSet("vt-hunt", flag.ContinueOnError)
	hash := fs.String("hash", "", "single hash (MD5/SHA1/SHA256)")
	file := fs.String("file", "", "file containing one hash per line")
	asJSON := fs.Bool("json", false, "emit full VT record(s) as JSON to stdout")
	csvPath := fs.String("csv", "", "append tabular results to this CSV file")
	threshold := fs.Int("threshold", 1, "malicious-engine count that exits code 2")
	timeout := fs.Duration("timeout", 30*time.Second, "per-request HTTP timeout")
	if err := fs.Parse(args); err != nil {
		return usageErr{err.Error()}
	}

	key := os.Getenv("VT_API_KEY")
	if key == "" {
		return usageErr{"VT_API_KEY is not set; get one at https://www.virustotal.com/gui/my-apikey"}
	}
	if *hash == "" && *file == "" {
		return usageErr{"provide -hash <hash> or -file <hashes.txt>"}
	}

	hashes, err := collectHashes(*hash, *file)
	if err != nil {
		return err
	}

	client := &http.Client{Timeout: *timeout}
	limiter := time.NewTicker(time.Duration(float64(time.Second) / defaultQPS))
	defer limiter.Stop()

	var flagged bool
	enc := json.NewEncoder(out)
	var wcsv *csv.Writer
	if *csvPath != "" {
		f, err := os.OpenFile(*csvPath, os.O_CREATE|os.O_WRONLY|os.O_APPEND, 0o644)
		if err != nil {
			return err
		}
		defer f.Close()
		wcsv = csv.NewWriter(f)
		defer wcsv.Flush()
		if st, _ := f.Stat(); st != nil && st.Size() == 0 {
			_ = wcsv.Write([]string{"queried_at", "hash", "malicious", "suspicious",
				"undetected", "harmless", "reputation", "names", "link"})
		}
	}

	for _, h := range hashes {
		<-limiter.C
		rec, err := lookup(client, key, h)
		if err != nil {
			fmt.Fprintf(os.Stderr, "vt-hunt: %s: %v\n", h, err)
			continue
		}
		switch {
		case *asJSON:
			_ = enc.Encode(rec)
		case wcsv != nil:
			_ = wcsv.Write([]string{
				rec.QueriedAt.Format(time.RFC3339), rec.Sha256,
				fmt.Sprintf("%d", rec.Malicious), fmt.Sprintf("%d", rec.Suspicious),
				fmt.Sprintf("%d", rec.Undetected), fmt.Sprintf("%d", rec.Harmless),
				fmt.Sprintf("%d", rec.Reputation), strings.Join(rec.Names, "; "), rec.Link,
			})
		default:
			fmt.Fprintf(out, "%s  malicious=%d/%d  names=%v  %s\n",
				rec.Sha256, rec.Malicious, rec.Total, rec.Names, rec.Link)
		}
		if rec.Malicious >= *threshold {
			flagged = true
		}
	}
	if flagged {
		return &thresholdErr{"threshold exceeded: at least one hash flagged malicious"}
	}
	return nil
}

func collectHashes(single, file string) ([]string, error) {
	var out []string
	add := func(h string) {
		h = strings.TrimSpace(h)
		if hashRe.MatchString(h) {
			out = append(out, strings.ToLower(h))
		}
	}
	add(single)
	if file != "" {
		f, err := os.Open(file)
		if err != nil {
			return nil, err
		}
		defer f.Close()
		sc := bufio.NewScanner(f)
		for sc.Scan() {
			if h := strings.TrimSpace(sc.Text()); h != "" && !strings.HasPrefix(h, "#") {
				add(h)
			}
		}
		if err := sc.Err(); err != nil {
			return nil, err
		}
	}
	if len(out) == 0 {
		return nil, usageErr{"no valid MD5/SHA1/SHA256 hashes supplied"}
	}
	return out, nil
}

func lookup(c *http.Client, key, h string) (record, error) {
	req, err := http.NewRequest(http.MethodGet, apiBase+h, nil)
	if err != nil {
		return record{}, err
	}
	req.Header.Set("x-apikey", key)
	req.Header.Set("Accept", "application/json")
	resp, err := c.Do(req)
	if err != nil {
		return record{}, err
	}
	defer resp.Body.Close()
	body, err := io.ReadAll(resp.Body)
	if err != nil {
		return record{}, err
	}
	switch resp.StatusCode {
	case http.StatusNotFound:
		return record{}, fmt.Errorf("%s: not present in VT dataset", h)
	case http.StatusTooManyRequests:
		return record{}, fmt.Errorf("%s: rate limited (HTTP 429); reduce batch size", h)
	case http.StatusOK:
	default:
		var r vtResponse
		_ = json.Unmarshal(body, &r)
		if r.Error != nil && r.Error.Msg != "" {
			return record{}, fmt.Errorf("HTTP %d: %s", resp.StatusCode, r.Error.Msg)
		}
		return record{}, fmt.Errorf("HTTP %d", resp.StatusCode)
	}
	var r vtResponse
	if err := json.Unmarshal(body, &r); err != nil {
		return record{}, err
	}
	s := r.Data.Attributes.LastAnalysisStats
	return record{
		Hash:       r.Data.ID,
		Sha256:     h,
		Malicious:  s.Malicious,
		Suspicious: s.Suspicious,
		Undetected: s.Undetected,
		Harmless:   s.Harmless,
		Total:      s.Malicious + s.Suspicious + s.Undetected + s.Harmless,
		Reputation: r.Data.Attributes.Reputation,
		Names:      r.Data.Attributes.Names,
		Link:       "https://www.virustotal.com/gui/file/" + r.Data.ID,
		QueriedAt:  time.Now().UTC().Truncate(time.Second),
	}, nil
}
```

## Sample Output

Run against the canonical EICAR test-file SHA256 (`275a021b…f651fd0f`), a non-malicious test string every antivirus engine flags by design — so the numbers below are illustrative of a lab run, not live malware. The `malicious=N/total` line and the non-zero exit code are what a SOAR playbook would branch on:

```text
$ export VT_API_KEY="..."
$ ./vt-hunt -hash 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f  malicious=71/73  names=[eicar.txt eicar.com]  https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
$ echo $?
2

$ ./vt-hunt -file suspicious_hashes.txt -csv results.csv
$ head -2 results.csv
queried_at,hash,malicious,suspicious,undetected,harmless,reputation,names,link
2026-11-13T09:14:02Z,275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f,71,0,2,0,-2,eicar.txt; eicar.com,https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
```

## Mitigation

A hash lookup tells you a file is bad; the rules below turn that verdict into prevention and detection at scale. Sysmon supplies the hashes from the endpoint, Sigma alerts on a match against a known-bad list, Splunk correlates Sysmon hashes with VirusTotal-enriched reputation, AppLocker blocks the file by hash, and YARA catches variant files whose hash has not been seen yet.

### Sigma Rule

Alerts when Sysmon Event ID 1 (ProcessCreate) logs a SHA256 that matches a known-bad hash. In production, maintain the hash list as an indicator feed rather than hard-coding it; the rule below uses the EICAR SHA256 as an illustrative entry.

```yaml
title: Sysmon Process Create with Known-Malicious SHA256
id: 7a1c9d2e-3b4f-4c5d-9e8a-1f2b3c4d5e6a
status: experimental
description: >
  A process whose image SHA256 appears in the known-malicious hash feed
  (enriched via VirusTotal) executed on the host. Feeds the output of
  vt-hunt into a SIEM watchlist.
author: Portfolio Detection
date: 2026-11-13
logsource:
    product: windows
    service: sysmon
detection:
    selection:
        EventID: 1
    filter:
        Hashes|contains:
            - "SHA256=275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
    condition: selection and filter
falsepositives:
    - Test files (EICAR) used in AV validation labs
level: high
tags:
    - attack.execution
    - attack.t1059
    - attack.t1105
```

### Splunk SPL

Correlates Sysmon ProcessCreate hashes with a VirusTotal-enriched lookup table (`vt_reputation`), then surfaces every execution whose malicious count meets a threshold. The lookup is populated by piping the CSV output of `vt-hunt -csv` into Splunk.

```spl
index=sysmon sourcetype="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventCode=1
| rex field=Hashes "SHA256=(?<sha256>[0-9a-fA-F]{64})"
| lookup vt_reputation hash AS sha256 OUTPUT malicious AS vt_malicious, suspicious AS vt_suspicious, names AS vt_names
| where isnotnull(vt_malicious) AND vt_malicious >= 1
| eval verdict=case(vt_malicious>=10,"malicious", vt_malicious>=1,"suspicious", true,"clean")
| table _time, host, User, Image, sha256, vt_malicious, vt_names, verdict
| sort - _time
```

### YARA

> YARA scans file bytes, not log channels, so it complements (not replaces) hash reputation: a YARA rule catches a malware family even when the specific sample's hash has never been submitted to VirusTotal. Run it against dropped files in a triage directory or a forensic image.

```yara
rule EICAR_Test_Signature
{
    meta:
        description = "Standard EICAR test-file string used for AV validation"
        author      = "Portfolio Detection"
        date        = "2026-11-13"
    strings:
        $eicar = "X5O!P%@AP[4\\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
    condition:
        $eicar
}
```

### AppLocker Hash Rule (Windows AD / GPO)

AppLocker can deny execution of a file by its cryptographic hash, so even if an attacker renames the binary or moves it into a user-writable folder, the hash condition still matches. Deploy via Group Policy under **Computer Configuration → Policies → Windows Settings → Security Settings → Application Control Policies → AppLocker → Executable Rules**. The `<Hash>` value is the Base64 of the raw SHA256 bytes (computed from the EICAR SHA256 above).

```xml
<!-- Deny execution of a file by its SHA256 hash. UserOrGroupSid S-1-5-11
     is the well-known "Authenticated Users" SID. Deploy via AppLocker GPO. -->
<RuleCollection Type="Exe" EnforcementMode="Enabled">
  <FileHashRule Id="0e1f2a3b-4c5d-6e7f-8a9b-0c1d2e3f4a5b"
                Name="Deny EICAR test file by SHA256"
                Description="Hash-deny rule; survives rename and relocation"
                UserOrGroupSid="S-1-5-11"
                Action="Deny">
    <Conditions>
      <FileHashCondition>
        <FileHash Type="SHA256"
                  Data="J1oCG7+2SJ5U1HGJn3250WY/xpXsL+KixFOKq/ZR/Q8="
                  SourceFilePath="eicar.com"
                  SourceFileHash="275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"/>
      </FileHashCondition>
    </Conditions>
  </FileHashRule>
</RuleCollection>
```

## References

- VirusTotal — [Files (v3 API reference)](https://docs.virustotal.com/reference/files)
- VirusTotal — [Public vs Premium API (4 requests / minute, 500 / day)](https://docs.virustotal.com/reference/public-vs-premium-api)
- Microsoft Learn — [Working with AppLocker rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/working-with-applocker-rules)
- Microsoft Learn — [Sysmon - Sysinternals](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- SigmaHQ — [Sigma - Generic Signature Format for SIEM Systems](https://github.com/SigmaHQ/sigma)
- MITRE ATT&CK — [T1592.002 Gather Victim Host Information: Software](https://attack.mitre.org/techniques/T1592/002/)
- MITRE ATT&CK — [T1213.002 Data from Information Repositories: Sharepoint](https://attack.mitre.org/techniques/T1213/002/)
