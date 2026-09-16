import scapy.all as scapy
from scapy.layers import http

def process_packet(packet):
    if packet.haslayer(scapy.IP):
        src = packet[scapy.IP].src
        dst = packet[scapy.IP].dst
        protocol = packet[scapy.IP].proto

        print(f"[+] Packet: {src} -> {dst} | Protocol: {protocol}")

def run_sniffer():
    print("\n--- Packet Sniffer Module ---")
    interface = input("Enter interface to sniff on (e.g., wlan0 or eth0): ")
    print(f"[+] Starting packet sniffing on {interface}...")
    scapy.sniff(iface=interface, store=False, prn=process_packet)
