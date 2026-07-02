# КЛИЕНТ — подключается и отправляет
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Подключаемся к серверу
client.connect(('127.0.0.1', 9090))

client.send("Привет, сервер!".encode())

response = client.recv(1024)
print(f"Ответ: {response.decode()}")

client.close()