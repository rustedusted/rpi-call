import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto("woorld is on fire\nhey".encode('utf-8'), ("", 9000))
