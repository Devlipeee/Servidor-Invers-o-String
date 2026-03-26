import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def cliente_teste(id):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((HOST, PORT))

        msg = f"cliente_{id}"
        s.send(msg.encode())

        resposta = s.recv(1024).decode()
        print(f"[{id}] -> {resposta}")

        s.close()
    except Exception as e:
        print(f"Erro no cliente {id}: {e}")

threads = []

for i in range(15):  # MAIS QUE 8
    t = threading.Thread(target=cliente_teste, args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()