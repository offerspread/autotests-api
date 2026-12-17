import socket

HOST = "127.0.0.1"
PORT = 12345

history = []

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(10)
print(f"TCP-сервер запущен на {HOST}:{PORT}")

while True:
    client_socket, address = server.accept()
    print(f"Пользователь с адресом: {address} подключился к серверу")

    data = client_socket.recv(1024).decode()
    print(f"Пользователь с адресом: {address} отправил сообщение: {data}")

    history.append(data)

    response = "\n".join(history)
    client_socket.send((response + "\n").encode())

    client_socket.close()