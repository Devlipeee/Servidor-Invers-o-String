import socket

HOST = '127.0.0.1'
PORT = 5000

print("=== CLIENTE DE TESTE ===")

while True:
    mensagem = input("\nDigite uma string (ou 'sair'): ")

    if mensagem.lower() == 'sair':
        print("Encerrando cliente...")
        break

    try:
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORT))

        cliente.send(mensagem.encode())

        resposta = cliente.recv(1024).decode()

        print(f"Resposta do servidor: {resposta}")

    except Exception as e:
        print("Erro:", e)

    finally:
        cliente.close()