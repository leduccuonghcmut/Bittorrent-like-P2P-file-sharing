import os
import socket
import pickle
import threading
import time
from threading import Thread
import keyboard

class PEER_BE():
  
  def __init__(self, peerHost, peerPort, quit_key="q"):
    self.serverHost= None
    self.serverPort= None
    
    self.peerHost= peerHost
    self.peerPort= peerPort
    
    self.subFileSize= 512*1024
    self.byeSent = False
    self.quit_key = quit_key
    self.on_upload = None
    self.on_download = None
    self.on_error = None
  def sendByeBeforeExit(self):
        if self.byeSent:
            print("BYE signal has already been sent.")
            return

        try:
            peerConnectServerSocket = socket.socket()
            peerConnectServerSocket.connect((self.serverHost, self.serverPort))
            print("Sending BYE signal...")
            peerConnectServerSocket.send(bytes("BYE", "utf-8"))
            print("Sent: BYE")

            response = peerConnectServerSocket.recv(4096)
            print("Received response from tracker.")

            peerInform = pickle.dumps([self.peerHost, self.peerPort])
            peerConnectServerSocket.sendall(peerInform)
            peerConnectServerSocket.recv(4096)
            peerConnectServerSocket.close()

            self.byeSent = True
            print("BYE signal sent. Shutting down.")
            os.system("taskkill /F /PID " + str(os.getppid()))
        except Exception as e:
            print(f"Failed to send BYE signal: {e}")
        
  def listenForQuitKey(self):
    while True:
        if keyboard.is_pressed(self.quit_key):
            self.sendByeBeforeExit()
            break
        time.sleep(0.1)

  def seedingFileCompleted(self, filePath):
    peerConnectServerSocket= socket.socket()
    peerConnectServerSocket.connect((self.serverHost, self.serverPort))
    
    peerConnectServerSocket.send(bytes("Upload", "utf-8"))
    peerConnectServerSocket.recv(4096)
      
    peerConnectServerSocket.send(bytes(filePath, "utf-8"))
    peerConnectServerSocket.recv(4096)
      
    peerConnectServerSocket.send(bytes(self.peerHost, "utf-8"))
    peerConnectServerSocket.recv(4096)
    peerConnectServerSocket.send(bytes(str(self.peerPort), "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    sizeOfFile= os.path.getsize(filePath)
    peerConnectServerSocket.send(bytes(str(sizeOfFile), "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("Cancel", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.close()
    
  def implementUpload(self, filePath):
    peerConnectServerSocket= socket.socket()
    peerConnectServerSocket.connect((self.serverHost, self.serverPort))
    
    peerConnectServerSocket.send(bytes("Upload", "utf-8"))
    peerConnectServerSocket.recv(4096)
      
    peerConnectServerSocket.send(bytes(filePath, "utf-8"))
    peerConnectServerSocket.recv(4096)
      
    peerConnectServerSocket.send(bytes(self.peerHost, "utf-8"))
    peerConnectServerSocket.recv(4096)
    peerConnectServerSocket.send(bytes(str(self.peerPort), "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    sizeOfFile= os.path.getsize(filePath)
    peerConnectServerSocket.send(bytes(str(sizeOfFile), "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("Cancel", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.close()
    
    iterator= -1
    while True:
      if filePath[iterator]== "\\":
        break
      else:
        iterator-= 1
    fileName= filePath[(iterator+ 1): ]
    if self.on_upload:
      self.on_upload(fileName)
  
  def implementReceiveListFileExist(self):
    peerConnectServerSocket= socket.socket()
    peerConnectServerSocket.connect((self.serverHost, self.serverPort))
    
    peerConnectServerSocket.send(bytes("fileExist", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
    
    listFileExist= pickle.loads(peerConnectServerSocket.recv(10240))
    peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
    
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("Cancel", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.close()
    
    return listFileExist
  
  def implementJoinToLAN(self):
    peerConnectServerSocket= socket.socket()
    peerConnectServerSocket.connect((self.serverHost, self.serverPort))
    
    peerConnectServerSocket.send(bytes("Join to LAN", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerInform= pickle.dumps([self.peerHost, self.peerPort])
    peerConnectServerSocket.sendall(peerInform)
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("CONFIRM", "utf-8"))
    
    listPeer= pickle.loads(peerConnectServerSocket.recv(4096))
    peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
    
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("Cancel", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.close()
       
  def threadListenServerOrPeers(self, conn, addr, stopFlag):
    while not stopFlag.is_set():
      serverOrPeer = str(conn.recv(4096), "utf-8")
      conn.send(bytes("SUCCESS", "utf-8"))

      if serverOrPeer== "SERVER":
        filePartPath= str(conn.recv(4096), "utf-8")
        conn.send(bytes("SUCCESS", "utf-8"))
        
        sizeOfFile= int(str(conn.recv(4096), "utf-8"))
        conn.send(bytes("SUCCESS", "utf-8"))
  
        with open(filePartPath, "wb") as file:
          content= b''
          while sizeOfFile > 0:
            data= conn.recv(min(10240, sizeOfFile))
            if not data:
              break
            content+= data
            sizeOfFile-= len(data)
          file.write(content)
          file.close()
        conn.send(bytes("SUCCESS", "utf-8"))
        
        cancelCommand= str(conn.recv(4096), "utf-8")
        conn.send(bytes("SUCCESS", "utf-8"))
        stopFlag.set()
      else:
        if serverOrPeer== "PEER":
          filePath= str(conn.recv(4096), "utf-8")
          conn.send(bytes("SUCCESS", "utf-8"))
          
          pointer= int(str(conn.recv(4096), "utf-8"))
          conn.send(bytes("SUCCESS", "utf-8"))
          
          conn.recv(4096)
          
          with open(filePath, "rb") as file:
            file.seek(pointer)
            subContent= file.read(self.subFileSize)
            conn.sendall(subContent)
            conn.recv(4096)
            file.close()
          
          conn.send(bytes("SUCCESS", "utf-8"))
          
          cancelCommand= str(conn.recv(4096), "utf-8")
          conn.send(bytes("SUCCESS", "utf-8"))
          stopFlag.set()
    return 
  
  def listenServerOrPeers(self):
    peerSocket= socket.socket()
    peerSocket.bind((self.peerHost, self.peerPort))
    peerSocket.listen(10)
    
    while True:
      conn, addr= peerSocket.accept()
      stopFlag= threading.Event()
      condition= Thread(target= self.threadListenServerOrPeers, args= [conn, addr, stopFlag])
      condition.start()   
  def implementDownload(self, fileNameDownload):
    peerConnectServerSocket= socket.socket()
    peerConnectServerSocket.connect((self.serverHost, self.serverPort))
    
    peerConnectServerSocket.send(bytes("Download", "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.sendall(pickle.dumps(fileNameDownload))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes(self.peerHost, "utf-8"))
    peerConnectServerSocket.recv(4096)
    peerConnectServerSocket.send(bytes(str(self.peerPort), "utf-8"))
    peerConnectServerSocket.recv(4096)
    
    peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
    condition = str(peerConnectServerSocket.recv(4096), "utf-8")
    peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
    if condition == "File exist!":
        allContent = b''
        listFilePathPeer = pickle.loads(peerConnectServerSocket.recv(10240))
        peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
        
        pieces = int(str(peerConnectServerSocket.recv(4096), "utf-8"))
        print(f"Expected pieces: {pieces}")
        peerConnectServerSocket.send(bytes("SUCCESS", "utf-8"))
        
        peerConnectServerSocket.recv(4096)
        peerConnectServerSocket.send(bytes("Cancel", "utf-8"))
        peerConnectServerSocket.recv(4096)
        peerConnectServerSocket.close()

        numberOfPeers = len(listFilePathPeer)
        pointer = 0
        piecesRemain = pieces
        iteratorPeer = 0

        while piecesRemain > 0:
            filePath = listFilePathPeer[iteratorPeer % numberOfPeers][0]
            targetPeerHost = listFilePathPeer[iteratorPeer % numberOfPeers][1]
            targetPeerPort = listFilePathPeer[iteratorPeer % numberOfPeers][2]

            if targetPeerHost == self.peerHost and targetPeerPort == self.peerPort:
                with open(filePath, 'rb') as file:
                    file.seek(pointer)
                    data = file.read(self.subFileSize)
                    allContent += data
                    print(f"Downloading {fileNameDownload}: piece {pieces - piecesRemain + 1}/{pieces} from {targetPeerHost}:{targetPeerPort}")
                    file.close()
            else:
                peerConnectPeerSocket = socket.socket()
                peerConnectPeerSocket.connect((targetPeerHost, targetPeerPort))
                peerConnectPeerSocket.send(bytes("PEER", "utf-8"))
                peerConnectPeerSocket.recv(4096)
                peerConnectPeerSocket.send(bytes(filePath, "utf-8"))
                peerConnectPeerSocket.recv(4096)
                peerConnectPeerSocket.send(bytes(str(pointer), "utf-8"))
                peerConnectPeerSocket.recv(4096)
                peerConnectPeerSocket.send(bytes("CONFIRM", "utf-8"))
                data = peerConnectPeerSocket.recv(self.subFileSize)
                peerConnectPeerSocket.send(bytes("SUCCESS", "utf-8"))
                allContent += data
                print(f"Downloading {fileNameDownload}: piece {pieces - piecesRemain + 1}/{pieces} from {targetPeerHost}:{targetPeerPort}")
                peerConnectPeerSocket.recv(4096)
                peerConnectPeerSocket.send(bytes("Cancel", "utf-8"))
                peerConnectPeerSocket.recv(4096)
                peerConnectPeerSocket.close()

            pointer += self.subFileSize
            piecesRemain -= 1
            iteratorPeer += 1

        with open(fileNameDownload, 'wb') as file:
            file.write(allContent)
            print(f"File written: {len(allContent)} bytes")
            file.close()

        if self.on_download:
            self.on_download(fileNameDownload)

        filePath = os.path.abspath(fileNameDownload)
        self.seedingFileCompleted(filePath)
    else:
        if self.on_error:
            self.on_error("File " + str(fileNameDownload) + " not exist!")
  
    return

    
        








