import socket


def get_device_info():
    """Menampilkan hostname dan IP lokal komputer."""

    hostname = socket.gethostname()

    try:
        # Mendeteksi IP yang digunakan untuk koneksi keluar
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


if __name__ == "__main__":
    get_device_info()
