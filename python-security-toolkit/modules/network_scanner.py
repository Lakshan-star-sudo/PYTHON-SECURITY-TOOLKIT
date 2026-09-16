import scapy.all as scapy

def scan_network():
    print("\n--- Network Scanner Module ---")
    target_ip = input("Enter target IP range (e.g., 192.168.1.1/24): ")
    
    arp_request = scapy.ARP(pdst=target_ip)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast/arp_request
    answered = scapy.srp(arp_request_broadcast, timeout=1, verbose=False)[0]

    print("\nIP Address\t\tMAC Address")
    print("-" * 45)
    for sent, received in answered:
        print(f"{received.psrc}\t\t{received.hwsrc}")