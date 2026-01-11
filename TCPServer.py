from socket import *
import msvcrt

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(("", serverPort))
serverSocket.listen(5)


serverSocket.settimeout(0.5)

print("Server running. Press ANY key to stop...")

try:
    while True:
        if msvcrt.kbhit():
            msvcrt.getch()
            print("\nStopping server...")
            break

        try:
            connectionSocket, addr = serverSocket.accept()
        except timeout:
            continue

        with connectionSocket:
            data = connectionSocket.recv(1024)
            if data:
                connectionSocket.sendall(data.decode().upper().encode())

finally:
    serverSocket.close()
    print("Server closed. Bye!")
