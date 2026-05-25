import socket

clint = socket.socket()
clint.connect(('10.21.0.17', 5000))

arquivo = open('teto.jpg', 'rb')

while True:
    dado = arquivo.read(1024)

    if not dado:
        break

    clint.send(dado)

arquivo.close()
clint.close()

print('Arquivo recebido')