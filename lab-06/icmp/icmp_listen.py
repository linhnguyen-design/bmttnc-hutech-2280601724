from scapy.all import sniff, IP, ICMP

def process_icmp(packet):
    if IP in packet and ICMP in packet:
        print("\nICMP Packet Captured")
        print("-" * 40)

        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("ICMP Type:", packet[ICMP].type)
        print("ICMP Code:", packet[ICMP].code)

        print("Packet Summary:", packet.summary())


def main():
    print("Listening for ICMP packets...")
    print("Press Ctrl + C to stop.")

    try:
        sniff(
            filter="icmp",
            prn=process_icmp,
            store=False
        )

    except KeyboardInterrupt:
        print("\nStopped ICMP listener.")


if __name__ == "__main__":
    main()
