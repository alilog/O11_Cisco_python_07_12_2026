'''
What is networking? 
Networking refers to the practice of connecting computers and other devices together to share resources and communicate with each other.

Key concepts in networking include:
- IP addresses: Unique identifiers for devices on a network.
- Subnets: Divisions of a network to organize and manage traffic.
- Routers and switches: Devices that direct network traffic.
- Protocols: Rules that govern communication between devices (e.g., TCP/IP, HTTP).
- Firewalls: Security systems that control incoming and outgoing network traffic.

Address Families
- IPv4: The fourth version of the Internet Protocol, using 32-bit addresses.
- IPv6: The sixth version of the Internet Protocol, using 128-bit addresses.
- MAC addresses: Hardware addresses used to uniquely identify devices on a local network.
'''

'''
Todo

We will craete a udp server using Python's socket module.
We will also create a udp client to communicate with the server.

'''
'''
check for free ports : netstat -a
'''
'''
AF_INET: Address family for IPv4
AF_INET6: Address family for IPv6
AF_UNIX: Address family for Unix domain sockets
SOCK_STREAM: Socket type for TCP
SOCK_DGRAM: Socket type for UDP
'''

import socket
ip = 'localhost'
port = 8000
# UDP Server
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = (ip, port)
server_socket.bind(server_address)

print(f"UDP server is up and listening on port {port}")

while True:
    data, client_address = server_socket.recvfrom(1024) # 1024 = 2 ^ 10 bytes buffer size
    print(f"Received message from {client_address}: {data.decode()}")
    # tweak the incoming data
    data =data.upper()  # convert the message to uppercase
    # also prepend 'SERVER:'
    data = f"SERVER: {data.decode()}".encode()
    server_socket.sendto(data, client_address)

'''
find the process id of the process using the port
netstat -ano | findstr :8000

to kill the process using process id (PID):
taskkill /PID <PID> /F
'''
