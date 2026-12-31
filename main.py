from ip_scanner import main as scanner
from ip_info import (
    get_device_info,
    add_monitored_ip,
    list_monitored_ips,
    delete_monitored_ip
)
from ip_monitor import monitor_ips
from report import save_report


def menu_utama():
    while True:
        print("\n================================")
        print("       SIMPLE IP MONITORING")
        print("================================")
        print("1. IP Address Scanner")
        print("2. Informasi Perangkat")
        print("3. Tambah IP Monitoring")
        print("4. Lihat Daftar IP")
        print("5. Hapus IP Monitoring")
        print("6. Monitoring dan Report")
        print("7. Keluar")
        print("================================")

        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "1":
            scanner()

        elif pilihan == "2":
            get_device_info()

        elif pilihan == "3":
            add_monitored_ip()

        elif pilihan == "4":
            list_monitored_ips()

        elif pilihan == "5":
            delete_monitored_ip()

        elif pilihan == "6":
            daftar_ip = input(
                "Masukkan IP (pisahkan dengan koma): "
            ).split(",")

            daftar_ip = [ip.strip() for ip in daftar_ip if ip.strip()]

            data = monitor_ips(
                daftar_ip,
                interval=5,
                cycles=3
            )

            format_laporan = input("Format laporan (csv/txt): ").lower()

            if format_laporan in ["csv", "txt"]:
                save_report(data, format_laporan)
            else:
                print("Format tidak valid!")

        elif pilihan == "7":
            print("Terima kasih telah menggunakan Simple IP Monitoring!")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    menu_utama()
