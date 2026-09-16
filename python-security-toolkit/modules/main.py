from modules.mac_changer import change_mac
from modules.network_scanner import scan_network
from modules.arp_spoofer import run_arp_spoofer
from modules.packet_sniffer import run_sniffer
from modules.network_jammer import run_jammer
from modules.dns_spoofer import run_dns_spoofer
from modules.arp_spoof_detector import run_detector

def main_menu():
    while True:
        print("\n==============================================")
        print("   PYTHON SECURITY TOOLKIT (Ethical Framework)")
        print("==============================================")
        print("1. MAC Changer")
        print("2. Network Scanner")
        print("3. ARP Spoofer (MITM)")
        print("4. Packet Sniffer")
        print("5. Network Jammer")
        print("6. DNS Spoofer")
        print("7. ARP Spoof Detector")
        print("8. Exit")
        
        choice = input("\nSelect an option (1-8): ")
        
        if choice == '1':
            change_mac()
        elif choice == '2':
            scan_network()
        elif choice == '3':
            run_arp_spoofer()
        elif choice == '4':
            run_sniffer()
        elif choice == '5':
            run_jammer()
        elif choice == '6':
            run_dns_spoofer()
        elif choice == '7':
            run_detector()
        elif choice == '8':
            print("[+] Exiting toolkit. Stay safe and ethical!")
            break
        else:
            print("[-] Invalid choice. Please pick between 1 and 8.")

if __name__ == "__main__":
    main_menu()