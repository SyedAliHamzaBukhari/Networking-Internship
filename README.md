# Networking Internship

Practical implementation of CCNA-level networking concepts: **18 tasks over 6 weeks**, built in Cisco Packet Tracer and documented with lab reports. The work runs from a first routed topology to a full enterprise network design.

**Author:** Syed Ali Hamza Bukhari

---

## Task Index

### Week 1: Network Fundamentals

| Task | Topic | Focus |
|:---:|---|---|
| [01](Week-1/Task-1) | **Lab Setup and Network Basics** | Two routers, two switches, four PCs; the path of a ping |
| [02](Week-1/Task-2) | **IPv4 Addressing and Subnetting** | Binary conversion, subnet masks, VLSM |
| [03](Week-1/Task-3) | **IOS CLI and Recovery** | Device configuration, SSH, password recovery |

### Week 2: Network Access

| Task | Topic | Focus |
|:---:|---|---|
| [04](Week-2/Task-4) | **VLANs and Access Ports** | Broadcast domains, VLAN isolation, MAC address table |
| [05](Week-2/Task-5) | **VLAN Trunking** | 802.1Q, allowed VLAN lists, native VLAN mismatch |
| [06](Week-2/Task-6) | **Spanning Tree and EtherChannel** | Rapid PVST+, root election, PortFast, BPDU Guard, LACP |

### Week 3: IP Connectivity

| Task | Topic | Focus |
|:---:|---|---|
| [07](Week-3/Task-7) | **Static and Default Routing** | Routing table, administrative distance, floating static routes |
| [08](Week-3/Task-8) | **Single-Area OSPFv2** | Adjacencies, router IDs, passive interfaces, cost |
| [09](Week-3/Task-9) | **Inter-VLAN Routing and HSRP** | Router-on-a-stick, SVIs, gateway failover |

### Week 4: IP Services, IPv6 and Access Control

| Task | Topic | Focus |
|:---:|---|---|
| [10](Week-4/Task-10) | **DHCP, DNS and NAT/PAT** | Address pools, DHCP relay, address translation |
| [11](Week-4/Task-11) | **IPv6 and Dual-Stack Routing** | Address types, EUI-64, SLAAC |
| [12](Week-4/Task-12) | **Access Control Lists** | Standard and extended ACLs, wildcard masks, placement |

### Week 5: Security, Wireless and Automation

| Task | Topic | Focus |
|:---:|---|---|
| [13](Week-5/Task-13) | **Device and Layer 2 Hardening** | SSH, port security, DHCP snooping, Dynamic ARP Inspection |
| [14](Week-5/Task-14) | **Wireless Networking** | Wireless LAN Controller, SSID-to-VLAN mapping, WPA2-PSK |
| [15](Week-5/Task-15) | **Automation and Programmability** | JSON, REST APIs, Python configuration generation, Ansible concepts |

### Week 6: Troubleshooting, Exam Readiness and Capstone

| Task | Topic | Focus |
|:---:|---|---|
| [16](Week-6/Task-16) | **Timed Troubleshooting** | Five injected faults, bottom-up OSI method |
| [17](Week-6/Task-17) | **CCNA 200-301 Preparation** | Blueprint self-assessment, mock exam, study plan |
| [18](Week-6/Task-18) | **Capstone: Enterprise Network** | Design, build and documentation of a multi-floor office network |

---

## Capstone Highlight

[**Task 18**](Week-6/Task-18) brings the earlier topics together in one network for a three-floor office with four departments, a server room and guest Wi-Fi.

- **Design:** collapsed core with two Layer 3 switches serving four access switches
- **Resilience:** Rapid PVST+, LACP EtherChannel and HSRP gateways
- **Routing and edge:** single-area OSPF, default route and NAT
- **Security and access:** VLAN segmentation, ACLs, device hardening and guest wireless

The report's test table marks which results were captured and which were not.

---

## Repository Structure

```text
Week-N/
  Task-N/
    Statement.docx        Task brief
    Task-N.pkt            Packet Tracer lab
    Report_task_N.docx    Lab report (editable)
    Report_task_N.pdf     Lab report (for reading)
```

Some tasks include extra files, such as screenshot documents, scripts, or separate baseline, faulty and fixed labs (Task 16).

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/SyedAliHamzaBukhari/Networking-Internship.git
   ```
2. Open a task folder and read `Statement.docx` for the objective.
3. Open the `.pkt` file in **Cisco Packet Tracer**.
4. Read the PDF report for the configuration, verification and analysis.

## Tools

**Cisco Packet Tracer** for the labs, **Python** for the Task 15 scripts.

> **Note:** The Task 15 script generates configuration command files, which were then pasted into the simulated switches. It does not connect to the devices itself.