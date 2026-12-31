import socket
import ipaddress
import json
from pathlib import Path


# Lokasi penyimpanan data IP
DATA_FILE = Path(__file__).resolve().parent / "data" / "monitored_ips.json"


def get_device_info():
    """Menampilkan hostname dan IP lokal komputer."""

    hostname = socket.gethostname()

    try:
        connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        connection.connect(("8.8.8.8", 80))

        local_ip = connection.getsockname()[0]
        connection.close()

    except OSError:
        local_ip = "Tidak dapat mendeteksi IP"

    print("\n========== INFORMASI PERANGKAT ==========")
    print(f"Hostname : {hostname}")
    print(f"Local IP : {local_ip}")
    print("=========================================")


def add_monitored_ip():
    """Menambahkan IP Address ke daftar monitoring."""

    print("\n========== TAMBAH IP MONITORING ==========")

    ip_address = input("Masukkan IP Address: ").strip()

    # Memeriksa apakah format IP valid
    try:
        ipaddress.ip_address(ip_address)
    except ValueError:
        print("[ERROR] Format IP Address tidak valid!")
        return

    # Membuat folder data jika belum tersedia
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Membaca data IP yang sudah tersimpan
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r") as file:
                monitored_ips = json.load(file)

            if not isinstance(monitored_ips, list):
                print("[ERROR] Format file data tidak sesuai!")
                return

        except (json.JSONDecodeError, OSError):
            print("[ERROR] Gagal membaca data IP!")
            return
    else:
        monitored_ips = []

    # Memeriksa apakah IP sudah terdaftar
    if ip_address in monitored_ips:
        print(f"[INFO] IP {ip_address} sudah ada dalam daftar monitoring!")
        return

    # Menambahkan IP ke daftar
    monitored_ips.append(ip_address)

    # Menyimpan daftar IP ke file JSON
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(monitored_ips, file, indent=4)

        print(f"[BERHASIL] IP {ip_address} berhasil ditambahkan!")

    except OSError:
        print("[ERROR] Gagal menyimpan IP!")

def list_monitored_ips():
    """Menampilkan semua IP yang tersimpan dalam daftar monitoring."""

    print("\n========== DAFTAR IP MONITORING ==========")

    # Memeriksa apakah file data tersedia
    if not DATA_FILE.exists():
        print("[INFO] Belum ada IP yang terdaftar.")
        return

    # Membaca data IP dari file JSON
    try:
        with open(DATA_FILE, "r") as file:
            monitored_ips = json.load(file)

    except (json.JSONDecodeError, OSError):
        print("[ERROR] Gagal membaca data IP!")
        return

    # Memeriksa apakah daftar IP kosong
    if not monitored_ips:
        print("[INFO] Belum ada IP yang terdaftar.")
        return

    # Menampilkan seluruh IP
    for nomor, ip in enumerate(monitored_ips, start=1):
        print(f"{nomor}. {ip}")

    print("-----------------------------------------")
    print(f"Total IP: {len(monitored_ips)}")
    print("=========================================")

def delete_monitored_ip():
    """Menghapus IP Address dari daftar monitoring."""

    print("\n========== HAPUS IP MONITORING ==========")

    # Memeriksa apakah file data tersedia
    if not DATA_FILE.exists():
        print("[INFO] Belum ada IP yang terdaftar.")
        return

    # Membaca data IP
    try:
        with open(DATA_FILE, "r") as file:
            monitored_ips = json.load(file)

    except (json.JSONDecodeError, OSError):
        print("[ERROR] Gagal membaca data IP!")
        return

    # Memeriksa apakah daftar kosong
    if not monitored_ips:
        print("[INFO] Daftar IP masih kosong.")
        return

    # Menampilkan daftar IP
    print("\nDaftar IP Monitoring:")

    for nomor, ip in enumerate(monitored_ips, start=1):
        print(f"{nomor}. {ip}")

    # Meminta IP yang ingin dihapus
    ip_address = input("\nMasukkan IP yang ingin dihapus: ").strip()

    # Memeriksa apakah IP tersedia
    if ip_address not in monitored_ips:
        print(f"[ERROR] IP {ip_address} tidak ditemukan!")
        return

    # Menghapus IP dari daftar
    monitored_ips.remove(ip_address)

    # Menyimpan perubahan ke file JSON
    try:
        with open(DATA_FILE, "w") as file:
            json.dump(monitored_ips, file, indent=4)

        print(f"[BERHASIL] IP {ip_address} berhasil dihapus!")

    except OSError:
        print("[ERROR] Gagal menyimpan perubahan data!")

if __name__ == "__main__":
    get_device_info()
    add_monitored_ip()
    list_monitored_ips()
    delete_monitored_ip()
