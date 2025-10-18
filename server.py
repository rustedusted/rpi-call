import socket

addr = ("", 9000)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(addr)
while True:
    data = sock.recv(5)
    print(data.decode(encoding='utf-8'))
    
sock.close()
