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