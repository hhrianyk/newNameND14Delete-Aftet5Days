print("Clint Started")

from socket import *
import threading
client_socket = socket(AF_INET, SOCK_STREAM)
name = input("Як вас звати?")
client_socket.connect(("2.tcp.ngrok.io",12422 ))
client_socket.send(name.encode())

def send_message():
    while True:
        messege = input()
        if messege.lower()=="exit":
            client_socket.close()
        client_socket.send(messege.encode())

threading.Thread(target=send_message).start()
while True:

    try:
        message = client_socket.recv(1024).decode().strip()
        if message:
            print(message)
    except:
        break
