import scapy.all as scapy

def get_mac(ip):
    """Reusable function to get the MAC address of any given IP."""
    request = scapy.ARP(pdst=ip)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast/request
    answered = scapy.srp(arp_request_broadcast, timeout=1, verbose=False)[0]
    
    if answered:
        return answered[0][1].hwsrc
    else:
        return None