import subprocess

def change_mac():
    print("\n--- MAC Changer Module ---")
    interface = input("Enter interface name (e.g., eth0 or wlan0): ")
    mac = input("Enter new MAC address: ")
    
    print(f"[+] Changing MAC address for {interface} to {mac}")
    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "hw", "ether", mac])
    subprocess.call(["ifconfig", interface, "up"])
    print("[+] MAC address changed successfully!")