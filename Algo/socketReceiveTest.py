import socket

D_MESSAGES: list[bytes] = [b'w', b'a', b's', b'd', b'.']

ALGO_IP = "127.0.0.1"
ALGO_PORT = 3000

algo_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
algo_sock.connect((ALGO_IP,ALGO_PORT))

while(True):
    algo_sock.send(D_MESSAGES[0])
    msg = algo_sock.recv(4)
    print(msg)