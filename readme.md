# Projeto Servidor TCP Inversor

Este projeto consiste em um servidor TCP que recebe mensagens de clientes e retorna essas mensagens invertidas. O sistema suporta multiplos clientes simultaneamente, com controle de ate 8 conexoes concorrentes.

## Pre-requisitos
* Python instalado (versao 3.x)
* Terminal (PowerShell ou CMD)

Todos os arquivos devem estar na mesma pasta:
* servidor.py
* cliente.py
* teste_concorrente.py

---

## Como Executar o Projeto

### 1. Iniciar o servidor
No terminal, navegue ate a pasta do projeto e execute:
    python servidor.py

### 2. Executar o cliente (teste simples)
Abra um novo terminal (sem fechar o servidor) e execute:
    python cliente.py

### 3. Teste de concorrencia (multiplos clientes)
Para testar varias conexoes simultaneas, abra outro terminal e execute:
    python teste_concorrente.py

