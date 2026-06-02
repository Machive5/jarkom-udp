import socket

IP = "127.193.100.1"
PORT = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((IP, PORT))

clients = set()

print(f"server started on {IP}:{PORT}")

while True:
    try:
        message, addr = server.recvfrom(1024)
    
        if addr not in clients and message.decode() == "J01N":
            clients.add(addr)
            print(f"New client joined: {addr}")
            continue
        
        for client in clients:
            if client != addr:
                server.sendto(message, client)

    except Exception as e:
        print(f"An error occurred: {e}")
