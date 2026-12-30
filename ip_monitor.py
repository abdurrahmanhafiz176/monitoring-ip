import subprocess
import time
import ipaddress
from datetime import datetime

from report import save_report


def check_ip(ip):
    """Memeriksa apakah alamat IP aktif atau tidak."""

    try:
        ipaddress.ip_address(ip)

        result = subprocess.run(
            ["ping", "-c", "1", "-W", "1", ip],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        if result.returncode == 0:
            return "ONLINE"
        else:
            return "OFFLINE"

    except ValueError:
        print(f"Alamat IP tidak valid: {ip}")
        return "OFFLINE"


def monitor_ips(ip_list, interval=5, cycles=3):

    results = []

    for cycle in range(1, cycles + 1):

        print("\n================================")
        print(f"       MONITORING KE-{cycle}")
        print("================================")

        online = 0
        offline = 0

        for ip in ip_list:

            status = check_ip(ip)

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            print(f"{ip:18} : {status}")

            results.append({
                "timestamp": timestamp,
                "ip": ip,
                "status": status
            })

            if status == "ONLINE":
                online += 1
            else:
                offline += 1

        print("--------------------------------")
        print(f"Jumlah ONLINE  : {online}")
        print(f"Jumlah OFFLINE : {offline}")

        if cycle < cycles:
            print(f"\nMonitoring berikutnya dalam {interval} detik...")
            time.sleep(interval)

    return results


if __name__ == "__main__":

    daftar_ip = [
        "192.168.4.1",
        "192.168.4.151",
        "192.168.4.181"
    ]

    data = monitor_ips(
        daftar_ip,
        interval=5,
        cycles=3
    )

    save_report(data, "csv")