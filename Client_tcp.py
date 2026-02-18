import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(3)


try:
    client.connect(("127.0.0.3", 99999))
    client.send(b"GET / HTTP/1.1\nHost: www.google.com\n\n\n")
    pacote_recebidos = client.recv(1024).decode()
    print(pacote_recebidos)
except:
    print("Um erro ocorreu")