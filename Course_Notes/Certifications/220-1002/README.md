# CompTIA A+ 220-1002

**Notes for the CompTIA A+ 220-1002 Course.**

## Topics:

1. [Operating Systems](#Operating-Systems)

1. [Security](#Security)

1. [Software Troubleshooting](#Software-Troubleshooting)

1. [Operational Procedures](#Operational-Procedures)

<br>

## Operating Systems

### Overview

* OS features:

    1. File management
    2. App support
    3. Input/output support
    4. OS Management tools

* Microsoft Windows - large industry support; security exploitation.

* Apple macOS - compatible; fewer security concerns; costly; less industry support.

* Linux - free Unix-compatible system; many distributions; active community; limited driver support.

* OS versions are processor-specific (32-bit, 64-bit).

* Hardware drivers are specific to OS version (32-bit - x86, 64-bit - x64).

* Google Android - OS for mobile; open-source (based on Linux); uses Android apps.

* Apple iOS - based on Unix; closed-source; iOS apps.

* Chrome OS - Google's OS; centers around Chrome browser; relies on cloud.

* Vendor-specific limitations - EOL; updating; compatibility.

### Microsoft Windows

* Windows 7 editions - Starter, Home Basic, Home Premium, Ultimate, Professional, Enterprise.

* Windows 8/8.1 editions - Core, Pro, Enterprise.

* Windows 10 editions - Home, Pro, Education, Enterprise.

### Installing Operating Systems

* Boot methods - USB; CD/DVD-ROM; PXE; SSD/HDD.

* Installation types:

    1. Unattended installation
    2. In-place upgrade
    3. Clean install
    4. Image
    5. Repair installation
    6. Multiboot
    7. Recovery partition
    8. Refresh/restore

### The Windows Command Line

```shell
help <command> #gives information about command

<command> /? #alternative to help

exit #close prompt

dir #list file, directories

cd #change working directory, used with \(backslash)

shutdown /s /t nn #wait nn seconds, then shutdown

shutdown /r /t nn #shutdown and restart after nn seconds

shutdown /a #abort shutdown

sfc #System File Checker

chkdsk /f #fixes logical file system errors on disk

chkdsk /r #implies /f, locates bad sectors, recovers readable info

diskpart #manage disk config

tasklist #displays list of currently running processes

taskkill #terminate tasks by PID or image name

format #formats disk

ipconfig #IP details

ping #test reachability

tracert #trace route of packet

netstat #network stats

netstat -a #shows all active connections

nslookup #lookup info from DNS servers
```

### Windows Features

* Windows Administrative Tools:

    1. Microsoft Management Console
    2. Device Manager
    3. Local users and groups
    4. Local Security Policy
    5. Performance Monitor
    6. Services
    7. Task Scheduler
    8. Memory Diagnostics
    9. Event Viewer

* Windows Defender - firewall integrated into OS.

* System Configuration (msconfig) - manage boot processes, startup, services, etc; can be found in Task Manager.

* Task Manager - real-time system stats.

* Disk Management - manage disk operations.

* Storage Spaces - storage for data centers, cloud infra.

* System Utilities:

    1. Run line
    2. Command line
    3. Windows Registry (regedit)
    4. Services
    5. Microsoft Terminal Services Client
    6. DirectX Diagnostic Tool
    7. Disk Defragmentation

* Windows HomeGroup - share files between devices; works on single private network.

* Windows Workgroups - Logical groups of network devices.

* Windows Domain - Business network; centralized authentication.

### macOS and Linux

* macOS tools:

    1. Time Machine backups
    2. Image recovery
    3. Disk Utility
    4. Terminal
    5. Keychain
    6. iCloud

* Linux commands:

```shell
man #manual help

ls #list directory contents

cd /var/log #change current directory

grep failed auth.log #find text 'failed' in file 'auth.log'

su #or sudo, for elevated rights; super user

shutdown #system shutdown 2

sudo shutdown 2 #shuts down in 2 minutes

sudo shutdown -r 2 #shuts down and reboots in 2 minutes

sudo shutdown -c #cancel shutdown

pwd #print working directory

passwd #change user account password

mv #move a file, rename

mv first.txt second.txt #renames first.txt to second.txt

cp #copy file

rm #remove file, use -r to remove non-empty directory

mkdir #make directory

chmod #change mode of file system object

chown #change file owner and group

iwconfig #view wireless network config

ifconfig #view wired network interface

apt-get #advanced packaging tool

sudo apt-get install wireshark #install wireshark using apt-get

ps #view current processes

ps -e | more #view all processes

vi #visual mode editor

dd #convert and copy a file; backup and restore partition

sudo killall firefox #close firefox program

xkill #graphical kill

kill <pid> #kill process
```

<br>

## Security

### Logical Security

* Logical security concepts:

    1. Microsoft Active Directory - centralized management; uses Organizational Units.
    2. Mobile Device Management (MDM) - set policies on apps, data, etc.
    3. Port security
    4. Certificate-based authentication
    5. Anti-virus and anti-malware
    6. Firewalls - host-based and network-based.
    7. Directory permissions
    8. VPN concentrator - Encrypt data traversing a public network.
    9. Data Loss Prevention (DLP)
    10. Access Control Lists (ACLs)
    11. Least privilege - permissions set to bare minimum.

### Malware

* Common types of malware:

    1. Ransomware
    2. Crypto-malware
    3. Trojan horse
    4. Spyware
    5. Keyloggers
    6. Rootkits
    7. Virus
    8. Worms
    9. Botnets

* Anti-malware tools:

    1. Anti-virus and anti-malware
    2. Windows Recovery Environment
    3. End user education
    4. Firewalls
    5. Secure DNS

### Security Threats

* Social engineering principles:

    1. Authority
    2. Intimidation
    3. Social proof
    4. Scarcity
    5. Urgency
    6. Familiarity
    7. Trust

* Social engineering types:

    1. Phishing
    2. Spear phishing (whaling)
    3. Impersonation
    4. Shoulder surfing
    5. Tailgating
    6. Dumpster diving

* Denial of service - force a service to fail by overloading; using design failure or vulnerability.

* DDoS (Distributed Denial of Service) - launch army of computers to bring down a service; uses botnets.

* Mitigating DDos attacks - filter out traffic patterns; anti-DDoS systems.

* Zero-day attacks - vulnerability not detected yet.

* Man-in-the-middle attacks - using traffic redirection, ARP poisoning.

* Mitigating MITM attacks - use encrypted protocols like HTTPS, SSH.

* Brute Force attacks - keep trying the login process; slow; dictionary attacks; rainbow tables (doesn't work for salted hashes).

* Spoofing - pretend to be something you aren't; MAC spoofing, IP address spoofing.

<br>

## Software Troubleshooting

### Troubleshooting Windows

* Slow system performance - check Task Manager; Windows Update; check disk space; laptop may be using power-saving mode; anti-virus scan.

* Limited connectivity - check IP address config; reboot; ping default gateway.

* Boot errors - check boot drives; Startup Repair; modify Windows BCD.

* App crashes - check Event Log; Reliability Monitor; reinstall app.

* BSOD - reboot system; System Restore; reset hardware; hardware diagnostics.

* Black screen - start in VGA mode; run SFC (System File Checker); update drivers in Safe Mode; recover from backup.

* Slow boot - manage startup apps; Task Manager.

### Troubleshooting Solutions

* Common troubleshooting solutions:

    1. Defragmentation
    2. Reboot
    3. Kill tasks
    4. Restart services
    5. Update network settings
    6. Reload/Restore OS
    7. Update and patch
    8. Repair apps
    9. Disable startup services/apps
    10. Safe Mode

### Troubleshooting Security Issues

* Pop-ups - update browser; scan for malware.

* Browser redirection - scan for malware; anti-malware; restore backup.

* Browser security alerts - look at certificate details.

* Malware network symptoms - slow performance; OS update failures; connectivity issues.

* Malware OS symptoms - renamed system files; files removed; access denied.

* System lock up - terminate bad apps; check logs; security issues.

* Email security - spam filters; scan for malware.

### Malware Removal

* Steps to remove malware:

    1. Identify malware symptoms
    2. Quarantine infected systems
    3. Disable System Restore
    4. Update anti-virus
    5. Scan and remove
    6. Schedule scans and run updates
    7. Enable system protection
    8. Educate end user

<br>

## Operational Procedures

### Documentation

* Best practices:

    1. Network topology diagrams
    2. Knowledge base
    3. Incident response documentation
    4. Compliance
    5. Regulatory
    6. Inventory Management

### Disaster Recovery

* Disaster recovery practices:

    1. Backup strategies - image level; file level.
    2. Critical application backups
    3. Backup testing and audits
    4. Uninterruptible Power Supply (UPS)
    5. Cloud storage
    6. Account recovery options

### Privacy, Licensing and Policies

* Incident response factors:

    1. First response
    2. Documentation
    3. Chain of custody

* Licensing:

    1. Closed source (Commerical)
    2. Free and Open Source (FOSS)
    3. End User Licensing Agreement (EULA)
    4. Digital Rights Management (DRM)

