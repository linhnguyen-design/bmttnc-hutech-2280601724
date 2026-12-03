import ipaddress
import requests

from scapy.all import ARP, Ether, srp

def get_mac_vendor(mac_address):
    """Tra cứu nhà sản xuất theo địa chỉ MAC."""
    url = f"https://api.macvendors.com/{mac_address}"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            return response.text.strip()

        return "Unknown"

    except requests.RequestException:
        return "Cannot connect to MAC Vendors API"


def scan_network(network):
    # Kiểm tra subnet đầu vào
    subnet = ipaddress.ip_network(network, strict=False)

    if not subnet.is_private:
        raise ValueError("Chi quet mang private duoc phep")

    print(f"Scanning network: {subnet}")

    # Tạo gói ARP request
    arp_request = ARP(pdst=str(subnet))
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = broadcast / arp_request

    # Gửi ARP request và nhận phản hồi
    answered, unanswered = srp(
        packet,
        timeout=3,
        verbose=False
    )

    print("\nDanh sach thiet bi tim thay:")
    print("-" * 75)

    print(
        f"{'IP Address':<18}"
        f"{'MAC Address':<22}"
        f"{'Vendor'}"
    )

    print("-" * 75)

    for sent, received in answered:
        ip_address = received.psrc
        mac_address = received.hwsrc

        vendor = get_mac_vendor(mac_address)

        print(
            f"{ip_address:<18}"
            f"{mac_address:<22}"
            f"{vendor}"
        )


if __name__ == "__main__":
    # Thay subnet bằng mạng riêng của bạn
    network = input(
        "Nhap subnet mang cua ban (VD: 192.168.1.0/24): "
    )

    try:
        scan_network(network)

    except (ValueError, PermissionError, OSError) as error:
        print("Loi:", error)
