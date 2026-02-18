import socket


Client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    msg = input("mensagem:")
    Client.sendto(msg.encode(), ("127.0.0.1" , 4433))
    data, sender = client.recvfrom(1024)
    print(sender[0] + ":" + data.decode())
except Exception as error:
    print("Erro de conexão")
    print(error)



