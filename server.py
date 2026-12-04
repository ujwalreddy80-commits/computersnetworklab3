import socket
from datetime import datetime

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345

server.bind((SERVER_IP, SERVER_PORT))

clients = {}

print("UDP CHAT SERVER STARTED")
print("IP:", SERVER_IP)
print("PORT:", SERVER_PORT)

while True:
    data, address = server.recvfrom(1024)

    if address not in clients:
        clients[address] = f"Client {len(clients) + 1}"
        print(clients[address], "connected:", address)

    name = clients[address]
    message = data.decode()

    time = datetime.now().strftime("%H:%M:%S")

    print(f"[{time}] {name}: {message}")

    for client_address in clients:
        if client_address != address:
            server.sendto(
                f"{name}: {message}".encode(),
                client_address
            )