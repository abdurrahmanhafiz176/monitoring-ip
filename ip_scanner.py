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