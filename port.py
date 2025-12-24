import socket
from datetime import datetime

# ===============================
# Get System IP (Safe)
# ===============================
def get_system_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))  # No data sent
        ip = s.getsockname()[0]
    except Exception:
        ip = "127.0.0.1"
    finally:
        s.close()
    return ip

# ===============================
# SAFE CONFIGURATION
# ===============================
TARGET_HOST = get_system_ip()
START_PORT = 1
END_PORT = 1024
TIMEOUT = 0.5
OUTPUT_FILE = "scan_results.txt"

# ===============================
# Scan Single Port
# ===============================
def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(TIMEOUT)
        result = sock.connect_ex((host, port))

        if result == 0:
            banner = get_service_banner(sock)
            sock.close()
            return True, banner

        sock.close()
        return False, None
    except Exception:
        return False, None

# ===============================
# Service Banner Detection
# ===============================
def get_service_banner(sock):
    try:
        sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = sock.recv(1024).decode(errors="ignore").strip()
        return banner[:100] if banner else "Unknown Service"
    except Exception:
        return "Unknown Service"

# ===============================
# Main Scanner Logic
# ===============================
def run_scanner():
    with open(OUTPUT_FILE, "a") as file:  # APPEND MODE
        header = (
            "\n" + "=" * 50 + "\n"
            "Python Network Port & Service Scanner\n"
            f"Target: {TARGET_HOST}\n"
            f"Port Range: {START_PORT}-{END_PORT}\n"
            f"Scan Start: {datetime.now()}\n"
            + "=" * 50 + "\n"
        )

        print(header)
        file.write(header)

        open_ports = 0

        for port in range(START_PORT, END_PORT + 1):
            is_open, banner = scan_port(TARGET_HOST, port)
            if is_open:
                line = f"[OPEN] Port {port} | Service: {banner}\n"
                print(line.strip())
                file.write(line)
                open_ports += 1

        footer = (
            "=" * 50 + "\n"
            f"Scan End: {datetime.now()}\n"
            f"Total Open Ports: {open_ports}\n"
        )

        print(footer)
        file.write(footer)

# ===============================
# Entry Point
# ===============================
if __name__ == "__main__":
    run_scanner()
