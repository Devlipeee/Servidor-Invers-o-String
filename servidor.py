import socket
import threading
import time

HOST = '127.0.0.1'
PORT = 5000

limite_threads = threading.Semaphore(8)

print_lock = threading.Lock()
lock_threads = threading.Lock()

threads_ativas = 0

def inverter_string(texto):
    time.sleep(5)  
    return texto[::-1]

def atender_cliente(conexao, endereco):
    global threads_ativas

    limite_threads.acquire()

    try:
        dados = conexao.recv(1024)

        if not dados:
            return

        mensagem = dados.decode()

        with lock_threads:
            threads_ativas += 1
            atual = threads_ativas

        resposta = inverter_string(mensagem)

        conexao.send(resposta.encode())

        with print_lock:
            print("\n" + "=" * 60)
            print(f"CLIENTE: {endereco}")
            print(f"MENSAGEM RECEBIDA: {mensagem}")
            print(f"RESPOSTA ENVIADA: {resposta}")
            print(f"THREADS EM USO: {atual} / 8")
            print("=" * 60)

    except Exception as e:
        with print_lock:
            print(f"[ERRO] {endereco}: {e}")

    finally:
        conexao.close()

        with lock_threads:
            threads_ativas -= 1

        with print_lock:
            print(f"[DESCONECTADO] {endereco}")

        limite_threads.release()

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"[SERVIDOR INICIADO] {HOST}:{PORT}")

    while True:
        conexao, endereco = servidor.accept()

        thread = threading.Thread(
            target=atender_cliente,
            args=(conexao, endereco)
        )
        thread.start()

if __name__ == "__main__":
    iniciar_servidor()