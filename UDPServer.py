from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(("", serverPort))
serverSocket.settimeout(1.0)

print("The server is ready to receive")

try:
    while True:
        try:
            message, clientAddress = serverSocket.recvfrom(2048)
            modifiedMessage = message.decode().upper()
            serverSocket.sendto(modifiedMessage.encode(), clientAddress)
        except timeout:
            pass
except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    serverSocket.close()
