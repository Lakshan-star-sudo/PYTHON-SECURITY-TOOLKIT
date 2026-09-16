import netfilterqueue

def fn(packet):
    print(f"[+] Intercepted packet: {packet}")
    # Use packet.drop() to block traffic, or packet.accept() to let it pass
    packet.accept() 

def run_jammer():
    print("\n--- Network Jammer Module ---")
    queue = netfilterqueue.NetfilterQueue()
    try:
        queue.bind(0, fn)
        print("[+] Netfilter queue bound to queue 0. Listening for traffic...")
        queue.run()
    except KeyboardInterrupt:
        print("\n[+] Exiting Jammer module.")
