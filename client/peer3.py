
from tkinter import *
import tkinter as tk
import customtkinter as ctk
from tkinter import messagebox
import socket
from threading import Thread
import pickle
import threading
import os
import math
from PIL import Image, ImageTk
from tkinter import filedialog
import keyboard
import time

WIDTH = 900
HEIGHT = 600
subFileSize = 512 * 1024
BG_DARK      = "#0B0F19"
BG_CARD      = "#151E2E"
BG_CARD2     = "#1E293B"
ACCENT       = "#0063E6"
ACCENT_HOVER = "#1E7BFF"
ACCENT2      = "#10B981"
DANGER       = "#EF4444"
DANGER_H     = "#DC2626"
TEXT_MAIN    = "#F1F5F9"
TEXT_MUTED   = "#94A3B8"
BORDER       = "#243046"

class SlidePanel(ctk.CTkFrame):
  def __init__(self, parent, start_pos, end_pos):
      super().__init__(master=parent,
                       fg_color=BG_CARD,
                       border_width=1,
                       border_color=BORDER,
                       corner_radius=12)
      
      self.start_pos = start_pos
      self.end_pos = end_pos
      self.width = abs(start_pos - end_pos)
      self.pos = start_pos
      self.in_start_pos = True
      
      self.place(relx=self.start_pos, rely=0, relwidth=self.width, relheight=0.65)
      
  def animate(self):
      pass

