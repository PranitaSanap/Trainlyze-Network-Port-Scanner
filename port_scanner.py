import csv
import ipaddress
import socket
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def check_port(address, port, timeout):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
        connection.settimeout(timeout)
        try:
            connection.connect((address, port))
            status = "Open"
        except ConnectionRefusedError:
            status = "Closed"
        except TimeoutError:
            status = "Timed out"
        except OSError as error:
            status = f"Error: {error}"

    try:
        service = socket.getservbyport(port, "tcp")
    except OSError:
        service = "Unlisted"

    return port, status, service


def main():
    target = input("Enter local host [localhost]: ").strip() or "localhost"

    try:
        address = socket.gethostbyname(target)
        if not ipaddress.IPv4Address(address).is_loopback:
            print("For this laptop demo, enter localhost or 127.0.0.1.")
            return

        start = int(input("Start port [7998]: ").strip() or "7998")
        end = int(input("End port [8002]: ").strip() or "8002")
        timeout = float(input("Timeout in seconds [1]: ").strip() or "1")

        if not 1 <= start <= end <= 65535:
            print("Enter ports from 1 to 65535, with start no higher than end.")
            return
        if not 0 < timeout <= 10:
            print("Enter a timeout greater than 0 and up to 10 seconds.")
            return
    except (ValueError, OSError) as error:
        print(f"Could not use that input: {error}")
        return

    print(f"\nScanning {target} ({address}), TCP ports {start} to {end}")
    print(f"{'Port':<8}{'Status':<15}Usual service")

    def scan(port):
        return check_port(address, port, timeout)

    report = Path("scan_report.csv")
    with report.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Target", "IPv4", "TCP port", "Status", "Usual service"])

        with ThreadPoolExecutor(max_workers=8) as workers:
            for port, status, service in workers.map(scan, range(start, end + 1)):
                print(f"{port:<8}{status:<15}{service}")
                writer.writerow([target, address, port, status, service])

    print(f"\nReport saved to {report.resolve()}")


if __name__ == "__main__":
    main()