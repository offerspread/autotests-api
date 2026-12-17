import socket

HOST = "127.0.0.1"
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

message = "Привет, сервер!"
client.send(message.encode())

print(client.recv(1024).decode())

client.close()