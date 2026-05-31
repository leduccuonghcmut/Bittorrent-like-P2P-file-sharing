import socket
import threading
import pickle
import math
import os
from threading import Thread

subFileSize = 512 * 1024  

# Biến toàn cục dùng cho UI – không được backend sử dụng trực tiếp
SERVER_FEObject = None


class FileShared:
    def __init__(self, fileName, filePath, peerHost, peerPort, size):
        self.fileName = fileName
        self.numberOfPeer = 1
        self.size = size
        self.pieces = math.ceil(size / subFileSize)
        self.informPeerLocal = [[filePath, peerHost, peerPort]]


class SERVER_BE:
    def __init__(self, serverHost, serverPort, ui=None):
        self.listPeer = []
        self.listFileExist = []
        self.listFileShared = []
        self.serverHost = serverHost
        self.serverPort = serverPort
        self.ui = ui

    def _remove_peer_from_files(self, host, port):
        """Xóa peer (host, port) khỏi tất cả file đang chia sẻ.
        Nếu file không còn peer nào thì xoá luôn file đó khỏi danh sách."""
        new_list = []
        for f in self.listFileShared:
            f.informPeerLocal = [
                p for p in f.informPeerLocal
                if not (p[1] == host and p[2] == port)
            ]
            if f.informPeerLocal:          # vẫn còn peer
                f.numberOfPeer = len(f.informPeerLocal)
                new_list.append(f)
            else:
                # Xoá tên file khỏi listFileExist
                if f.fileName in self.listFileExist:
                    self.listFileExist.remove(f.fileName)
        self.listFileShared = new_list

    def implementDownload(self, conn):
        fileNameDownload = pickle.loads(conn.recv(10240))
        conn.send(bytes("SUCCESS", "utf-8"))

        peerHost = str(conn.recv(4096), "utf-8")
        conn.send(bytes("SUCCESS", "utf-8"))
        peerPort = int(str(conn.recv(4096), "utf-8"))
        conn.send(bytes("SUCCESS", "utf-8"))

        conn.recv(4096)  

        fileShareObject = next(
            (f for f in self.listFileShared if f.fileName == fileNameDownload),
            None
        )

        if fileShareObject is not None:
            conn.send(bytes("File exist!", "utf-8"))
            conn.recv(4096)
            pieces = math.ceil(fileShareObject.size / subFileSize)
            conn.sendall(pickle.dumps(fileShareObject.informPeerLocal))
            conn.recv(4096)
            conn.send(bytes(str(pieces), "utf-8"))
            conn.recv(4096)
            if self.ui:
                self.ui.showStatusCenter("Download", peerHost, peerPort,
                                         fileNameDownload, pieces)
        else:
            conn.send(bytes("File not exist!", "utf-8"))
            conn.recv(4096)

        conn.send(bytes("SUCCESS", "utf-8"))

    def implementListenPeer(self):
        with socket.socket() as serverSocket:
            serverSocket.bind((self.serverHost, self.serverPort))
            serverSocket.listen(10)

            while True:
                conn, addr = serverSocket.accept()
                stopFlag = threading.Event()
                Thread(target=self.threadListenPeer,
                       args=(conn, stopFlag), daemon=True).start()

    def implementSharing(self, filePath, peerHost, peerPort, size):
        fileName = os.path.basename(filePath)
        pieces = math.ceil(size / subFileSize)

        flagFileExist = False
        for fileSharedObject in self.listFileShared:
            if fileSharedObject.fileName == fileName:
                for informPeerLocal in fileSharedObject.informPeerLocal:
                    if informPeerLocal[1] == peerHost and informPeerLocal[2] == peerPort:
                        flagFileExist = True
                        break
                if flagFileExist:
                    break
                else:
                    flagFileExist = True
                    fileSharedObject.numberOfPeer += 1
                    fileSharedObject.informPeerLocal.append(
                        [filePath, peerHost, peerPort]
                    )
                    if self.ui:
                        self.ui.showListFileOnSystem(self.listFileShared, pieces)
                    break

        if not flagFileExist:
            newFile = FileShared(fileName, filePath, peerHost, peerPort, size)
            self.listFileShared.append(newFile)
            self.listFileExist.append(fileName)
            if self.ui:
                self.ui.showListFileOnSystem(self.listFileShared, pieces)

        if self.ui:
            self.ui.showStatusCenter("Upload", peerHost, peerPort, fileName, pieces)

    def threadListenPeer(self, conn, stopFlag):
        while not stopFlag.is_set():
            typeOfRequest = str(conn.recv(4096), "utf-8")
            conn.send(bytes("SUCCESS", "utf-8"))

            if typeOfRequest == "Join to LAN":
                peerInform = pickle.loads(conn.recv(4096))
                conn.send(bytes("SUCCESS", "utf-8"))
                if peerInform not in self.listPeer:
                    self.listPeer.append(peerInform)
                if self.ui:
                    self.ui.showPeers(typeOfRequest, peerInform)
                conn.recv(4096)
                conn.sendall(pickle.dumps(self.listPeer))
                conn.recv(4096)
                conn.send(bytes("SUCCESS", "utf-8"))
                if self.ui:
                    self.ui.showStatusCenter(typeOfRequest, peerInform[0],
                                             peerInform[1], "", "")

            elif typeOfRequest == "Cancel":
                stopFlag.set()

            elif typeOfRequest == "BYE":
                conn.send(bytes("SUCCESS", "utf-8"))
                peerInform = pickle.loads(conn.recv(4096))
                conn.send(bytes("SUCCESS", "utf-8"))

                # Xoá peer khỏi danh sách peer
                self.listPeer = [p for p in self.listPeer if p != peerInform]
                # Xoá peer khỏi tất cả file đang chia sẻ
                self._remove_peer_from_files(peerInform[0], peerInform[1])

                if self.ui:
                    self.ui.showPeers(typeOfRequest, peerInform)
                    self.ui.showStatusCenter(typeOfRequest, peerInform[0],
                                             peerInform[1], "", "")
                    self.ui.showListFileOnSystem(self.listFileShared, 0)

                conn.close()
                stopFlag.set()

            elif typeOfRequest == "Upload":
                filePath = str(conn.recv(4096), "utf-8")
                conn.send(bytes("SUCCESS", "utf-8"))
                peerHost = str(conn.recv(4096), "utf-8")
                conn.send(bytes("SUCCESS", "utf-8"))
                peerPort = int(str(conn.recv(4096), "utf-8"))
                conn.send(bytes("SUCCESS", "utf-8"))
                size = int(str(conn.recv(4096), "utf-8"))
                conn.send(bytes("SUCCESS", "utf-8"))
                self.implementSharing(filePath, peerHost, peerPort, size)

            elif typeOfRequest == "Download":
                self.implementDownload(conn)

            elif typeOfRequest == "fileExist":
                conn.recv(4096)
                conn.sendall(pickle.dumps(self.listFileExist))
                conn.recv(4096)
                conn.send(bytes("SUCCESS", "utf-8"))


if __name__ == "__main__":
    from server_fe_template import SERVER_FE

    serverHost = socket.gethostbyname(socket.gethostname())
    serverPort = 1000

    SERVER_BEObject = SERVER_BE(serverHost, serverPort)
    Thread(target=SERVER_BEObject.implementListenPeer, daemon=True).start()

    SERVER_FEObject = SERVER_FE(serverHost, serverPort)
    SERVER_BEObject.ui = SERVER_FEObject          # Gán UI cho backend
    # Giữ biến toàn cục phòng trường hợp UI template cần
    globals()['SERVER_FEObject'] = SERVER_FEObject

    SERVER_FEObject.mainloop()