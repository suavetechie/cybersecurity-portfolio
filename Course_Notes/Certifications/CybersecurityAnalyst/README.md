# IBM Cybersecurity Analyst Professional Certificate

**Notes for the IBM Cybersecurity Analyst Professional Certificate:**

## Topics:

  1. [Introduction to Cybersecurity Tools & Cyber Attacks](#Introduction-to-Cybersecurity-Tools--Cyber-Attacks)

  2. [Cybersecurity Roles, Processes & Operating System Security](#Cybersecurity-Roles-Processes--Operating-System-Security)

  3. [Cybersecurity Compliance Framework & System Administration](#Cybersecurity-Compliance-Framework--System-Administration)

  4. [Network Security & Database Vulnerabilities](#Network-Security--Database-Vulnerabilities)

  5. [Penetration Testing, Incident Response and Forensics](#Penetration-Testing-Incident-Response-and-Forensics)

  6. [Cyber Threat Intelligence](#Cyber-Threat-Intelligence)

  7. [Cybersecurity Capstone: Breach Response Case Studies](#Cybersecurity-Capstone-Breach-Response-Case-Studies)

<br>

## Introduction to Cybersecurity Tools & Cyber Attacks

1. [Introduction](#introduction)
2. [Actors and Motives](#actors-and-motives)
3. [Security Concepts](#security-concepts)
4. [Security Tools](#security-tools)

### Introduction

* Information security (CIA triad) - "The protection of information systems from unauthorized access, use, disclosure, disruption, modification, or destruction in order to provide confidentiality, integrity, and availability."

* Definitions:

  * Vulnerability - flaw, loophole or error that can be exploited.

  * Threat - event (natural or man-made) able to cause negative impact to organization.

  * Exploit - defined way to breach IT system security through a vulnerability.

  * Risk - situation involving exposure to danger.

* Considerations for a cybersecurity program:

  * Security program
  * Admin controls
  * Asset management
  * Tech controls

* Security:

  * Confidentiality
  * Authentication
  * Message integrity
  * Access and availability

### Actors and Motives

* Types of actors:

  * Hackers
  * Internal users
  * Governments
  * Hacktivists

* Motives include desire for money or a job, politicial motives or just to demonstrate capabilities.

* Types of security attacks:

  * Passive attacks - eavesdropping attacks, traffic analysis.

  * Active attacks - explicit interception and modification; types include masquerade, replay, modification, and denial of service.

* Security service - process or service provided by system for protection of a resource; security services implement security policies, implemented by security mechanisms.

* Security mechanisms - combo of hardware, software and processes that implement a specific security policy, using security services; can be specific or pervasive.

* Threats to a data communication system include destruction, corruption or modification, theft or removal or loss, disclosure and interruption of information services.

* Security architecture - Attack models:

  * Interruption
  * Interception
  * Modification
  * Fabrication
  * Diversion

* Malware - software to disrupt computer operations, gather sensitive info, gain unauthorized access or display unwanted advertising.

* Types of malware:

  * Virus
  * Worms
  * Trojans
  * Spyware
  * Adware
  * RATs
  * Rootkit

* Protection against threats:

  * Technical control - AV, IPS, IDS, UTM, updates.

  * Administrative control - policies, training, revision and tracking.

* Security threats:

  * Network mapping - scanning network and finding services; host scanners as countermeasure.

  * Packet sniffing - promiscuous NIC reads packets broadcasted.

  * IP spoofing - generate raw IP packets from application; ingress filtering can be used as countermeasure.

  * Denial of Service (DoS) - flooding malicious packets to receiver.

  * Host insertions - computer host with malicious intent is inserted in sleeper mode in network; as countermeasure, maintain accurate inventory of computer hosts.

* Phases of the Cyber Kill Chain:

  * Recon
  * Weaponization
  * Delivery
  * Exploitation
  * Installation
  * Command and Control
  * Actions on Objective

### Security Concepts

* CIA triad - Confidentiality, Integrity, Availability.

* Non-repudiation - valid proof of the identity of the data sender/receiver; implemented in digital signatures, logs.

* Access management - access criteria:

  * Groups
  * Time frame, specific dates
  * Physical location
  * Transaction type

* Authentication concepts:

  * Identity proof
  * Kerberos (Single Sign On)
  * Mutual authentication
  * SIDs (Security ID), DACL (Discretionary Access Control List)

* Incident management - monitoring and detection of security events; components include events, incidents, response team and investigation.

* Incident Response - key concepts:

  * E-discovery - data inventory; helps to understand current status

  * Automated systems - using SIEM, SOA, UBA, big data analysis, etc.

  * BCP & Disaster Recovery - business continuity plan

  * Post-incident - root-cause analysis

* Incident Response Phases - Prepare, Respond, Follow-up

* Security standards and compliance:

  * Best practices, baselines and frameworks - to improve controls, methodologies, performance.

  * Normative and compliance - enforcement for industry; common compliance policies include SOX, HIPAA, GLBA, PCI/DSS.

* IT governance components - policies, procedures, strategic and tactic plans, and other documentation.

* Audits can be internal or external.

* Pentest (ethical hacking) - method of evaluating computer & network security by simulating an attack from internal and external threats.

### Security Tools

* Firewalls - isolate organization's network from larger Internet.

* Uses of firewalls:

  * Prevent denial of service attacks
  * Prevent illegal modification/access of internal data
  * Allow only authorized access to internal network

* Types of firewalls on basis of packet-filtering:

  * Application-level - filters packets on application data as well as on IP/TCP/UDP fields.

  * Packet-filtering - routers filters packet-by-packet; decision to drop packet based on:

    * source and destination IP address
    * TCP/UDP source and destination port numbers
    * ICMP message type
    * TCP SYN and ACK bits

* Types of firewalls on basis of state:

  * Stateless firewalls:

    * no concept of 'state'
    * also known as packet filter
    * filters packets based on Layer 3,4 info (IP, port)
    * less secure

  * Stateful firewalls:

    * have state tables
    * slower but more secure
    * application firewalls can make decisions based on layer 7 info

* Proxy firewalls - act as intermediary servers; proxies terminate connections and initiate new ones.

* Limitations of firewalls and gateways:

  * IP spoofing
  * Each specialized application needs its own gateway
  * Client software must know how to contact of gateway
  * Cannot fully protect from attacks

* Antivirus/Antimalware - specialized software that detects, prevents and removes computer virus or malware; scans system and searches for matches against constantly updated malware definitions.

* Types of ciphers:

  * Stream cipher - encrypt/decrypt bit-by-bit

  * Block cipher - encrypt/decrypt in blocks

* Types of cryptography:

  * Symmetric encryption:

    * uses same key to encrypt and decrypt
    * strengths include speed and cryptographic strength per bit of key
    * key needs to be shared via a secure, out-of-band method
    * examples are DES, triple DES and AES

  * Asymmetric encryption:

    * uses two keys, public and private key
    * one key for encryption and other key for decryption
    * uses 'one-way' algorithms to generate the two keys
    * used in digital certificates and PKI (public key infrastructure)
    * slower than symmetric encryption

  * Hash functions:

    * provides encryption using algorithm, no key
    * for integrity verification
    * commonly used hash function is SHA-2

* Cryptographic attacks:

  * Brute force
  * Rainbow tables
  * Social engineering
  * Known plaintext
  * Known ciphertext

* Penetration testing - testing a computer system, network or app to find security vulnerabilities that an attacker could exploit.

* Threat actors - entities that are partially or wholly responsible for an incident that affects an organization's security.

* Pentest methodologies:

  * OSSTMM - Open Source Security Testing Methodology Manual

  * NIST (SP 800-42) - National Institute of Standards and Technology, Guideline on Network Security Training

  * FFIEC - Federal Financial Institutions Examination Council Information Technology Examination

  * ISSAF - Information Systems Security Assessment Framework

* Digital forensics - identification, recovery, investigation, validation and presentation of facts regarding digital evidence found on computers.

* Chain of custody - chronological documentation (paper trail) that records sequence of custody, control, transfer, analysis and disposition of evidence; required for evidence to be shown in court.

<br>

## Cybersecurity Roles, Processes & Operating System Security

1. [People Process & Technology](#people-process--technology)
2. [Examples & Princples of the CIA Triad](#examples--princples-of-the-cia-triad)
3. [Authentication and Access Control](#authentication-and-access-control)
4. [Windows Operating System Security Basics](#windows-operating-system-security-basics)
5. [Linux Operating System Security Basics](#linux-operating-system-security-basics)
6. [Overview of Virtualization](#overview-of-virtualization)

### People Process & Technology

* IT Security - protection of computer systems from theft/damage to hardware, software or information, as well as from disruption of services provided.

* Security standards and compliance:

  * Best practices, baselines and frameworks
  * Normative and compliance

* Roles in information security:

  * CISO (Chief Information Security Officer)
  * Information Security Architect
  * Information Security Consultant
  * Information Security Analyst
  * Information Security Auditor
  * Security Software Developer
  * Penetration Tester

* Security Operations Centers (SOC) need to have current skills, tools and processes for detecting, investigating and stopping threats.

* Process - set of defined steps that take inputs, add value, and produce outputs that satisfy a customer's requirements.

* Attributes of a process:

  * Inputs
  * Outputs
  * Scope
  * Tasks

* CPI (Continual Process Improvement) - regular review of:

  * Process metrics
  * Customer feedback
  * Maturity assessments
  * Financial performance

* ITIL (IT Infrastructure Library) - best practice framework describing how IT resources should be organized to deliver business value.

* ITIL service lifecycle phases:

  * Strategy
  * Design
  * Transition
  * Operations
  * Improvement

* Key ITIL processes:

  * Problem Management
  * Change Management
  * Incident Management
  * Event Management
  * Service Level Management
  * Information Security Management

### Examples & Princples of the CIA Triad

* Key objectives of network security:

  * Confidentiality
  * Integrity
  * Availability
  * Authenticity
  * Accountability

### Authentication and Access Control

* Identification and AAA - Authentication, Authorization, Accountability

* Control types - Administrative, Technical and Physical

* Each control type can be:

  * Corrective
  * Preventive
  * Dissuasive
  * Recovery
  * Detective
  * Compensatory

* Access control models:

  * MAC (Mandatory Access Control) - use labels to regulate access; military use.

  * DAC (Discretionary Access Control) - each object (file/folder) has an owner, who defines the privilege.

  * RBAC (Role Based Access Control) - rights configured based on user roles.

  * Centralized - SSO (Single Sign on); AAA.

  * Decentralized - independent access control methods; local power.

* Best practices for access control:

  * Least privilege
  * Separation of duties
  * Rotation of duties

* Physical access control methods:

  * Perimetral
  * Building
  * Work areas
  * Servers and networks

* Monitoring the access control process:

  * IDS
  * IPS
  * Host IDS and IPS
  * HoneyPot
  * Sniffers

### Windows Operating System Security Basics

* Windows components:

  * User Mode:

    * When an application is started in user-mode, Windows creates a process for the application.

    * Each application runs in isolation (private virtual address space and private handle table); if app crashes, it is limited to that one app.

  * Kernel Mode:

    * All code that runs in kernel-mode shares a single virtual address space.

    * If kernel-mode driver accidentally writes to the wrong virtual address, data could be compromised.

    * If kernel-mode driver crashes, entire OS crashes.

* File system - enables apps to store & retrieve files on storage devices; files are placed in a hierarchical structure.

* Types of file systems:

  * NTFS (New Technology File System) - most common file system for Windows end user systems.

  * FATxx (File Allocation Table) - numbers preceding FAT refer to number of bits used to enumerate a file system block; used for removable storage devices.

### Linux Operating System Security Basics

* Linux components:

  * Kernel:

    * Core of OS; interacts directly with hardware.

    * Manages system and user I/O.

  * Shell:

    * Used to interact with kernel.

    * User input commands through shell; kernel performs the commands

* File system:

  * /:

    * Every single file & directory starts from / (root directory).

    * Only root user has write privileges in this directory.

    * / is not same as /root, which is the home directory of root.

  * /bin:

    * Contains binary executables.

    * Common linux commands are found here.

  * /sbin:

    * Contains binary executables, more related to system maintenance.

  * /etc:

    * Contains config files required by all programs.

  * /var:

    * Contains files expected to grow/change constantly.

    * Application logs usually found in /var/log.

  * /tmp:

    * Contains temporary files; deleted when system reboots.

  * /home:

    * Home directories for all users are located here; for personal files.

  * /boot:

    * Contains boot loaded files, used at boot time.

* Run levels:

  * 0 - Halt - shuts down all services when system will not be rebooted.

  * 1 - Single User - used for system maintenance; no network capabilities.

  * 2 - Multi User - used for maintenance and system testing; no network support.

  * 3 - Multi User with Network Support - Non-graphical, text mode operations for server systems.

  * 4 - Undefined - Custom Mode, used by SysAdmin.

  * 5 - Graphical - Graphical login, with same usability of Run Level 3.

  * 6 - Reboot - shuts down all services when system is rebooted.

* In Linux, there are 3 entities that can 'own' a file - user, group, everybody.

* There are 3 types of permissions - Read(r), Write(w), Execute(x).

### Overview of Virtualization

* Virtualization allows creation of multiple simulated environments or dedicated resources from a single system.

* Hypervisor - separates physical resources from virtual environments; can sit on top of OS (end user), or be installed directly on hardware (enterprise).

* Virtual machine - single data file; do not interact with host machine directly; hypervisor relays requests from VM to hardware, if required.

* Steps for cloud deployment:

  * Consolidate, Virtualize
  * Automate, Manage
  * Integrate, Optimize

* Benefits of cloud computing:

  * Flexibility
  * Efficiency
  * Strategic value

* Cloud security considerations:

  * DR/BC Planning
  * Governance
  * Compliance
  * Availability
  * Data security
  * Identity and Access Management

<br>

## Cybersecurity Compliance Framework & System Administration

1. [Compliance Frameworks and Industry Standards](#compliance-frameworks-and-industry-standards)
2. [Client System Administration, Endpoint Protection and Patching](#client-system-administration-endpoint-protection-and-patching)
3. [Server and User Administration](#server-and-user-administration)
4. [Cryptography and Compliance Pitfalls](#cryptography-and-compliance-pitfalls)

### Compliance Frameworks and Industry Standards

* Security - designed protection from theft/damage, disruption or misdirection; physical, technical and operational controls.

* Privacy - based on how info is used/shared.

* Compliance - tests if security measures are in place; covers non-security requirements as well.

* Compliance types:

  * Foundational - general specifications; important but not legally required (e.g. - SOC, ISO).

  * Industry - specific to an industry; legal requirements (e.g. - HIPAA, PCI-DSS).

* General compliance process phases:

  * Establish scope
  * Readiness assessment
  * Gap remediation
  * Testing/Auditing
  * Management assertion & reporting
  * Re-Certify

* GDPR (General Data Protection Regulation):

  * Rights of EU Data Subjects
  * Security of Personal Data
  * Consent
  * Accountability of Compliance
  * Data Protection by Design and by Default

* ISO (International Organization for Standardization) 2700x - family of standards to help organizations keep info assets secure.

* HIPAA (Health Insurance Portability and Accountability Act) - US Federal laws and regulations that define control of most personal healthcare information (PHI) for companies responsible for managing such data.

* PCI-DSS (Payment Card Industry Data Security Standard) - applies to all entities that store, process and/or transmit cardholder data; covers technical and operational practices for system components.

* CIS (Center for Internet Security) Critical Security Controls - prioritized set of actions and best-practices that mitigate common attacks against systems & networks; includes basic, foundational and organizational control.

### Client System Administration, Endpoint Protection and Patching

* Common endpoint attacks:

  * Spear-phishing - email imitating a trusted source designed to target a specific person or department.

  * Watering hole - malware placed on a site frequently visited by employees.

  * Ad network attacks - using ad networks to place malware on machine through ad software.

  * Island hopping - supply chain infiltration.

* Endpoint protection management - policy-based approach to network security that requires endpoint devices to comply with criteria before accessing network resources.

* UEM (Unified Endpoint Management) - platform that converges client-based management with MDM (Mobile Device Management) APIs.

* EDR (Endpoint Detection and Response):

  * Automatic policy creation for endpoints
  * Zero-day OS updates
  * Continuous monitoring, patching and enforcement of security policies across endpoints

* Factors for endpoint security solution:

  * threat hunting
  * detection response
  * user education

* Patch - set of changes to a computer program, designed to update/fix/improve it; includes fixing security vulnerabilities and bugs.

* Types of Windows Patching:

  * Security updates
  * Critical updates
  * Software updates
  * Service packs

### Server and User Administration

* Windows Access Control:

  * After an user is authenticated, the OS determines if user has correct permissions to access a resource.

  * In access control model, users & groups (Security Principals) have assigned permissions.

  * Shared resources use ACLs (Access Control Lists) to assign permissions.

  * Privileged accounts such as Administrators have direct/indirect access to most assets.

* Default local user accounts:

  * Administrator
  * Guest
  * HelpAssistant
  * Default

* Default local system accounts:

  * SYSTEM
  * NETWORK SERVICE
  * LOCAL SERVICE

* Security considerations for local user accounts:

  * Restrict local accounts with admin rights
  * Enfore local account restrictions for remote access
  * Deny network logon to all local admin accounts
  * Create unique passwords for local accounts with admin rights

* AD DS (Active Directory Domain Services) - stores info about objects on network and makes this info easy for admins and users to use; objects include shared resources; security integrated in AD via authentication, access control and policy-based administration.

* AD features:

  * Schema (set of rules)
  * Global catalog
  * Query & index mechanism
  * Replication service

* Default local accounts in AD:

  * Administrator
  * Guest
  * HelpAssistant
  * KRBTGT

* Security considerations for AD accounts:

  * Manage default local accounts in AD
  * Secure and manage DC (Domain Controllers)
  * Separate admin accounts from user accounts
  * Create dedicated workstation hosts without Internet and email access
  * Restrict admin logon access to servers & workstations
  * Disable account delegation right for admin accounts

* Administrative responsibilities in AD:

  * Service administrators
  * Data administrators

* Types of groups in AD:

  * Distribution groups - to create email distribution lists.

  * Security groups - to assign permissions to shared resources.

* Group scopes in AD:

  * Universal
  * Global
  * Domain local

* Kerberos Authentication - protocol used to verify identity of user/host; Kerberos Key Distribution Center (KDC) is integrated with other Windows Server security services and uses AD DS database.

* Benefits of using Kerberos:

  * Delegated authentication
  * SSO (Single Sign On)
  * Interoperability
  * Efficient authentication
  * Mutual authentication

* Types of events that can be audited in Event Viewer:

  * Account logon events
  * Account management
  * Directory service access
  * Logon events
  * Object access
  * Policy change
  * Privilege use
  * Process tracking
  * System events

* Types of Linux commands:

  * Internal commands - built-in commands, shell-dependent; can be checked using 'type' command.

  * External commands - commands that the system offers, shell-independent; mostly found in /bin and /usr/bin.

### Cryptography and Compliance Pitfalls

* Digital signature - mathematical scheme for verifying authenticity of digital messages and documents; ensures authentication, non-repudiation and integrity.

* Common cryptography pitfalls:

  * Missing encryption of data and communications:
  
    * Encrypt all sensitive data and ensure its integrity.
    * Always assume that files containing sensitive info may be exposed and analyzed.

  * Implementing your own crypto:

    * Rely on proven cryptography.

  * Relying on algorithms being secret:

    * Reverse engineering is devoted to discovering hidden algorithms & data.
    * "Security by obscurity" is not a good defense mechanism.
    * Always assume that the algorithms will be known to adversary.

  * Using hardcoded/predictable/weak keys:

    * Rely on randomly generated keys and passwords that are stored securely.

  * Ignoring encryption export regulation rules:

    * All code that contains/calls/directs encryption functionality must be classified for export before being released.

* Encrypting data at rest - encrypt all sensitive data at rest; symmetric key encryption is recommended.

* Encrypting data in use - keep data encrypted up until it must be used; decrypt data as required, then promptly erase it in memory after use.

* Encrypting data in transit - all communications should be encrypted; TLS/SSL is a commonly used protocol.

* Use secure hash functions, such as SHA-2 and SHA-3; use salted hashes when validating passwords.

<br>

## Network Security & Database Vulnerabilities

1. [TCP/IP Framework](#tcpip-framework)
2. [Basics of IP Addressing and the OSI Model](#basics-of-ip-addressing-and-the-osi-model)
3. [Introduction to Databases](#introduction-to-databases)
4. [Deep Dive - Injection Vulnerability](#deep-dive---injection-vulnerability)

### TCP/IP Framework

* IDS (Intrusion Detection System) - network security tech built for detecting vulnerability exploits against the system; listen-only device as it monitors traffic and reports results to administrator.

* IPS (Intrusion Prevention System) - network security and threat prevention tech that examines network traffic flows to detect & prevent vulnerability exploits; it is placed inline (unlike IDS), behind firewall, and in direct communication path for active prevention.

* Threat detection types:

  * Signature-based
  * Anomaly-based
  * Host-based
  * Network-based

* NAT (Network Address Translation) - remapping one IP address space into another for security.

* Types of NAT:

  * Static - one-to-one mapping between local & global addresses.

  * Dynamic - maps unregistered IP addresses to registered IP addresses from a pool.

  * Overloading - maps multiple unregistered IP addresses to a single registered IP address, many-to-one, using different ports; also known as Port Address Translation.

* ARP (Address Resolution Protocol) - process of using layer 3 addresses (IP address) to determine layer 2 addresses (MAC address).

### Basics of IP Addressing and the OSI Model

* IPv4 - 32 bits address, divided in 4 octets.

* Classful addressing:

  * Class A - 0.0.0.0 - 127.255.255.255 - unicast/special

  * Class B - 128.0.0.0 - 191.255.255.255 - unicast/special

  * Class C - 192.0.0.0 - 223.0.0.0 - unicast/special

  * Class D - 224.0.0.0 - 239.255.255.255 - multicast

  * Class E - 240.0.0.0 - 255.255.255.255 - reserved

* IPv6 - 128 bits address, divided in 8 hexadecimal values (16 bits each).

* TCP (Transmission Control Protocol) - connection-oriented, reliable; ordered, segmented data with flow control.

* UDP (User Datagram Protocol) - connectionless, unreliable; unordered, datagram data without flow control.

* NGFW (next-generation firewall) - combines traditional firewall with other network device filtering functionality, such as IPS and website filtering; able to monitor the traffic from layer 2 to layer 7.

### Introduction to Databases

* Data source types:

  * Distributed databases (Structured)
  * Data warehouses (Structured)
  * Big data (Semi-structured)
  * File shares (Unstructured)

* Types of structured data:

  * Flat file databases - all info is stored in one table

  * Relational databases - data in multiple tables, linked to each other using keys

### Deep Dive - Injection Vulnerability

* Injection flaws allow attackers to relay malicious code through vulnerable app to another system; may allow full takeover of system.

* OS command injection - abuse of vulnerable app functionality that causes execution of specified OS commands; due to lack of input sanitization, and unsafe execution of OS commands.

* Prevention of OS command injection:

  * Do not execute OS commands, use built-in commands or 3rd party libraries
  * Run at least possible privilege level
  * Do not run commands through shell interpreters
  * Use explicit paths when running executables
  * Use safer functions when running system commands
  * Do not let user input reach command execution unchanged
  * Sanitize user input with strict whitelists, not blacklists

* SQL injection - abuse of vulnerable app functionality that causes execution of specified SQL queries.

* Types of SQL injection:

  * Error-based
  * UNION-based
  * Blind injection
  * Out of Band

* Prevention of SQL injection:

  * Use prepared statements
  * Sanitize user input
  * Do not expose native database errors to the user
  * Limit database user permissions
  * Use stored procedures
  * Use ORM (Object-relational mapping) libraries

<br>

## Penetration Testing, Incident Response and Forensics

1. [Penetration Testing](#penetration-testing)
2. [Incident Response](#incident-response)
3. [Digital Forensics](#digital-forensics)
4. [Introduction to Scripting](#introduction-to-scripting)

### Penetration Testing

* Approaches to pentesting:

  * Internal, external
  * Web, mobile app assessments
  * Social engineering
  * Wireless networks, embedded devices, IoT
  * ICS (Industry Control Systems) pentesting

* Phases:

  * Planning
  * Discovery
  * Attack
  * Report

### Incident Response

* Incident response - detection of incidents to minimize loss, mitigate exploits and restore services.

* IR team models:

  * Central
  * Distributed
  * Coordinating

* IR phases:

  * Preparation
  * Detection & Analysis
  * Containment, Eradication & Recovery
  * Post-incident activity

### Digital Forensics

* Digital forensics - identification, collection, examination & analysis of data while preserving its integrity and maintaining a chain of custody.

* Forensic process

  * Collection
  * Examination
  * Analysis
  * Reporting

### Introduction to Scripting

* Scripts - small interpreted programs for purposes such as automation, testing, etc.

* Common scripting languages include Javascript, Bash, Perl, PowerShell, Binary and Hex.

<br>

## Cyber Threat Intelligence

1. [Threat Intelligence](#threat-intelligence)
2. [Data Loss Prevention and Mobile Endpoint Protection](#data-loss-prevention-and-mobile-endpoint-protection)
3. [Scanning](#scanning)
4. [Application Security and Testing](#application-security-and-testing)
5. [SIEM Platforms](#siem-platforms)
6. [Threat Hunting](#threat-hunting)

### Threat Intelligence

* Threat intelligence - info about threats & threat actors that helps mitigate incidents.

* Threat intelligence strategy:

  * Collect - integrate data
  
  * Process - put data in context

  * Analyze - find insight & actions

  * Share - inform decisions

* Intelligence areas - Tactical, Operational, Strategic

* Threat intelligence platform capabilities:

  * Collect
  * Correlate
  * Enrichment & Contextualization
  * Analyze
  * Integrate
  * Act

* Best practices - Intelligence detection:

  * Predict & prioritize security weaknesses
  * Detect deviations to identify malicious activity
  * React in real time to exploits

* Security intelligence - real-time collection, normalization & analytics of data generated by users, apps & infra that impacts IT security & risk posture of an organization.

### Data Loss Prevention and Mobile Endpoint Protection

* Top challenges for data security:

  * Explosive data growth
  * New privacy regulations
  * Operational complexity
  * Cybersecurity skills shortage

* Common pitfalls in data security:

  * Failure to move beyond compliance
  * Failure to recognize need for centralized data security
  * Failure to define who owns responsibility for data
  * Failure to adddress known vulnerabilities
  * Failure to prioritize & leverage data activity monitoring

* Data protection capabilities:

  * Data discovery
  * Data classification
  * Vulnerability assessment
  * Data risk analysis
  * Data & file activity monitoring
  * Real-time alerting
  * Blocking, masking & quarantining
  * Active analytics
  * Encryption
  * Tokenization
  * Key management
  * Automated compliance report

* Mobile endpoints differ from traditional endpoints in the following manner:

  * Users don't interact directly with OS
  * Apps act as broker between user and OS
  * OS stability can be easily monitored
  * AV software can check apps and read certain signatures, but cannot peek inside the app contents

* Daily operations in mobile endpoint protection:

  * Monitor device OS versions
  * Monitor app installs and versions
  * Monitor & enforce encryption
  * Distribute secure payloads
  * Automate compliance actions
  * Ensure proper NAC policies are enforced
  * Educate users regularly
  * Update contingency plans

### Scanning

* Vulnerability scanner capabilities:

  * Keeping updated database of vulnerabilities
  * Detection of genuine vulnerabilities without a lot of false positives
  * Performing trend analysis and generating reports
  * Provide recommendations for countermeasures

* Vulnerability scanner components:

  * Engine scanner
  * Database
  * Report module
  * UI

* CVSS (Common Vulnerability Scoring System) - system of assigning severity rankings to vulnerabilities; provides a standardized score across the industry.

* Values of CVSS - base score (exploitability & impact subscore), temporal score and environmental score.

* Types of port scans:

  * Ping
  * TCP Connect
  * Stealth
  * TCP (half open)
  * UDP

### Application Security and Testing

* In architecture, Enterprise and Solution (more detailed) architecture break down the problem, providing different levels of abstraction.

* High-level architectures are described through Architectural Building Blocks (ABBs) and Solution Building Blocks (SBBs).

* The use of security architecture patterns accelerate the creation of a solution architecture.

* Application security threats:

  * Input validation - buffer overflow, XSS, SQLi.

  * Authentication - network eavesdropping, bruteforce attack, dictionary attack.

  * Authorization - privesc, data tampering, luring attacks.

  * Configuration management - unauthorized access, retrieval of cleartext config data.

  * Exception management - info disclosure, denial of service.

  * Auditing & logging - exploitation without trace, denying an operation.

### SIEM Platforms

* SIEM (System Information Event Management) - data aggregator, search & reporting system; collects logs for analysis.

* SIEM system can be rule-based or employ a statistical correlation engine to establish relationships between event log entries.

* Normalization - parsing raw event data and preparing it for readability; allows for consistent storage and indexing (for fast searching & sorting).

### Threat Hunting

* Cyber threat hunting - proactively identifying, intercepting, tracking, investigating & eliminating cyber adversaries as early as possible in the Cyber Kill Chain.

<br>

## Cybersecurity Capstone: Breach Response Case Studies

1. [Incident Management Response and Cyberattack Frameworks](#incident-management-response-and-cyberattack-frameworks)
2. [Phishing Scams](#phishing-scams)
3. [Point of Sale Breach](#point-of-sale-breach)
4. [3rd Party Breach](#3rd-party-breach)
5. [Ransomware](#ransomware)

### Incident Management Response and Cyberattack Frameworks

* NIST recommendations for IR (Incident Response):

  * Establish formal IR capability
  * Create IR policy
  * Develop IR plan based on IR policy
  * Develop IR procedures
  * Establish policies & procedures regarding IR information
  * Consider relevant factors when selecting IR team model

* NIST IR lifecycle:

  * Preparation
  * Detection & Analysis
  * Containment, Eradication & Recovery
  * Post-incident activity

### Phishing Scams

* Types of phishing scams:

  * Phishing
  * Spear phishing
  * Whaling

### Point of Sale Breach

* For PoS (Point of Sale) Security, the PCI DSS (Payment Card Industry Data Security Standard) is the main payment card industry info security standard; with the goal to protect cardholder data & sensitive authentication data.

* Security controls & processes for PCI DSS requirements:

  * Build & maintain secure network & systems
  * Protect cardholder data
  * Maintain vulnerability management program
  * Implement strong access control measures
  * Regularly monitor and test networks
  * Maintain Information Security policy

* PoS malware examples:

  * Alina
  * vSkimmer
  * Dexter
  * FYSNA
  * Decebel
  * BlackPOS

### 3rd Party Breach

* Types of 3rd party breaches

  * Cloud-based
  * Payment
  * JavaScript library

### Ransomware

* Ransomware - malware that infects computer systems, restricting user access; users are told that unless a ransom is paid, access will not be restored.

* Types of ransomware:

  * Crypto
  * Locker
  * Leakware/Doxware

* Ransomware attack vectors:

  * Phishing
  * RDP (Remote Desktop Protocol)
  * Software vulnerabilities
  * Malicious links

* Prevention:

  * Backup
  * Update software & passwords
  * Antivirus
  * Beware of links

* Ransomware examples:

  * Locky
  * WannaCry
  * Bad Rabbit
  * Ryuk
  * Troldesh
  * Jigsaw
  * CryptoLocker
  * Petya
  * GoldenEye
  * GandCrab
