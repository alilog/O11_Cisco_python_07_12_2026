import socket
ip = 'localhost'
port = 8000
# UDP Client
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = (ip, port)

# message = "Hello, UDP server!"
# message = "Hello, UDP server!"
# get message from command line argument
import sys
message = sys.argv[1] if len(sys.argv) > 1 else "Hello, UDP server!"    
client_socket.sendto(message.encode(), server_address)
data, _ = client_socket.recvfrom(1024)
print(f"Received echo from server: {data.decode()}")
client_socket.close()