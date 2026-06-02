import socket
import threading

SERVER_IP = "127.193.100.1"
SERVER_PORT = 5050

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
username = ""
is_exit = False

def recheive_messages():
    while True:
        try:
            if is_exit:
                break
            message, _ = client.recvfrom(1024)
            print(f"{message.decode()}")
        except Exception as e:
            print(f"An error occurred: {e}")
            break
        
receive_thread = threading.Thread(target=recheive_messages)
receive_thread.start()

username = input("Enter your username: ")
client.sendto("J01N".encode(), (SERVER_IP, SERVER_PORT))

while True:
    message = input()
    if message.lower() == "exit":
        is_exit = True
        receive_thread.join()
        break
    full_message = f"{username}: {message}"
    client.sendto(full_message.encode(), (SERVER_IP, SERVER_PORT))