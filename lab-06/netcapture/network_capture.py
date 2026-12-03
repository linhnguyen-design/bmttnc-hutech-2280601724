from scapy.all import sniff, IP, TCP, UDP, ICMP

def process_packet(packet):
    print("\n" + "=" * 60)
    print("PACKET CAPTURED")
    print("=" * 60)

    if IP in packet:
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("Protocol:", packet[IP].proto)

    if TCP in packet:
        print("Protocol: TCP")
        print("Source Port:", packet[TCP].sport)
        print("Destination Port:", packet[TCP].dport)

    elif UDP in packet:
        print("Protocol: UDP")
        print("Source Port:", packet[UDP].sport)
        print("Destination Port:", packet[UDP].dport)

    elif ICMP in packet:
        print("Protocol: ICMP")
        print("ICMP Type:", packet[ICMP].type)
        print("ICMP Code:", packet[ICMP].code)

    print("Packet Summary:", packet.summary())


def main():
    print("Network Capture is running...")
    print("Press Ctrl + C to stop.")

    try:
        sniff(
            filter="ip",
            prn=process_packet,
            store=False
        )

    except KeyboardInterrupt:
        print("\nStopped Network Capture.")


if __name__ == "__main__":
    main()
