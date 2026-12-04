import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345

CLIENT_IP = "127.0.0.1"
CLIENT_PORT = 5002

client.bind((CLIENT_IP, CLIENT_PORT))

def receive():
    while True:
        try:
            data, address = client.recvfrom(1024)
            print("\n" + data.decode())
        except:
            break

threading.Thread(target=receive, daemon=True).start()

print("CLIENT 2 STARTED")
print("IP:", CLIENT_IP)
print("PORT:", CLIENT_PORT)

while True:
    msg = input("Client 2: ")

    if msg.lower() == "exit":
        break

    client.sendto(msg.encode(), (SERVER_IP, SERVER_PORT))

client.close()