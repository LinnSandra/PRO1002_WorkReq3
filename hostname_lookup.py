import socket

hostname = input("Enter a hostname: ")

try:
    ip_address = socket.gethostbyname(hostname)
    print(f"Hello! The IP address of {hostname} is {ip_address}")
except socket.gaierror:
    print("Could not resolve hostname. Please try again.")
