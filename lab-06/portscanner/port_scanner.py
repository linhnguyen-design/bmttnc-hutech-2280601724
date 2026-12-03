
import ipaddress
from scapy.all import IP, TCP, sr1

# Các cổng phổ biến dùng trong bài thực hành
COMMON_PORTS = [
    21,     # FTP
    22,     # SSH
    23,     # Telnet
    25,     # SMTP
    53,     # DNS
    80,     # HTTP
    110,    # POP3
    143,    # IMAP
    443,    # HTTPS
    3306,   # MySQL
    5432,   # PostgreSQL
    8080    # HTTP Alternative
]


def scan_port(target, port):
    # Gửi TCP SYN đến cổng cần kiểm tra
    packet = (
        IP(dst=target)
        / TCP(dport=port, flags="S")
    )

    response = sr1(
        packet,
        timeout=1,
        verbose=False
    )

    if response is None:
        return "Filtered / No response"

    if response.haslayer(TCP):
        flags = int(response[TCP].flags)

        # SYN + ACK: cổng mở
        if flags & 0x12 == 0x12:
            return "OPEN"

        # RST: cổng đóng
        if flags & 0x04:
            return "CLOSED"

    return "Unknown"


def main():
    target = input("Nhap IP can kiem tra: ").strip()

    try:
        address = ipaddress.ip_address(target)

        if not address.is_private and not address.is_loopback:
            raise ValueError(
                "Chi su dung IP private hoac localhost trong bai lab"
            )

    except ValueError as error:
        print("IP khong hop le:", error)
        return

    print(f"\nScanning target: {target}")
    print("-" * 40)

    for port in COMMON_PORTS:
        result = scan_port(target, port)

        print(f"Port {port:<6}: {result}")


if __name__ == "__main__":
    main()
