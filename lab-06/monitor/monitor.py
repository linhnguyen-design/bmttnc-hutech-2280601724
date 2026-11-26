import logging
import time
from datetime import datetime

import psutil

logging.basicConfig(
    filename="monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def get_system_info():
    cpu_percent = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()

    disk = psutil.disk_usage("/")

    network = psutil.net_io_counters()

    information = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": cpu_percent,
        "memory": memory.percent,
        "memory_used": memory.used / (1024 ** 3),
        "memory_total": memory.total / (1024 ** 3),
        "disk": disk.percent,
        "disk_used": disk.used / (1024 ** 3),
        "disk_total": disk.total / (1024 ** 3),
        "bytes_sent": network.bytes_sent,
        "bytes_received": network.bytes_recv
    }

    return information


def display_system_info(info):
    message = (
        f"\nSYSTEM MONITOR\n"
        f"Time: {info['time']}\n"
        f"CPU: {info['cpu']}%\n"
        f"RAM: {info['memory']}% "
        f"({info['memory_used']:.2f}/"
        f"{info['memory_total']:.2f} GB)\n"
        f"Disk: {info['disk']}% "
        f"({info['disk_used']:.2f}/"
        f"{info['disk_total']:.2f} GB)\n"
        f"Network sent: {info['bytes_sent']} bytes\n"
        f"Network received: {info['bytes_received']} bytes"
    )

    print(message)

    logging.info(message)


def main():
    print("System Monitor is running...")
    print("Press Ctrl + C to stop.")

    try:
        while True:
            info = get_system_info()
            display_system_info(info)

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nSystem Monitor stopped.")


if __name__ == "__main__":
    main()
