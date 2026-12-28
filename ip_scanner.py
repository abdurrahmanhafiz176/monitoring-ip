"""Fitur 1 - IP Address Scanner."""
import ipaddress
import platform
import subprocess


def validasi_ip(teks):
    """Mengembalikan True jika teks adalah alamat IPv4 yang valid."""
    try:
        ipaddress.IPv4Address(teks)
        return True
    except ValueError:
        return False


def input_ip():
    """Meminta IP sampai valid. Enter kosong berarti keluar."""
    while True:
        teks = input("Masukkan alamat IP (Enter untuk keluar): ").strip()
        if not teks or validasi_ip(teks):
            return teks
        print("Alamat IP tidak valid. Contoh yang benar: 192.168.1.1")


def ping_ip(ip):
    """Mengirim satu ping. True jika ada balasan."""
    windows = platform.system() == "Windows"
    opsi_jumlah = "-n" if windows else "-c"
    try:
        hasil = subprocess.run(
            ["ping", opsi_jumlah, "1", ip],
            capture_output=True,
            text=True,
            errors="ignore",
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        return False

    # Di Windows, "Destination host unreachable" bisa tetap dianggap sukses,
    # jadi balasan asli dipastikan lewat adanya "TTL=".
    if windows:
        return hasil.returncode == 0 and "TTL=" in hasil.stdout.upper()
    return hasil.returncode == 0


def cek_status(ip):
    """Mengembalikan status ONLINE atau OFFLINE."""
    return "ONLINE" if ping_ip(ip) else "OFFLINE"


def main():
    print("=== IP Address Scanner ===")
    while True:
        ip = input_ip()
        if not ip:
            break
        try:
            print(f"{ip} : {cek_status(ip)}")
        except FileNotFoundError:
            print("Perintah 'ping' tidak ditemukan di komputer ini.")
            break


if __name__ == "__main__":
    main()       