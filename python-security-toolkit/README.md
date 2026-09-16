# Python Security Toolkit: An Integrated Ethical Hacking Framework

## Overview
An integrated command-line cybersecurity framework built for the DevTown Python for Ethical Hacking Bootcamp. This toolkit consolidates multiple standalone security scripts into a unified, modular application featuring a common command-line menu interface.

## Features & Modules
1. **MAC Changer:** Changes the MAC address of a selected network interface in a controlled lab.
2. **Network Scanner:** Discovers active hosts and their associated MAC addresses on a local subnet using ARP requests.
3. **ARP Spoofer (MITM):** Simulates man-in-the-middle positioning and ARP-cache manipulation.
4. **Packet Sniffer:** Captures network traffic and inspects HTTP requests for security learning.
5. **Network Jammer:** Demonstrates packet interception and queue handling using Netfilter queues.
6. **DNS Spoofer:** Demonstrates DNS-response manipulation to redirect target domain resolution[cite: 1].
7. **ARP Spoof Detector:** Monitors ARP traffic to identify inconsistencies between IP addresses and observed MAC addresses[cite: 1].

## Requirements & Dependencies
* Python 3[cite: 1]
* **Scapy**[cite: 1]
* **NetfilterQueue** (Requires Linux development headers: `libnetfilter-queue-dev`)[cite: 1]
* **scapy_http**[cite: 1]

You can install all dependencies via pip:
```bash
pip install -r requirements.txt

Installation & Setup Instructions
Clone or copy this project directory to your Linux/Kali environment[cite: 1].

Install system-level dependencies for packet filtering:

Bash
sudo apt update && sudo apt install -y build-essential python3-dev libnetfilter-queue-dev
Install Python requirements:

Bash
pip install -r requirements.txt --break-system-packages
Usage Examples
Run the central menu controller with administrator/root privileges:

Bash
sudo python3 main.py
Select the tool number corresponding to the module you want to run, and provide the required parameters (such as interface name or target IP) when prompted[cite: 1].

Lab/Testing Environment
Operating System: Kali Linux (VMware virtual machine)[cite: 1]

Environment Type: Isolated virtual laboratory network with authorized test targets[cite: 1].

Known Limitations
Low-level network interception modules (such as netfilterqueue) require active Linux kernel rules (iptables) and root execution rights.

Certain active spoofing modules require a properly configured isolated test subnet to prevent network disruption.

Responsible-Use Warning
This toolkit contains capabilities that can disrupt networks, intercept traffic, and manipulate system configurations[cite: 1]. It must be used strictly for educational purposes and authorized ethical hacking testing[cite: 1]. Never target production systems, public networks, or devices without explicit permission[cite: 1].


---

<Elicitations message="What would you like to do next?">
  <Elicitation label="Final project submission check" query="Can you do a quick final check of all my project components before I upload?"/>
</Elicitations>
