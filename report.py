import csv
import os
from datetime import datetime


def save_report(results, format="csv"):

    os.makedirs("reports", exist_ok=True)

    filename = datetime.now().strftime(
        "monitoring_%Y%m%d_%H%M%S"
    )

    if format == "csv":

        filepath = f"reports/{filename}.csv"

        with open(filepath, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["timestamp", "ip", "status"]
            )

            writer.writeheader()
            writer.writerows(results)

    elif format == "txt":

        filepath = f"reports/{filename}.txt"

        with open(filepath, "w") as file:

            file.write("IP MONITORING REPORT\n")
            file.write("====================\n\n")

            for item in results:

                file.write(
                    f"Waktu  : {item['timestamp']}\n"
                )

                file.write(
                    f"IP     : {item['ip']}\n"
                )

                file.write(
                    f"Status : {item['status']}\n\n"
                )

    else:
        raise ValueError("Format harus csv atau txt")

    print(f"\nLaporan berhasil disimpan: {filepath}")

    return filepath