print("Server Start")
from socket import *
server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(("localhost", 1234))
server_socket.listen(1)
print("Сервер чекає клієнта")

conn, addr = server_socket.accept()
print("Клієнт підключився")
client_name = conn.recv(1024).decode()
print(f"Відбулось підключення, на серверр доєднався {client_name}")
conn.send("Вітаю на нашому сервері Logika".encode())
ans = conn.recv(1024).decode()
if ans == "Name":
    conn.send(f"Тебе звати {client_name}".encode())
elif ans == "EXIT":
    conn.send(f"Гарного тобі дня".encode())
else:
    conn.send(f"Невідома команда".encode())

conn.close()



