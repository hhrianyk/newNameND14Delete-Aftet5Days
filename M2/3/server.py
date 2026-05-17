print("Server Start")
from socket import *
server_socket = socket(AF_INET, SOCK_STREAM)
server_socket.bind(("localhost", 1234))
server_socket.listen(20)
server_socket.setblocking(False)
clients = []
print("Сервер чекає клієнта")

while True:
    try:
        conn, addr = server_socket.accept()
        print("Клієнт підключився")
        client_name = conn.recv(1024).decode()
        print(f"Відбулось підключення, на сервер доєднався {client_name}")
        clients.append([conn, client_name])
        conn.setblocking(False)
    except:
        pass


    for client in clients:
        try:
            messege = client[0].recv(1024).decode().strip()
            print(f"{client[1]}: {messege}")

            for c in clients:
                if client == c:
                    c[0].send(f"{client[1]}: {messege}".encode())

        except BlockingIOError:
            pass
        except:
            print(f'Клієнт {client[1]} відключився.')
            client[0].close()
            clients.remove(client)
