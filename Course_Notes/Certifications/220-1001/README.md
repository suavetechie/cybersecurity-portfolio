# CompTIA A+ 220-1001

**Notes for the CompTIA A+ 220-1001 Course.**

## Topics:

1. [Mobile Devices](#Mobile-Devices)

1. [Networking](#Networking)

1. [Hardware](#Hardware)

1. [Virtualization and Cloud Computing](#Virtualization-and-Cloud-Computing)

1. [Hardware and Network Troubleshooting](#Hardware-and-Network-Troubleshooting)

<br>

## Mobile Devices

### Laptop Hardware

* Laptop computers tend to use solid-state drives, compared to desktop computers which prefer using hard drives. Hybrid drives are used as well.

* Similarly, memory modules in laptops are smaller - common ones are SO-DIMM (Small Outline Dual In-line Memory Module) and Micro-DIMM.

* The video cards are often built into the processor or the system board, and are non-upgradable.

* The power conversion for laptops is done on an external device that provides DC power directly into the laptop. AC adapters are used to convert AC into DC.

* The components used inside the laptop are designed for mobility and power management.

### Laptop Displays

* Laptops usually use LCD (Liquid Crystal Display). It is lightweight, cheap and requires low power. However, black levels are a challenge.

* OLED (Organic Light Emitting Diode) does not require backlight, unlike LCD. They are thinner and lighter. However they are costlier and consume more power.

* WiFi antennas are also used in laptop displays.

* Backlighting can be either LED-backlit or fluoroscent.

### Laptop Features

* Smaller keyboards and function toggles are typical laptop features.

* Docking stations allow laptops to use external keyboard and mouse, or add additional functionality in general.

### Mobile Device

* Designed for touch input, these are small-sized single-screened computers.

### Mobile Device Accessories

* Mobile device connections are supported by accessories such as Micro-USB, Mini-USB and USB-C plugs.

* Tethering is allowed by physically connecting a device to a phone to use Internet connection. WiFi hotspot does the same thing but it is wireless.

* Bluetooth is a type of PAN (Personal Area Network) and it offers high speed communication over short distances.

* Wired headsets are connected to the analog audio jack using TRRS (Tip-Ring-Ring-Sleeve) connector.

* A SD or a microSD card can be used in phones to increase the storage capacity.

### Mobile Device Connectivity

* Wireless networks used commonly on phones include cellular, WiFi and Bluetooth.

* IMEI (International Mobile Station Equipment Identity) and IMSI (International Mobile Subscriber Identity) are used to identify the device and the user, respectively.

* For older devices, retreiving mail used POP3 and IMAP, and sending mail used SMTP. For newer ones, commercial email providers are being used.

### Mobile Device Synchronization

* We can synchronize our data to the cloud, a desktop computer or to other appliances.

<br>

## Networking

### Ports & Protocols

* TCP and UDP data transported inside of IP, encapsulated by IP, is a part of the transport layer. This is also called multiplexing, as we're using multiple applications at the same time.

* TCP (Transmission Control Protocol) is connected-oriented, 'reliable' and has flow control.

* UDP (User Datagram Protocol) is connectionless, 'unreliable' and has no flow control.

* IPv4 sockets - server IP address, protocol, server application port no.; client IP address, protocol, client port no.

* Non-ephermeral ports - permanent; 0 to 1023

* Ephemeral ports - temporary; 1024 to 65535

* Common network ports include:

    1. FTP - tcp/20 (active mode data), tcp/21 (control)
    2. SSH - tcp/22
    3. Telnet - tcp/23
    4. SMTP - tcp/25
    5. DNS - udp/53
    6. HTTP - tcp/80
    7. HTTPS - tcp/443
    8. POP3 - tcp/110
    9. IMAP4 - tcp/143
    10. RDP - tcp/3389
    11. DHCP - udp/67, udp/68

### Network Devices

* NIC (Network Interface Card) - fundamental device; inside every device on the network; specific to network type.

* Repeater - receive signal, regenerate, resend.

* Hub - multi-port repeater; half-duplex.

* Bridge - connects different networks and distributes traffic based on MAC address.

* Switches - bridging done in hardware; can be managed or unmanaged.

* Routers - routes traffic between IP subnets; connects different network types.

* WAP (Wireless Access Point) - extends wired network onto wireless network.

* Firewalls - filters traffic by port number; encrypts traffic into/out of the network.

### SOHO Networks

* SOHO Router - all-in-one device; used for routing, switching local devices.

* SOHO routers have the functionality of firewalls as well.

### Wireless Networks

* Wireless standards are usually associated with 802.11 networking.

* Common frequency bands are 2.4 GHz and/or 5 GHz.

### Network Services

* Common network services include:

    1. Web server
    2. File server
    3. Print server
    4. DHCP server
    5. DNS server
    6. Mail server
    7. SIEM
    8. IDS and IPS

### Network Configurations

* IPv4 - 32-bit address; IPv6 - 128-bit address.

* Subnet mask - used by the local device to determine its subnet.

* Default gateway - the router that allows you to communicate outside the local subnet.

* SSL (Secure Sockets Layer) VPN - Uses common SSL/TLS protocol (tcp/443).

* Client-to-site VPN - remote access VPN; requires software on user device.

* LAN - group of devices in the same broadcast domain.

* NAT (Network address translation) - translates one IP address to another.

### Internet Connections

* Cable modem - broadband; transmission across multiple frequencies.

* DSL modem - ADSL; uses existing telephone lines.

* Fiber optics - high speed networking.

* Line-of-sight services - covers many homes simultaneously.

### Network Tools

* Cable crimpers - connects the modular connector to the Ethernet cable.

* Multimeters - check AC voltage, DC voltage, perform continuity tests.

* Tone generator - track wires by following the tone.

* Cable tester - continuity test; can identify missing pins or crossed wires.

* Loopback plugs - useful for testing physical ports.

* Punch-down tools - punch a wire into a wiring block.

<br>

## Hardware

### Cables and Adapters

* Twisted pair copper cabling - balanced pair operation.

* Plenum-rated cable - traditional cable jacket (PVC); not flexible.

* UTP (Unshielded Twisted Pair) - no extra shielding.

* STP (Shielded Twisted Pair) - extra shielding protects against interference.

* Coaxial cables - two or more forms share a common axis.

* Optical fiber communication - transmission by light; no RF (radio frequency) signal.

* Multimode filber - short-range communication; cheap.

* Singlemode fiber - long-range communication; costly.

* VGA (Video Graphics Array) - DB-15 connector; analog signal.

* HDMI (High-Def Multimedia Interface) - video & audio stream; digital signal.

* DVI (Digital Visual Interface) - single and dual link; both analog and digital signals.

* DVI to HDMI - DVI-D & HDMI are electrically compatible; no signal conversion required and no loss of video quality.

### Connectors

* RJ11 connector - telephone connection; 6P2C (6 position, 2 conductor).

* RJ45 connector - modular connector; 8P8C.

* RS232 - serial communication standard; used as configuration port.

* BNC - coaxial cable connector; rigid and bulky.

* F-connector - cable modem.

* USB - USB 1.1/2.0, 3.0, USB-C

### Memory

* Common memory components include RAM, DIMM, SO-DIMM, DRAM, SDRAM and DDR-SDRAM.

* Multi-channel memory - use of multiple memory modules to increase performance.

* Parity memory - adds an extra parity bit.

* ECC (Error correcting code) - detects errors and corrects code.

### Storage

* Optical formats - small bumps read with a laser beam; CD-ROM, DVD-ROM, Blu-ray disc.

* SSD - non-volatile memory; no moving parts; fast performance.

* M.2 interface - smaller storage device; faster performance; different connector types.

* HDD - non-volatile magnetic storage; moving parts.

* SSHD - hybrid drives.

* USB flash drives - EEPROM; no power required to retain data.

* RAID (Redundant Array of Independent Disks) - different RAID levels.

* RAID 0 - striping; high performance; no redundancy.

* RAID 1 - mirroring; high disk utilization; high redundancy

* RAID 5 - striping with parity; efficient; high redundancy.

* RAID 10 (1+0) - stripe of mirrors; speed of striping & redundancy of mirroring; needs at least 4 drives.

### Motherboards, CPUs, and Add-on Cards

* Motherboard form factors:

    1. Physical size
    2. Basic layout
    3. Power
    4. Airflow

* Major motherboard types - ATX, micro-ATX, ITX, mini-ITX.

* Computer bus - communication path; can be used for system expansion.

* Expansion bus - bandwidth used to measure capacity; has its own clock; PCI (parallel) and PCI Express (serial) used.

* CPU sockets - motherboards matched with CPUs due to specific requirements; usually the largest component on the board.

* ZIF sockets - used for PGA (Pin Grid Array), which will plug into ZIF.

* LGA sockets - reverse of PGA.

* Storage drive interfaces - used for SATA and PATA connectors.

* BIOS (Basic Input/Output System) - software used to start computer; initializes CPU and memory.

* UEFI (Unified Extensible Firmware Interface) - standard for BIOS; supports FAT and removable media; includes pre-boot environment.

* Case fans - cool air pulled through PC; layout of components is key.

* On-board fans - designed to cool an entire adapter card.

* Heat sink - dissipate heat through thermal conduction; the grid increases surface area.

* Passive cooling - fanless; controlled functions and low-power components.

* Liquid cooling - coolant circulated through a computer.

* Expansion cards - extend functionality of computer.

* Computer uses DC voltage; most power sources provide AC voltage.

### Print Technologies

* Laser printer - high quality; fast performance; complex.

* Color laser printers have 4 separate toner cartridges for 4 colors - cyan, yellow, magenta, black.

* Laser printer process:

    1. Processing - build entire page in memory
    2. Charging - prepare drum with a negative electrostatic charge
    3. Exposing - write image with laser
    4. Developing - add negatively charged toner to imaging drum
    5. Transferring - move toner from drum to paper
    6. Fusing - heat and pressure
    7. Cleaning - remove excess toner

* Inkjet printer (ink-dispersion) - cheap, quiet, high-resolution; expensive ink.

* Thermal printers - white paper, no ink used; silent; paper sensitive to light, heat.

* Dot-matrix printer (impact) - print-head with a small matrix of pins; good for copies; noisy, poor graphics.

<br>

## Virtualization and Cloud Computing

### Cloud Computing

* IaaS (Infrastructure as a Service) - equipment outsourced.

* SaaS (Software as a Service) - on-demand software.

* PaaS (Platform as a Service) - develop applications from platform modules.

* Cloud deployment models - private, public, hybrid and community.

* Cloud computing features - rapid elasticity, on-demand self-service, resource pooling, measured service.

* Common cloud services:

    1. Email applications
    2. Cloud file storage
    3. Virtual application streaming
    4. Application streaming
    5. Cloud-hosted virtual desktops

### Client-side Virtualization

* Hypervisor (VM Manager) - manages virtual platform and guest OS.

* Virtualization - native OS performing native OS processes

* Emulation - one device running processes designed for a completely different architecture.

<br>

## Hardware and Network Troubleshooting

### Troubleshooting

* Change control - Formal process for managing change to avoid confusion; requires plan, risk estimation, recovery plan and documentation.

* Troubleshooting process:

    1. Identify the problem
    2. Establish a theory
    3. Test the theory
    4. Create plan of action
    5. Implement the solution
    6. Verify full system functionality
    7. Document findings

### Troubleshooting Computer Hardware

* Unexpected shutdowns - heat-related issues; failing hardware.

* Lockups - check for activity; update drivers and software patches; low resources.

* Continuous reboots - bad driver or configuration; use Safe Mode; bad hardware.

* No power - check power supply; check fan power connection.

* Overheating - check cooling system.

* Loud noises - loose components; hard drive issues; fan problems.

* Intermittent device failure - bad install; bad hardware.

* Smoke and burning smell - electrical issues; disconnect power; bad components.

* Crash screens (BSOD) - document information to track problems.

### Troubleshooting Storage

* Disk failure symptoms - read/write failure; slow performance; loud clicking noise

* Troubleshooting disk failures - backup; check loose components, overheating.

* Boot failure symptoms - drive not recognised; OS not found.

* Troubleshooting boot failures - check cables; check boot sequence in BIOS.

### Troubleshooting Displays

* No video image - check connections; input selection on monitor; brightness controls; use VGA mode.

* Image quality problems - check cable pins; check native resolution; disable hardware acceleration.

* Artifacts (unusual graphics) - check adapter; turn off display.

### Troubleshooting Mobile Devices

* LCD display troubleshooting - check backlight; check with external display; connector issues.

* Input issues - sticking keys; pointer drift; update drivers.

* Power issues - replace battery; master laptop reset.

* Touchscreen non-responsive - reset mobile; remove and put back battery.

* App issues - stop app and restart; restart phone; update app.

* Short battery life - bad reception; disable unnecessary features; check battery usage; replace battery.

* Overheating - check app usage; avoid direct sunlight.

* Frozen systems - soft reset; hard reset; factory reset.

* No sound from speakers - check volume settings; re-install app.

* Swollen battery - buildup of gas; faulty battery; dispose immediately.

### Troubleshooting Printers

* Bad output - clean print-heads; check drum; low toner/ink; clean properly.

* Wrong color - replace/clean cartridge.

* Smudging issues - toner not fused properly.

* Paper jam - remove paper carefully; check tray, pickup rollers.

* Failed jobs - corrupted print jobs; check event logs.

### Troubleshooting Networks

* No network connectivity - ping loopback; ping local IP address; ping default gateway.

* Intermittent connectivity - check system tray; cable problems; bad interfaces.

* Slow transfer speeds - router issues; hardware issues with adapter; malware infection.
