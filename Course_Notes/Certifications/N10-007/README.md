# CompTIA N10-007 Network+

**Notes for the CompTIA N10-007 Network+ Course.**

## Topics:

1. [Networking Concepts](#Networking-Concepts)

1. [Infrastructure](#Infrastructure)

1. [Network Operations](#Network-Operations)

1. [Network Security](#Network-Security)

1. [Network Troubleshooting and Tools](#Network-Troubleshooting-and-Tools)

<br>

## Networking Concepts

### Ports and Protocols

* TCP and UDP protocols are encapsulated by the IP protocol.

* TCP and UDP operate at the OSI Layer 4 (transport layer).

* TCP (Transmission Control Protocol) - connection-oriented; flow control.

* UDP (User Datagram Protocol) - connectionless; no flow control.

* Non-ephemeral ports  - 0-1023; permanent.

* Ephemeral ports - 1024-65535; temporary.

* ICMP (Internet Control Message Protocol) - for administrative requests; not for data transfer.

### The OSI Model

* The OSI (Open Systems Interconnection Reference) Model is used as a reference:

    1. Layer 1 - Physical Layer (cables, fiber)
    2. Layer 2 - Data Link Layer
    3. Layer 3 - Network Layer (IP address, router, packet)
    4. Layer 4 - Transport Layer (TCP segment, UDP datagram)
    5. Layer 5 - Session Layer
    6. Layer 6 - Presentation Layer (app encryption - SSL/TLS)
    7. Layer 7 - Application Layer

### Routing and Switching

* MAC (Media Access Control) address - address of network adapter; unique; 6 bytes long.

* Half-duplex - device can't send and receive simultaneously.

* Full-duplex - data can be sent and received at the same time.

* Collision - two devices communicating simultaneously.

* CSMA/CD - Carrier Sense Multiple Access / Collision Detect; used for half-duplex Ethernet.

* CSMA/CA - Collision Avoidance; collision detection isn't possible.

* Switch - forward/drop frames; gather list of MAC addresses; maintain loop-free environment using STP (Spanning Tree Protocol).

* Switches examine incoming traffic and adds unknown MAC addresses to MAC address table.

* When in doubt, switch sends the frame to everyone.

* ARP (Address Resolution Protocol) - determine MAC address based on IP address.

* Broadcast frames - sent to all (e.g. - ARP requests); passed by switch/bridge; stops at router.

* Unicast - one station sending info to another (e.g. - web surfing, file transfers); not scalable for real-time streaming media.

* Broadcast - send info to all at once; limited scope (broadcast domain); not used in IPv6.

* Multicast - info sent to required systems (e.g. - multimedia delivery); specialized.

* PDU (Protocol Data Unit) - unit of transmission; different for different OSI layers; Ethernet - frame of data; IP - packet of data; TCP - segment; UDP - datagram.

* MTU (Maximum Transmission Unit) - max IP packet to transmit without fragmentation (as it slows the process).

* STP port states:

    1. Blocking - not forwarding to prevent loop.
    2. Listening - not forwarding and cleaning MAC table.
    3. Learning - not forwarding and adding to MAC table.
    4. Forwarding - data passes through it, operational.
    5. Disabled - admin has turned off port.

* RSTP (Rapid Spanning Tree Protocol, 802.1w) - Latest standard of STP; faster convergence; backwards-compatible.

* Basic interface config - speed and duplex; IP address management.

* Trunking - connecting switches together; connects multiple VLANs in a single link.

* DMZ (Demilitarized Zone) - additional layer of security.

* Port mirroring - examine a copy of the traffic; SPAN port.

* Routers - send IP packets across network; forwarding decisions based on destination IP address.

* Each router only knows next step; list of directions in routing table.

* Static routing - admin defines the routes; easy to configure on smaller networks; no overhead from routing protocols; secure but no automatic method to prevent routing loops or reroute in case of outage.

* Dynamic routing - routers send routes to other routers; no manual routing; scalable; router overhead required; initial config required.

* Default route - route when no route matches.

* AS (Autonomous System) - group of IP routes under common control.

* IGP (Interior Gateway Protocol) - used within single AS; e.g. - OSPFv2, RIPv2 for IPv4 dynamic routing; OSPFv3, RIPng for IPv6 dynamic routing.

* EGP (Exterior Gateway Protocol) - used to route between multiple AS; e.g. - BGP (Border Gateway Protocol).

* Dynamic routing protocols:

    1. Distance-vector routing protocol - info passed between routers containing routing tables; chooses route on the basis of number of hops; good for smaller networks; e.g. - RIPv2, EIGRP.
    2. Link-state routing protocols - info passed between routers related to current connectivity; faster connectivity has higher priority; scalable; e.g. - OSPF.
    3. Hybrid routing protocols - both routing protocols combined; e.g. - BGP.

* IP address - network ID + host ID; subnet mask determines which part is network ID and which part is host ID.

* Default gateway - router that allows you to communicate outside of the local subnet.

* IPv4 addresses are 4 bytes long (4 octets of a byte each).

* IPv6 addresses are 16 bytes long (8 hexadecimal parts of 2 bytes each).

* Dual-stack IPv4 and IPv6 to run both at same time.

* Tunneling IPv6:

    1. 6to4 addressing - requires relay routers; no support for NAT.
    2. 4in6 tunneling - tunnel IPv4 traffic on IPv6 network.
    3. Teredo/Miredo - tunnel IPv6 through NATed IPv4.

* NDP (Neighbor Discovery Protocol) - no broadcasts; uses multicast with ICMPv6; uses SLAAC, DAD; router discovery using RS (Router Solicitation) and RA (Router Advertisement); NS and NA used to find neighbors in IPv6.

* Prioritizing traffic:

    1. Packet shaping
    2. QoS (Quality of Service)
    3. Managing QoS through CoS (Class of Service) and DiffServ

* Port forwarding - access to service hosted internally; external IP/port maps to internal IP/port; also called destination or static NAT.

* ACL (Access Control Lists) - packet filtering to allow/deny traffic; can evaluate on certain criteria; used in firewall rules (top-to-bottom); implicit deny.

* Circuit switching - circuit is established between endpoints before data passes; POTS, PSTN, ISDN.

* Packet switching - data grouped into packets; shared media; SONET, ATM, DSL, cable modem.

* SDN (Software Defined Networking) - networking devices have 2 functional planes of operation (control plane, data plane); directly programmable and agile; centrally managed.

### Network Addressing

* Loopback address (127.0.0.1) - address to yourself.

* A subnet can be constructed by using the network address, the first usable host address, the network broadcast address, and the last usable host address. Examples

```markdown
Given IP address = 10.74.222.11

We know that this is a Class A address.
As this is Class A, only first octet will be network bit.

So, subnet mask = 255.0.0.0
Therefore, network address = 10.0.0.0
First host address = 10.0.0.1
Broadcast address = 10.255.255.255
Last host address = 10.255.255.254
```

```markdown
Given IP address = 172.16.88.200

As this is a Class B address, first two octets will be network bits.

Subnet mask = 255.255.0.0
Network address = 172.16.0.0
First host address = 172.16.0.1
Broadcast address = 172.16.255.255
Last host address = 172.16.255.254
```

* VLSM (Variable Length Subnet Masks) - allow network admins to define masks; class-based networks inefficient.

```markdown
Given IP address = 10.1.1.0/24
As this is class A address,
number of network bits = 8
number of subnet bits = 16
and number of host bits = 8

So, total subnets = 2^16 = 65536
Also, hosts per subnet = (2^8) - 2 = 254
```

### Network Topologies

* Network maps - high level views of network; can be physical or logical.

* Common network topologies:

    1. Star - all devices connected to central device.
    2. Ring - dual-ring; built-in fault tolerance.
    3. Mesh - multiple links to same place; redundancy; fault-tolerance; load-balancing.
    4. Bus - simple but prone to errors.

* Wireless topologies:

    1. Infrastructure - all devices communicate through access point.
    2. Ad hoc networking - devices communicate amongst themselves; no structure.
    3. Mesh - ad hoc devices form a mesh structure; self-form and self-heal.

* Common network types:

    1. LAN (Local Area Network) - High-speed connectivity; e.g. - Ethernet, 802.11 wireless.
    2. WLAN (Wireless LAN) - 802.11 tech; expand coverage with extra access points.
    3. MAN (Metropolitan Area Network) - commonly owned by government.
    4. WAN (Wide Area Network) - slower than LAN; point-to-point serial, MPL3, etc.
    5. CAN (Campus Area Network) - fiber-connected; high speed Ethernet.
    6. NAS (Network Attached Storage) - connect to shared storage device across network; file-level access.
    7. SAN (Storage Area Network) - block-level access; efficient.
    8. PAN (Personal Area Network) - private network; Bluetooth, IR, wireless headset, etc.

* IoT topologies:

    1. Z-Wave - home automation networking; wireless mesh network; 900 MHz ISM band.
    2. ANT/ANT+ - wireless sensor network protocol; 2.4 GHz ISM band; fitness devices, heart rate monitors; spectrum jamming for denial of service.
    3. Bluetooth - high speed communication over short distances (PAN); connects mobile devices.
    4. NFC (Near Field Communication) - two-way wireless; payment systems, access token.
    5. IR (Infrared) - used in gadgets and devices.
    6. RFID (Radio-frequency identification) - radar tech; bidirectional; access badges, trackers.
    7. IEEE 802.11 - wireless networking standard.

### Wireless Technologies

* 802.11 networking standards include 802.11a, 802.11b, 802.11g, 802.11n, and 802.11ac.

* Cellular network standards include GSM (uses TDMA), CDMA and 4G/LTE.

### Cloud Technologies

* Common cloud services include SaaS, IaaS, PaaS.

* Cloud deployment models can be private, public, hybrid or community.

* CASB (Cloud Access Security Broker) - integrated with cloud for security policies; visibility, compliance, threat prevention and data security.

### Network Services

* DNS (Domain Name System) - translates names into IP addresses; hierarchical; distributed database.

* RR (Resource Records) - database records of domain name services.

* DNS record types:

    1. Address records (A) (AAAA) - defines IP address of host; A records for IPv4 and AAAA for IPv6.
    2. Canonical name records (CNAME) - for aliases.
    3. Service records (SRV) - for specific services.
    4. Mail exchanger record (MX) - determines host name for mail server.
    5. Name server records (NS) - list name servers for a domain.
    6. Pointer record (PTR) - reverse of A/AAAA record.
    7. Text records (TXT) - readable text info; contains SPF protocol and DKIM.

* DHCP (Dynamic Host Configuration Protocol) - provides automatic IP configuration.

* DHCP relay used in enterprises to overcome limited communication range, redundancy and scalability issues.

* DHCP address allocation ways:

    1. Dynamic allocation
    2. Automatic allocation
    3. Static allocation
    4. Table of MAC addresses (static DHCP)

* NTP (Network Time Protocol) - for configuring synchronization of clock.

* NTP server - responds to time requests from NTP clients; doesn't modify their own time.

* NTP clients - request time updates from NTP server.

* NTP client/server - requests time updates from an NTP server; responds to time requests from other NTP clients.

<br>

## Infrastructure

### Cabling

* Cabling is foundational to network communication; twisted pair copper cabling is very common, with 2 types - UTP (Unshielded Twisted Pair) and STP.

* Common copper connectors - RJ11, RJ45, BNC, DB-9, DB-25 and F-connector.

* Fiber communication - transmission by light; no RF signal so difficult to monitor; signal slow to degrade; immune to interference.

* Multimode fiber - short-range; cheap.

* Single-mode fiber - long-range; costly.

* Common optical fiber connectors - ST, SC, LC and MT-RJ.

* Common copper termination standards are T568A and T568B.

* Straight-through cables - patch cables; common Ethernet cable; connect workstations to network devices; opposite type is cross-over cables.

* Common network termination points - 66 block, 110 block, copper patch panel and fiber distribution panel.

* Transceiver - transmitter and receiver in single component; provides a modular interface; duplex or BiDi (bidirectional) communication; e.g. - GBIC, SFP/SFP+, QSFP.

* Common Ethernet standards - 100BASE-TX, 1000BASE-T, 1000BASE-SX, 1000BASE-LX, 10GBASE-T

### Networking Devices

* Hub - multi-port repeater; half-duplex; less efficient; OSI layer 1.

* Bridge - connects physical networks to distribute traffic; similar to wireless access points; OSI layer 2.

* Switch - bridging done in hardware; OSI layer 2.

* Router - routes traffic between IP subnets; OSI layer 3.

* Firewall - filters traffic by port number; can encrypt and proxy traffic; OSI layer 4 (layer 7 for next-gen firewalls).

* Wireless access point - extends wired network onto wireless network; OSI layer 2.

* Modem - modulator/demodulator; converts analog to digital signals.

* Media converter - physical layer signal conversion; OSI layer 1.

### Advanced Networking Devices

* Multilayer switch - switch and router in same device.

* Wireless LAN controllers - centralized management of WAPs.

* Load balancer - distributes load through multiple servers; fault-tolerance; TCP and SSL offload; caching, prioritization and content-switching.

* IDS/IPS - detect and prevent intrusions; identifies on the basis of signature, anomaly, behaviour and heuristics.

* Proxy - sits between users and external network; receives user requests and sends request on their behalf; for caching, access control, URL filtering and content scanning.

* VPN concentrator - encrypted data traversing public networks; can be deployed through cryptographic hardware or software.

* AAA framework - provides authentication, authorization and accounting; RADIUS protocol used commonly.

* UTM (Unified Threat Management) - all-in-one security appliance; web security gateway.

* NGFW (Next-gen Firewalls) - OSI Layer 7; application layer gateway; stateful multilayer inspection.

* VoIP PBX (Private Branch Exchange) - VoIP with corporate phone switch.

* Content filter - control traffic based on data in content; anti-malware, anti-virus.

### Virtualization

* Hypervisor - VM Manager; requires virtualization support.

* Jumbo frames - Ethernet frames with more than 1500 bytes of overload (upto 9216 bytes); increased efficiency.

* FC (Fibre Channel) - high-speed topology; supported over both fiber and copper; servers and storage connect to FC switch.

* FC over data network - FCoE (FC over Ethernet), FCIP (FC over IP).

* iSCSI (Internet Small Computer Systems Interface) - send SCSI commands over IP network; RFC standard.

* InfiniBand - high-speed switching topology; used in research, supercomputers.

### WAN Technologies

* Common types of WAN services:

    1. ISDN (Integrated Services Digital Network) - delivered through BRI, PRI; for phone systems.
    2. T1/E1 - time-division multiplexing.
    3. T3/DS3/E3 - delivered on coax (BNC connectors).
    4. SONET (Synchronous Optical Networking) - through OC (Optical Carrier).
    5. ADSL (Asymmetric Digital Subscriber Line) - uses telephone lines; download speed faster than upload speed.
    6. Metro Ethernet
    7. Cable broadband
    8. Dialup

* Common WAN transmission mediums:

    1. Satellite networking - costly; high latency.
    2. Copper - cheaper; limited bandwidth.
    3. Fiber - high-speed; costly.
    4. Wireless - cellular; intermittent and roaming communication; limited by coverage.

* Frame relay - LAN traffic encapsulated into frame relay frames.

* ATM (Asynchronous Transfer Mode) - used for SONET; high throughput, real-time, low latency.

* MPLS (Multiprotocol Label Switching) - packets through WAN are labelled.

* PPP (Point-to-point protocol) - OSI layer 2 protocol; creates connection between 2 devices; data link functionality with authentication, compression, error detection and multilink.

* PPPoE - PPP over Ethernet; easy to implement.

* DMVPN (Dynamic Multipoint VPN) - VPN built itself; tunnels built dynamically, on-demand.

* SIP (Session Initiation Protocol) trunking - control protocol for VoIP; more efficient.

* Demarcation point - point of connection with outside world.

* CSU/DSU (Channel Service Unit/Data Service Unit) - sits between router and circuit; CSU connects to network provider and DSU to DTE (data terminal equipment).

* NIU (Network Interface Unit) - smartjack; built-in diagnostics.

<br>

## Network Operations

### Network Documentation

* Documenting network:

    1. Mapping the network - logical and physical network maps
    2. Change management
    3. Managing cables
    4. System labeling
    5. Circuit labeling
    6. Patch panel labeling
    7. Baselines - point of reference
    8. Inventory management

### Business Continuity

* Fault tolerance - maintain uptime in case of failure; adds complexity and cost.

* Single device fault tolerance - RAID, redundant power supplies and redundant NICs.

* Multiple device fault tolerance - server farms with load balancing and multiple network paths.

* Redundancy and fault tolerance - redundant hardware components, RAID, UPS, clustering and load balancing.

* High availability (HA) - includes many different components working together; higher costs.

* NIC teaming - LBFO (Load Balancing/Fail Over); multiple network adapters; port aggregation; fault tolerance.

* UPS (Uninterruptible Power Supply) - short-term backup power; can be offline, line-interactive or online.

* Generators - long-term power backup; power an entire building

* Dual-power supplies - redundant; hot-swappable.

* Recovery sites:

    1. Cold site - no hardware, data, people.
    2. Warm site - only hardware available.
    3. Hot site - exact replica; stocked with hardware, updated.

* Full backups - all selected data backup; takes a lot of time.

* Incremental backups - all files changed since last incremental backup.

* Differential backups - all files changed since the last full backup.

* Snapshots - capture current configuration and data in cloud; revert to known state or rollback to known configuration.

### Network Monitoring

* Process monitoring:

    1. Log management
    2. Data graphing
    3. Port scanning
    4. Vulnerability scanning
    5. Patch management
    6. Baseline review
    7. Protocol analyzers

* Event management:

    1. Interface monitoring
    2. SIEM (Security Information and Event Management)
    3. Syslog
    4. SNMP (Simple Network Management Protocol)

### Remote Access

* Remote access protocols:

    1. IPSec (IP Security) - security for OSI layer 3; confidentiality, integrity, standardized; AH (Authentication Header) and ESP (Encapsulation Security Payload).
    2. Site-to-Site VPNs - encrypt traffic between sites through public Internet.
    3. SSL VPN (Secure Sockets Layer VPN) - uses SSL/TLS protocol (tcp/443); authenticate users.
    4. Client-to-Site VPNs - remote access VPN.
    5. DTLS VPN (Datagram Transport Layer Security VPN) - transport using UDP instead of TCP.
    6. Remote desktop access - RDP (Microsoft Remote Desktop Protocol), VNC (Virtual Network Computing).
    7. SSH (Secure Shell) - encrypted console communication (tcp/22).
    8. File transferring - FTP (File Transfer Protocol), FTPS (FTP over SSL), SFTP (SSH FTP), TFTP (Trivial FTP).

<br>

## Network Security

### Access Control

* AAA framework - Authentication, authorization and accounting; RADIUS (Remote Authentication Dial-in User Service) protocol used commonly; TACACS/XTACACS/TACACS+ used alternatively.

* Kerberos - network authentication protocol; mutual authentication; SSO (Single Sign On).

* LDAP (Lightweight Directory Access Protocol) - for reading, writing directories over IP network; used to update X.500 directory.

* Auditing - log all access details; usage auditing, restrictions.

* NAC (Network Access Control) - port-based NAC (IEE 802.1X); makes use of EAP (Extensible Authentication Protocol) and RADIUS.

* Port security - prevent unauthorized users from connecting to a switch interface; based on MAC address; configure max source MAC addresses on an interface.

* MAC filtering - limit access through MAC address; through packet captures; security through obscurity.

* Captive portals - authentication to a network.

* ACLs (Access Control Lists) - used to allow/deny traffic; defined on ingress/egress of interface; evaluated on certain criteria.

### Wireless Network Security

* EAP (Extensible Authentication Protocol) - authentication framework; used by WPA and WPA2.

* Types of EAP:

    1. EAP-FAST - Flexible Authentication via Secure Tunneling.
    2. EAP-TLS - Transport Layer Security; strong security, wide adoption.
    3. EAP-TTLS - Tunneled TLS; support other authentication protocols in TLS tunnel.
    4. PEAP - Protected EAP; encapsulates EAP in TLS tunnel; commonly implemented as PEAPv0/EAP-MSCHAPv2.

* Wireless security modes - open system, WPA2-Personal (WPA2-PSK), and WPA2-Enterprise (WPA2-802.1X).

* Geofencing - restrict/allow features when device is in particular area.

### Network Attacks

* Denial of Service - overload a service to fail; network DoS, bandwidth DoS, DDoS (Distributed DoS) and DDoS amplification.

* Social engineering principles - authority, intimidation, consensus, scarcity, urgency, familiarity, and trust.

* Insider threats - phishing innocent employees, careless or disgruntled employees; requires defense in depth.

* Logic bomcs - malware waiting for a predefined event; time bombs, user events; tough to identify.

* Rogue access points - significant potential backdoor; easy to plug in a wireless access point; use 802.1X.

* Wardriving - WiFi monitoring combined with GPS; huge intel in short period of time.

* Phishing - social engineering combined with spoofing; spear phishing.

* Ransomware - data unavailable until ransom is provided; malware encrypts data files; crypto-malware; use offline backups, updated apps.

* DNS poisoning - modify DNS server, modify client host file, send fake response to valid DNS request.

* Spoofing - pretend to be something you are not; email address spoofing, caller ID spoofing, MITM attacks, MAC spoofing, IP spoofing.

* Wireless deauthentication - significant wireless DoS attack.

* Brute force attacks - keep trying the login process until password is cracked.

* VLAN hopping - switch spoofing and double tagging.

* MITM attacks - redirects traffic; ARP poisoning; man-in-the-browser attack, using malware.

* Vulnerability - weakness in a system; may or may not be discovered; types such as data injection, sensitive data exposure, security misconfiguration, etc.

* Exploits - take advantage of a vulnerability; multiple exploit methods.

### Device Hardening

* Methods to harden device security:

    1. Change default credentials
    2. Use strong, random passwords
    3. Upgrade firmware
    4. Patch management
    5. File hashing
    6. Disable unnecessary services
    7. Watch the network
    8. Use secure protocols
    9. Generate new keys
    10. Disable unused TCP and UDP ports, and unused interfaces

### Mitigation

* Mitigation techniques:

    1. IPS signature management
    2. Device hardening
    3. Privileged accounts
    4. FIM (File Integrity Monitoring)
    5. Access Control Lists
    6. Honeypots
    7. Pentests

* Switch Port Protection:

    1. Spanning Tree Protocol
    2. BPDU guard  - Bridge Protocol Data Unit; STP control.
    3. Root guard - spanning tree determines root bridge; root guard allows you to pick root.
    4. Flood guard - configure max MAC addresses on an interface.
    5. DHCP spoofing - IP tracking on layer 2 device; firewall for DHCP.

<br>

## Network Troubleshooting and Tools

### Network Troubleshooting

* Troubleshooting process:

    1. Identify the problem
    2. Establish a theory
    3. Test the theory
    4. Create plan of action
    5. Implement the solution
    6. Verify full system functionality
    7. Document findings

### Network Tools

* Common hardware tools include cable crimpers, cable testers, TDR/OTDR (Time Domain Reflectometer/Optical TDR), punch-down tools, light meter, tone generator, loopback plugs, multimeters, and spectrum analyzers.

* Common software tools include protocol analyzers, network/port scanners, wireless packet analyzers, and speed test sites.

* Command line tools:

```shell
ping 9.9.9.9 #test reachability

tracert 9.9.9.9 #determine route of packet, traceroute in UNIX-based systems

nslookup #lookup info from DNS servers, use dig instead

dig #domain info groper, advanced domain info

ipconfig #ifconfig for UNIX, shows interface config

iptables #stateful firewall, filter packets in kernel

netstat #network stats

tcpdump #capture packets, apply filters

pathping 9.9.9.9 #combines ping and traceroute

nmap #network mapper, port scan, OS scan, service scan

route print #view routing table

arp -a #view local ARP table
```

### Wired Network Troubleshooting

* Attenuation - signal loss; electrical signals through copper, light through fiber.

* dB loss symptoms - no connectivity, intermittent connectivity, poor performance; test distance and signal loss.

* Latency - delay between the request and response; waiting time.

* Jitter - time measured between frames; excessive jitter can cause data loss.

* Excessive jitter troubleshooting - confirm available bandwidth; check infrastructure; apply QoS.

* Crosstalk (XT) - signals on one circuit affects another circuit; leaking of circuit; XT can be measured with TDR.

* NEXT (Near End XT) - interference measured at transmitting end.

* FEXT (Far End XT) - interference measured away from transmitter.

* XT troubleshooting - wiring issues; maintain twists; use category 6A cable to increase cable diameter; test and certify installation.

* EMI (Electromagnetic Interference) can be avoided by cable handling; avoid power cords, fluorescent lights, electrical systems; test after installation.

* Short circuit - two connections are touching; wires inside connection/cable.

* Open circuit - break in connection; no communication.

* Troubleshooting opens and shorts - replace cable; use TDR.

* Incorrect cable type - excessive physical errors; check cable outer part; confirm with TDR, cable tester.

* Troubleshooting interfaces - bad cable, hardware problem; verify config, two-way traffic.

* Damaged cables - check physical layer, check TDR, replace cable.

### Wireless Network Troubleshooting

* Reflection - too much reflection can weaken signal; position antennas to avoid excessive reflection.

* Refraction - data rates are affected as signal is less directional; happens in outdoor long-distance wireless links.

* Absorption - signal passes through object and loses signal strength; changes with frequency; put antennas on ceiling, avoid going through walls.

* Latency and jitter can cause wireless interference, signal and capacity issues.

* Attenuation issues - control power output on access point; use receive antenna with higher gain; move closer to antenna.

* Incorrect antenna placements - antennas placed too close can cause interference due to overlapping channels; if placed too far, it can cause slow throughput.

* Overcapacity issues - device saturation; bandwidth saturation.

### Network Service Troubleshooting

* Troubleshooting DNS issues - check IP configuration; use nslookup or dig to test.

* Troubleshooting IP configurations - check documentation, check devices around; monitor traffic, use tracert and ping.

* Rogue DHCP server - client assigned an invalid/duplicate address; disable rogue DHCP communication; disable rouge; renew IP leases.

* Blocked TCP/UDP ports - apps not working; firewall or ACL configuraion; confirm with packet capture; run TCP/UDP based traceroute tool.