class PEER_FE(ctk.CTk):
  
  def __init__(self, peerHost, peerPort):
    super().__init__()
    self.username = None
    self.password = None
    
    self.numberOfFileUploaded= 0
    self.numberOfFileDownloaded= 0
    
    self.fileUploaded= []
    self.fileDownloaded= []
    self.fileExist= []

    self.peerHost= peerHost
    self.peerPort= peerPort
    
    self.configure(fg_color=BG_DARK)
    
    self.frameInitialPage= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
    self.frameExecuteLoginButton= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
    self.frameConnectToServer= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
    self.frameMainPage= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
    self.frameExecuteUploadButton= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
    self.frameExecuteDownloadButton= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
    
    self.textFileExist= None
    self.outputFileDownload = None
    self.outputFileUpload = None

    self.ServerHost = None
    self.ServerPort = None

    self.resizable(False, False)
    self.title("BitTorrent Peer Client — P2P File Sharing")
    self.geometry(f"{WIDTH}x{HEIGHT}")
  
    self.current_frame = self.initialPage()
    self.current_frame.pack(fill="both", expand=True)  
    
  def switch_frame(self, frame):
    self.current_frame.pack_forget()
    self.current_frame = frame()
    self.current_frame.pack(fill="both", expand=True) 
    
  def changeTheme(self):
    ctk.set_appearance_mode("dark")

  def _load_logo(self, size=(110, 110)):
    try:
        path = os.path.join(os.path.dirname(__file__), "HCMUT_official_logo.png")
        img = Image.open(path).resize(size, Image.LANCZOS)
        return ctk.CTkImage(light_image=img, dark_image=img, size=size)
    except Exception:
        return None

  def _divider(self, parent):
    return ctk.CTkFrame(parent, height=1, fg_color=BORDER)

  def initialPage(self):
        f = self.frameInitialPage
        f.configure(fg_color=BG_DARK)
        
        for w in f.winfo_children():
            w.destroy()
            
        centre = ctk.CTkFrame(f, fg_color="transparent")
        centre.place(relx=0.5, rely=0.48, anchor="center")
        
        logo = self._load_logo((110, 110))
        if logo:
            ctk.CTkLabel(centre, image=logo, text="").pack(pady=(0, 12))
            
        ctk.CTkLabel(centre,
                     text="HO CHI MINH CITY UNIVERSITY OF TECHNOLOGY",
                     font=("Segoe UI", 9, "bold"),
                     text_color=TEXT_MUTED).pack()
                     
        ctk.CTkLabel(centre,
                     text="PEER CLIENT 3",
                     font=("Segoe UI", 32, "bold"),
                     text_color=TEXT_MAIN).pack(pady=(4, 2))
                     
        ctk.CTkLabel(centre,
                     text="P2P BitTorrent File Sharing Network",
                     font=("Segoe UI", 13),
                     text_color=ACCENT).pack(pady=(0, 24))
                     
        card = ctk.CTkFrame(centre, fg_color=BG_CARD, corner_radius=16, border_width=1, border_color=BORDER, width=380)
        card.pack(fill="x")
        
        ctk.CTkLabel(card, text="Peer Authentication", font=("Segoe UI", 16, "bold"), text_color=TEXT_MAIN).pack(pady=(22, 16))
        
        username_entry = ctk.CTkEntry(
            card, placeholder_text="Username", width=310, height=40,
            font=("Segoe UI", 13), fg_color=BG_CARD2, border_color=BORDER,
            text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, corner_radius=8
        )
        username_entry.pack(pady=(0, 10), padx=34)
        
        password_entry = ctk.CTkEntry(
            card, placeholder_text="Password", width=310, height=40,
            font=("Segoe UI", 13), fg_color=BG_CARD2, border_color=BORDER,
            text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, corner_radius=8, show="•"
        )
        password_entry.pack(pady=(0, 16), padx=34)
        
        btn_login = ctk.CTkButton(
            card, text="Login", font=("Segoe UI", 13, "bold"), height=40, corner_radius=8,
            fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color="white",
            command=lambda: self.executeConfirmButton(username_entry, password_entry)
        )
        btn_login.pack(pady=(0, 24), padx=34, fill="x")
        
        return f

  def executeConfirmButton(self, usernameEntry, passwordEntry):
    self.username= usernameEntry.get()
    self.password= passwordEntry.get()
    self.switch_frame(self.connectToServer)
    
  def connectToServer(self):
    f = self.frameConnectToServer
    f.configure(fg_color=BG_DARK)
    
    for w in f.winfo_children():
        w.destroy()
        
    centre = ctk.CTkFrame(f, fg_color="transparent")
    centre.place(relx=0.5, rely=0.5, anchor="center")
    
    logo = self._load_logo((80, 80))
    if logo:
        ctk.CTkLabel(centre, image=logo, text="").pack(pady=(0, 10))
        
    ctk.CTkLabel(centre, text="JOIN SHARING NETWORK", font=("Segoe UI", 26, "bold"), text_color=TEXT_MAIN).pack(pady=(0, 4))
    ctk.CTkLabel(centre, text="Establish connection with the Tracker Server", font=("Segoe UI", 12), text_color=TEXT_MUTED).pack(pady=(0, 20))
    
    card = ctk.CTkFrame(centre, fg_color=BG_CARD, corner_radius=16, border_width=1, border_color=BORDER, width=380)
    card.pack(fill="x")
    
    ctk.CTkLabel(card, text="Tracker Server Info", font=("Segoe UI", 14, "bold"), text_color=TEXT_MAIN).pack(pady=(16, 12))
    
    ctk.CTkLabel(card, text="Server Host Address", font=("Segoe UI", 11, "bold"), text_color=TEXT_MUTED, anchor="w").pack(padx=34, fill="x", pady=(4, 2))
    serverHostEntry = ctk.CTkEntry(
        card, placeholder_text="e.g. 127.0.0.1", width=310, height=38,
        font=("Segoe UI", 13), fg_color=BG_CARD2, border_color=BORDER,
        text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, corner_radius=8
    )
    serverHostEntry.insert(0, "127.0.0.1")
    serverHostEntry.pack(pady=(0, 10), padx=34)
    
    ctk.CTkLabel(card, text="Server Port Number", font=("Segoe UI", 11, "bold"), text_color=TEXT_MUTED, anchor="w").pack(padx=34, fill="x", pady=(4, 2))
    serverPortEntry = ctk.CTkEntry(
        card, placeholder_text="e.g. 1000", width=310, height=38,
        font=("Segoe UI", 13), fg_color=BG_CARD2, border_color=BORDER,
        text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, corner_radius=8
    )
    serverPortEntry.insert(0, "1000")
    serverPortEntry.pack(pady=(0, 18), padx=34)
    
    btn_connect = ctk.CTkButton(
        card, text="Connect to Server", font=("Segoe UI", 13, "bold"), height=40, corner_radius=8,
        fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color="white",
        command=lambda: self.executeConnectToServerButton(serverHostEntry, serverPortEntry)
    )
    btn_connect.pack(pady=(0, 20), padx=34, fill="x")
    
    return f
  
  def executeConnectToServerButton(self, serverHost, serverPort):
    self.ServerHost= str(serverHost.get())
    self.ServerPort= int(serverPort.get())
    
    PEER_BEObject.serverHost= self.ServerHost
    PEER_BEObject.serverPort= self.ServerPort
    
    PEER_BEObject.implementJoinToLAN()
    
    messagebox.showinfo("Successful", "Connected to Server!")
    self.switch_frame(self.mainPage)
    
  def mainPage(self):
    f = self.frameMainPage
    f.configure(fg_color=BG_DARK)
    
    for w in f.winfo_children():
        w.destroy()
        
    navbar = ctk.CTkFrame(f, fg_color=BG_CARD, height=58, corner_radius=0)
    navbar.pack(fill="x", side="top")
    navbar.pack_propagate(False)
    
    logo = self._load_logo((36, 36))
    if logo:
        ctk.CTkLabel(navbar, image=logo, text="", fg_color="transparent").pack(side="left", padx=(16, 8), pady=10)
        
    ctk.CTkLabel(navbar, text="PEER CLIENT 3", font=("Segoe UI", 15, "bold"), text_color=TEXT_MAIN).pack(side="left", pady=10)
    
    status_indicator = ctk.CTkLabel(navbar, text="⬤  ONLINE", font=("Segoe UI", 11, "bold"), text_color=ACCENT2)
    status_indicator.pack(side="right", padx=16, pady=12)
    
    body = ctk.CTkFrame(f, fg_color="transparent")
    body.pack(fill="both", expand=True, padx=20, pady=14)
    
    info_card = ctk.CTkFrame(body, fg_color=BG_CARD, corner_radius=12, border_width=1, border_color=BORDER)
    info_card.pack(fill="x", pady=(10, 20))
    
    inner = ctk.CTkFrame(info_card, fg_color="transparent")
    inner.pack(padx=20, pady=12, fill="x")
    
    ctk.CTkLabel(inner, text="CLIENT PORT", font=("Segoe UI", 10, "bold"), text_color=TEXT_MUTED).pack(anchor="w")
    ctk.CTkLabel(inner, text=f"{self.peerHost} : {self.peerPort}", font=("Consolas", 14, "bold"), text_color=TEXT_MAIN).pack(anchor="w", pady=(2, 10))
    
    ctk.CTkLabel(inner, text="CONNECTED TRACKER", font=("Segoe UI", 10, "bold"), text_color=TEXT_MUTED).pack(anchor="w")
    ctk.CTkLabel(inner, text=f"{self.ServerHost} : {self.ServerPort}", font=("Consolas", 14), text_color=ACCENT).pack(anchor="w", pady=(2, 0))
    
    action_card = ctk.CTkFrame(body, fg_color=BG_CARD, corner_radius=12, border_width=1, border_color=BORDER)
    action_card.pack(fill="both", expand=True, pady=(0, 20))
    
    ctk.CTkLabel(action_card, text="P2P SHARING OPERATIONS", font=("Segoe UI", 12, "bold"), text_color=TEXT_MAIN).pack(pady=(16, 20))
    
    btn_container = ctk.CTkFrame(action_card, fg_color="transparent")
    btn_container.pack(pady=10)
    
    btn_upload = ctk.CTkButton(
        btn_container, text="📤  UPLOAD & SEED", font=("Segoe UI", 14, "bold"), width=200, height=50, corner_radius=8,
        fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color="white",
        command=lambda: self.switch_frame(self.executeUploadButton)
    )
    btn_upload.pack(side="left", padx=15)
    
    btn_download = ctk.CTkButton(
        btn_container, text="📥  LEECH & DOWNLOAD", font=("Segoe UI", 14, "bold"), width=200, height=50, corner_radius=8,
        fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color="white",
        command=lambda: self.switch_frame(self.executeDownloadButton)
    )
    btn_download.pack(side="left", padx=15)
    
    return f
  
  def executeUploadButton(self):
    f = self.frameExecuteUploadButton
    f.configure(fg_color=BG_DARK)
    
    for w in f.winfo_children():
        w.destroy()
            
    navbar = ctk.CTkFrame(f, fg_color=BG_CARD, height=58, corner_radius=0)
    navbar.pack(fill="x", side="top")
    navbar.pack_propagate(False)
    
    logo = self._load_logo((36, 36))
    if logo:
        ctk.CTkLabel(navbar, image=logo, text="", fg_color="transparent").pack(side="left", padx=(16, 8), pady=10)
    ctk.CTkLabel(navbar, text="Seeding & Uploads", font=("Segoe UI", 15, "bold"), text_color=TEXT_MAIN).pack(side="left", pady=10)
    
    btn_back = ctk.CTkButton(
        navbar, text="← Main Dashboard", font=("Segoe UI", 11, "bold"), width=120, height=34, corner_radius=8,
        fg_color=DANGER, hover_color=DANGER_H, text_color="white",
        command=lambda: self.switch_frame(self.mainPage)
    )
    btn_back.pack(side="right", padx=12, pady=12)
    
    body = ctk.CTkFrame(f, fg_color="transparent")
    body.pack(fill="both", expand=True, padx=20, pady=14)
    
    left_col = ctk.CTkFrame(body, fg_color="transparent")
    left_col.pack(side="left", fill="both", expand=True, padx=(0, 10))
    
    upload_card = ctk.CTkFrame(left_col, fg_color=BG_CARD, corner_radius=12, border_width=1, border_color=BORDER)
    upload_card.pack(fill="both", expand=True, pady=(0, 10))
    
    ctk.CTkLabel(upload_card, text="SELECT FILE TO REGISTER & SEED", font=("Segoe UI", 12, "bold"), text_color=TEXT_MAIN).pack(pady=(16, 12))
    
    upload_entry = ctk.CTkEntry(
        upload_card, width=320, height=38, font=("Consolas", 11), fg_color=BG_CARD2, border_color=BORDER,
        text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, corner_radius=8, placeholder_text="File path..."
    )
    upload_entry.pack(pady=10, padx=20)
    
    btn_select = ctk.CTkButton(
        upload_card, text="🔍  Browse Local File", font=("Segoe UI", 11, "bold"), width=180, height=34, corner_radius=8,
        fg_color=BG_CARD2, hover_color=BORDER, text_color=TEXT_MAIN, border_width=1, border_color=BORDER,
        command=lambda: self.select_file(upload_entry)
    )
    btn_select.pack(pady=6)
    
    btn_upload = ctk.CTkButton(
        upload_card, text="📤  Register & Seed File", font=("Segoe UI", 12, "bold"), width=220, height=40, corner_radius=8,
        fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color="white",
        command=lambda: self.getFileUpload(upload_entry)
    )
    btn_upload.pack(pady=(20, 16))
    
    seeding_card = ctk.CTkFrame(body, fg_color=BG_CARD, border_width=1, border_color=BORDER, corner_radius=12)
    seeding_card.pack(side="right", fill="both", expand=True, padx=(10, 0))
            
    header_list = ctk.CTkFrame(seeding_card, fg_color="transparent")
    header_list.pack(fill="x", padx=16, pady=(12, 6))
    ctk.CTkLabel(header_list, text="📄  CURRENTLY SEEDING FILES", font=("Segoe UI", 12, "bold"), text_color=TEXT_MAIN).pack(anchor="w")
    self._divider(seeding_card).pack(fill="x", padx=16)
    
    self.outputFileUpload = ctk.CTkTextbox(seeding_card, fg_color=BG_CARD2, text_color=TEXT_MAIN, border_width=1, border_color=BORDER, corner_radius=6, font=("Consolas", 12), wrap="word")
    self.outputFileUpload.pack(fill="both", expand=True, padx=16, pady=(10, 16))
    
    self.outputFileUpload.configure(state=NORMAL)
    self.outputFileUpload.delete(1.0, ctk.END)
    for i, name in enumerate(self.fileUploaded, 1):
        self.outputFileUpload.insert(ctk.END, f" {i}.  🟢  \"{name}\"\n\n")
    self.outputFileUpload.see(ctk.END)
    self.outputFileUpload.configure(state=DISABLED)
    
    return f

  def select_file(self, upload_entry):
    file_path = filedialog.askopenfilename(
        title="Select a file to upload",
        filetypes=(("All files", "*.*"), ("Text files", "*.txt"), ("PDF files", "*.pdf"))
    )
    if file_path:
        file_path = file_path.replace("/", "\\")
        upload_entry.delete(0, tk.END)
        upload_entry.insert(0, file_path)
  
  def getFileUpload(self, upload_entry):
    filePathUpload= upload_entry.get()
    if os.path.exists(filePathUpload):
      condition= Thread(target= PEER_BEObject.implementUpload, args= [filePathUpload])
      condition.start()
      self.switch_frame(self.executeUploadButton)
    else:
      messagebox.showerror("Error", "File don't exist!")
      
  def showFileUploaded(self, fileName):
    if fileName not in self.fileUploaded:
      self.fileUploaded.append(fileName)
    try:
      if self.outputFileUpload and self.outputFileUpload.winfo_exists():
        self.outputFileUpload.configure(state=NORMAL)
        self.outputFileUpload.delete(1.0, ctk.END)
        for i, name in enumerate(self.fileUploaded, 1):
          self.outputFileUpload.insert(ctk.END, f" {i}.  🟢  \"{name}\"\n\n" )
        self.outputFileUpload.see(ctk.END)
        self.outputFileUpload.configure(state=DISABLED)
    except Exception:
      pass
    
  def showMoment(self):
    frame = ctk.CTkFrame(self, width=(WIDTH + 120), height=700, fg_color=BG_DARK)
    header_upload = ctk.CTkLabel(frame, text="WAITING A MOMENT!", font=("Segoe UI", 36, "bold"), text_color=TEXT_MAIN)
    header_upload.place(relx=0.5, rely=0.5, anchor=CENTER)
    return frame
      
  def executeDownloadButton(self):
    f = self.frameExecuteDownloadButton
    f.configure(fg_color=BG_DARK)
    
    for w in f.winfo_children():
        w.destroy()
            
    navbar = ctk.CTkFrame(f, fg_color=BG_CARD, height=58, corner_radius=0)
    navbar.pack(fill="x", side="top")
    navbar.pack_propagate(False)
    
    logo = self._load_logo((36, 36))
    if logo:
        ctk.CTkLabel(navbar, image=logo, text="", fg_color="transparent").pack(side="left", padx=(16, 8), pady=10)
    ctk.CTkLabel(navbar, text="Leech & Downloads", font=("Segoe UI", 15, "bold"), text_color=TEXT_MAIN).pack(side="left", pady=10)
    
    btn_back = ctk.CTkButton(
        navbar, text="← Main Dashboard", font=("Segoe UI", 11, "bold"), width=120, height=34, corner_radius=8,
        fg_color=DANGER, hover_color=DANGER_H, text_color="white",
        command=lambda: self.switch_frame(self.mainPage)
    )
    btn_back.pack(side="right", padx=12, pady=12)
    
    body = ctk.CTkFrame(f, fg_color="transparent")
    body.pack(fill="both", expand=True, padx=20, pady=14)
    
    left_col = ctk.CTkFrame(body, fg_color=BG_CARD, corner_radius=12, border_width=1, border_color=BORDER)
    left_col.pack(side="left", fill="both", expand=True, padx=(0, 10))
    
    hdr_left = ctk.CTkFrame(left_col, fg_color="transparent")
    hdr_left.pack(fill="x", padx=16, pady=(12, 6))
    ctk.CTkLabel(hdr_left, text="📄  AVAILABLE FILES ON LAN", font=("Segoe UI", 12, "bold"), text_color=TEXT_MAIN).pack(anchor="w")
    self._divider(left_col).pack(fill="x", padx=16)
    
    self.textFileExist = ctk.CTkTextbox(left_col, fg_color=BG_CARD2, text_color=TEXT_MAIN, border_width=1, border_color=BORDER, corner_radius=6, font=("Consolas", 12), wrap="word")
    self.textFileExist.pack(fill="both", expand=True, padx=16, pady=(10, 16))
    self.textFileExist.configure(state=tk.DISABLED)
    self.showFileExist()
    
    right_col = ctk.CTkFrame(body, fg_color="transparent")
    right_col.pack(side="right", fill="both", expand=True, padx=(10, 0))
    
    dl_form = ctk.CTkFrame(right_col, fg_color=BG_CARD, corner_radius=12, border_width=1, border_color=BORDER)
    dl_form.pack(fill="x", pady=(0, 10))
    
    ctk.CTkLabel(dl_form, text="REQUEST DOWNLOAD", font=("Segoe UI", 12, "bold"), text_color=TEXT_MAIN).pack(pady=(12, 6))
    
    download_entry = ctk.CTkEntry(
        dl_form, width=320, height=38, font=("Consolas", 11), fg_color=BG_CARD2, border_color=BORDER,
        text_color=TEXT_MAIN, placeholder_text_color=TEXT_MUTED, corner_radius=8, placeholder_text="Enter file name (e.g. video.mp4)"
    )
    download_entry.pack(pady=8, padx=20)
    
    btn_download = ctk.CTkButton(
        dl_form, text="📥  Start Leech & Download", font=("Segoe UI", 12, "bold"), width=240, height=38, corner_radius=8,
        fg_color=ACCENT, hover_color=ACCENT_HOVER, text_color="white",
        command=lambda: self.getFileDownload(download_entry)
    )
    btn_download.pack(pady=(6, 12))
    
    history_card = ctk.CTkFrame(right_col, fg_color=BG_CARD, border_width=1, border_color=BORDER, corner_radius=12)
    history_card.pack(fill="both", expand=True, pady=(10, 0))
            
    hdr_right = ctk.CTkFrame(history_card, fg_color="transparent")
    hdr_right.pack(fill="x", padx=16, pady=(12, 6))
    ctk.CTkLabel(hdr_right, text="⬇  DOWNLOADED FILES HISTORY", font=("Segoe UI", 12, "bold"), text_color=TEXT_MAIN).pack(anchor="w")
    self._divider(history_card).pack(fill="x", padx=16)
    
    self.outputFileDownload = ctk.CTkTextbox(history_card, fg_color=BG_CARD2, text_color=TEXT_MAIN, border_width=1, border_color=BORDER, corner_radius=6, font=("Consolas", 12), wrap="word")
    self.outputFileDownload.pack(fill="both", expand=True, padx=16, pady=(10, 16))
    
    self.outputFileDownload.configure(state=NORMAL)
    self.outputFileDownload.delete(1.0, ctk.END)
    for i, name in enumerate(self.fileDownloaded, 1):
        self.outputFileDownload.insert(ctk.END, f" {i}.  🔵  \"{name}\"\n\n")
    self.outputFileDownload.see(ctk.END)
    self.outputFileDownload.configure(state=tk.DISABLED)
    
    return f
  
  def getFileDownload(self, download_entry):
    stringFileNameDownload= str(download_entry.get())
    if stringFileNameDownload== "":
      messagebox.showerror("Error", "Please enter a file name!")
    else:
      listFileNameDownload= []
      iteratorLeft= 0
      iteratorRight= 0
      while True:
        if iteratorRight == len(stringFileNameDownload) -1:
          listFileNameDownload.append(stringFileNameDownload[iteratorLeft: (iteratorRight+ 1)])
          break
        else:
          if stringFileNameDownload[iteratorRight]== ",":
            listFileNameDownload.append(stringFileNameDownload[iteratorLeft: iteratorRight])
            iteratorLeft= iteratorRight+ 2
            iteratorRight= iteratorLeft
          else:
            iteratorRight+= 1
      
      for fileNameDownload in listFileNameDownload:  
        condition= Thread(target= PEER_BEObject.implementDownload, args=[fileNameDownload])
        condition.start()
      
      self.switch_frame(self.executeDownloadButton)
  
  def showFileDownloaded(self, fileName):
    if fileName not in self.fileDownloaded:
      self.fileDownloaded.append(fileName)
    try:
      if self.outputFileDownload and self.outputFileDownload.winfo_exists():
        self.outputFileDownload.configure(state=NORMAL)
        self.outputFileDownload.delete(1.0, ctk.END)
        for i, name in enumerate(self.fileDownloaded, 1):
          self.outputFileDownload.insert(ctk.END, f" {i}.  🔵  \"{name}\"\n\n" )
        self.outputFileDownload.see(ctk.END)
        self.outputFileDownload.configure(state=DISABLED)
    except Exception:
      pass

  def showFileExist(self):
    self.fileExist= PEER_BEObject.implementReceiveListFileExist()
    self.textFileExist.configure(state=NORMAL)
    count=1
    self.textFileExist.delete(1.0, ctk.END)
    for file in self.fileExist:
        self.textFileExist.insert(ctk.END, f" {count}.  📄  {file}\n\n" )
        count +=1
    self.textFileExist.see(ctk.END)
    self.textFileExist.configure(state=DISABLED)

