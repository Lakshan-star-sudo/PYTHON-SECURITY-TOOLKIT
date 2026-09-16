import scapy.all as scapy
from utils.network_utils import get_mac

def process_sniffed_packet(packet):
    if packet.haslayer(scapy.ARP) and packet[scapy.ARP].op == 2:
        try:
            src_ip = packet[scapy.ARP].psrc
            src_mac = packet[scapy.ARP].hwsrc
            original_mac = get_mac(src_ip)

            if original_mac and original_mac != src_mac:
                print(f"[!] ALERT! ARP Spoofing Detected! IP {src_ip} has fake MAC {src_mac}")
        except IndexError:
            pass

def run_detector():
    print("\n--- ARP Spoof Detector Module ---")
    interface = input("Enter interface to monitor (e.g., eth0 or wlan0): ")
    print(f"[*] Monitoring ARP traffic on {interface}...")
    scapy.sniff(iface=interface, store=0, prn=process_sniffed_packet)