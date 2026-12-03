from scapy.all import sniff, IP, ICMP

def change_icmp_packet(packet):
    if IP not in packet or ICMP not in packet:
        return

    # Sao chép gói tin để không sửa gói gốc
    modified_packet = packet.copy()

    print("\nOriginal ICMP Packet")
    print("-" * 40)
    print("Source IP:", packet[IP].src)
    print("Destination IP:", packet[IP].dst)
    print("Original TTL:", packet[IP].ttl)
    print("ICMP Type:", packet[ICMP].type)

    # Thay đổi TTL trong bản sao
    modified_packet[IP].ttl = 64

    # Xóa checksum để Scapy tính lại khi serialize
    del modified_packet[IP].chksum

    print("\nModified ICMP Packet")
    print("-" * 40)
    print("Source IP:", modified_packet[IP].src)
    print("Destination IP:", modified_packet[IP].dst)
    print("Modified TTL:", modified_packet[IP].ttl)
    print("ICMP Type:", modified_packet[ICMP].type)

    print("\nPacket modification completed.")


def main():
    print("Listening and modifying ICMP packet copy...")
    print("Press Ctrl + C to stop.")

    try:
        sniff(
            filter="icmp",
            prn=change_icmp_packet,
            store=False
        )

    except KeyboardInterrupt:
        print("\nStopped ICMP listener.")


if __name__ == "__main__":
    main()
