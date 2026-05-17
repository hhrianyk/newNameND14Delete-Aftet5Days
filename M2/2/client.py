print("Clint Started")

from socket import *
client_socket = socket(AF_INET, SOCK_STREAM)
name = input("Як вас звати?")
client_socket.connect(("localhost",1234))
client_socket.send(name.encode())
print(client_socket.recv(1024).decode())

print("Що ти хочеш зоб сервер зробив?")
print("Name - як тебе звати на сервері")
print("Exit - вихід")
ans = input()
client_socket.send(ans.encode())
print(client_socket.recv(1024).decode())