import socket

# Common services
services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS", 
    445: "SMB"
}

print("~~ Python Port Scanner ~~")


target = input("Enter the IP address: ")

print(f"scanning {target}")

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.2)

    result = s.connect_ex((target, port))

    if result == 0:
        service = services.get(port, "Unknown Service")
        print(f"Port {port} is OPEN - {service}")

    s.close()