class PEER_BE():
  
  def __init__(self, peerHost, peerPort):
    self.serverHost= None
    self.serverPort= None
    
    self.peerHost= peerHost
    self.peerPort= peerPort
    self.byeSent = False
    self.subFileSize= 512*1024
  def sendByeBeforeExit(self):
        if self.byeSent:
            print("🔴 Tín hiệu BYE đã được gửi, không gửi lại.")
            return

        try:
            peerConnectServerSocket = socket.socket()
            peerConnectServerSocket.connect((self.serverHost, self.serverPort))
            print("🔴 Đang gửi tín hiệu BYE...")
            peerConnectServerSocket.send(bytes("BYE", "utf-8"))
            print("📤 Đã gửi: BYE")

            response = peerConnectServerSocket.recv(4096)
            print(f"📩 Nhận phản hồi từ server: {response.decode('utf-8')}")

            peerInform = pickle.dumps([self.peerHost, self.peerPort])
            peerConnectServerSocket.sendall(peerInform)
            peerConnectServerSocket.recv(4096)
            peerConnectServerSocket.close()

            self.byeSent = True
            print("✅ Đã gửi tín hiệu BYE và chuẩn bị thoát.")
            os.system("taskkill /F /PID " + str(os.getppid()))
        except Exception as e:
            print(f"📥 Lỗi khi gửi BYE: {e}")
        
  def listenForQuitKey(self):
    while True:
        if keyboard.is_pressed('e'):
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
    messagebox.showinfo("Successful", "Upload file "+ str(fileName)+ " completed!")
    PEER_FEObject.fileUploaded.append(fileName)
    PEER_FEObject.showFileUploaded(fileName)
  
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
            subContent= file.read(subFileSize)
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
        print(f"Pieces expected: {pieces}")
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
                    print(f"Downloading file: {fileNameDownload} ,Piece {pieces - piecesRemain + 1}/{pieces} from {targetPeerHost}:{targetPeerPort}")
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
                print(f"Downloading file: {fileNameDownload} ,Piece {pieces - piecesRemain + 1}/{pieces} from {targetPeerHost}:{targetPeerPort}")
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

        messagebox.showinfo("Successful", "Download file " + str(fileNameDownload) + " completed!")
        PEER_FEObject.fileDownloaded.append(fileNameDownload)
        PEER_FEObject.showFileDownloaded(fileNameDownload)

        filePath = os.path.abspath(fileNameDownload)
        self.seedingFileCompleted(filePath)
    else:
        messagebox.showerror("Error", "File " + str(fileNameDownload) + " not exist!")
  
    return

    
        
if __name__ == "__main__":
  
  peerHost= socket.gethostbyname(socket.gethostname())
  
  
  peerPort= 1003
  PEER_BEObject= PEER_BE(peerHost, peerPort)
  condition1= Thread(target= PEER_BEObject.listenServerOrPeers)
  condition1.start()
  condition2 = Thread(target=PEER_BEObject.listenForQuitKey)
  condition2.start() 
  PEER_FEObject = PEER_FE(peerHost, peerPort)
  PEER_FEObject.mainloop()
    