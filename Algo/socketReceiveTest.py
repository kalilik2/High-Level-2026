import socket
import time

D_MESSAGES: list[bytes] = [b'w', b'a', b's', b'd', b'.']

ALGO_IP = "127.0.0.1"
ALGO_PORT = 3000

algo_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
algo_sock.connect((ALGO_IP,ALGO_PORT))

while(True):
    curr = time.time()

    algo_sock.send(b'w'*128)
    msg = algo_sock.recv(1024)
    print(msg)
    print(time.time() - curr)