from tkinter import *
import tkinter as tk
import os
import customtkinter as ctk
from PIL import Image
from tkinter import messagebox
import datetime


WIDTH = 960
HEIGHT = 640
SERVER_USERNAME = 'admin'
SERVER_PASSWORD = 'admin'

BG_DARK      = "#0B0F19"   
BG_CARD      = "#151E2E"   
BG_CARD2     = "#1E293B"   
ACCENT       = "#0063E6"   
ACCENT_HOVER = "#1E7BFF"   
ACCENT2      = "#10B981"   
ACCENT2_H    = "#059669"
DANGER       = "#EF4444"  
DANGER_H     = "#DC2626"
TEXT_MAIN    = "#F1F5F9"   
TEXT_MUTED   = "#94A3B8"   
BORDER       = "#243046"  

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# SlidePanel
class SlidePanel(ctk.CTkFrame):
    def __init__(self, parent, start_pos, end_pos):
        super().__init__(master=parent,
                         fg_color=BG_CARD,
                         border_width=1,
                         border_color=BORDER,
                         corner_radius=12)

        self.start_pos = start_pos
        self.end_pos   = end_pos
        self.width     = abs(start_pos - end_pos)
        self.pos       = start_pos
        self.in_start_pos = True

        self.place(relx=self.start_pos, rely=0.11,
                   relwidth=self.width, relheight=0.86)

    def animate(self):
        if self.in_start_pos:
            self.animate_forward()
        else:
            self.animate_backward()

    def animate_forward(self):
        if self.pos > self.end_pos:
            self.pos -= 0.015
            self.place(relx=self.pos, rely=0.11,
                       relwidth=self.width, relheight=0.86)
            self.after(8, self.animate_forward)
        else:
            self.pos = self.end_pos
            self.in_start_pos = False

    def animate_backward(self):
        if self.pos < self.start_pos:
            self.pos += 0.015
            self.place(relx=self.pos, rely=0.11,
                       relwidth=self.width, relheight=0.86)
            self.after(8, self.animate_backward)
        else:
            self.pos = self.start_pos
            self.in_start_pos = True


# SERVER_FE
class SERVER_FE(ctk.CTk):
    def __init__(self, serverHost, serverPort):
        super().__init__()
        self.username       = None
        self.password       = None
        self.numberOfPeers  = 0
        self.serverHost     = serverHost
        self.serverPort     = serverPort

        self.configure(fg_color=BG_DARK)
        self.title("Tracker Server — P2P File Sharing Network")
        self.resizable(False, False)
        self.geometry(f"{WIDTH}x{HEIGHT}")

        # Pre-create frames 
        self.frameInitialPage       = ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
        self.frameExecuteLoginButton= ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
        self.frameMainPage          = ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)
        self.frameListFilesOnSystem = ctk.CTkFrame(self, width=WIDTH, height=HEIGHT, fg_color=BG_DARK)

        # Shared widgets (created once, reused) 
        self.outputStatusCenter = ctk.CTkTextbox(
            self.frameMainPage,
            fg_color=BG_CARD2, text_color=TEXT_MAIN,
            border_width=1, border_color=BORDER,
            corner_radius=8, font=("Consolas", 12),
            wrap="word"
        )
        self.animate_panel   = SlidePanel(self.frameMainPage, 1, 0.72)
        self.outputListPeer  = ctk.CTkTextbox(
            self.animate_panel,
            fg_color=BG_CARD2, text_color=TEXT_MAIN,
            border_width=0, font=("Consolas", 12), wrap="word"
        )
        self.outputFileOnSystem = ctk.CTkTextbox(
            self.frameListFilesOnSystem,
            fg_color=BG_CARD2, text_color=TEXT_MAIN,
            border_width=0, font=("Consolas", 12), wrap="word"
        )

        self.current_frame = None
        self.switch_frame(self.initialPage)

    # Utility 
    def _load_logo(self, size=(110, 110)):
        """Return a CTkImage of the HCMUT logo, or None on failure."""
        try:
            path  = os.path.join(os.path.dirname(__file__), "HCMUT_official_logo.png")
            img   = Image.open(path).resize(size, Image.LANCZOS)
            return ctk.CTkImage(light_image=img, dark_image=img, size=size)
        except Exception:
            return None

    def _section_label(self, parent, text):
        return ctk.CTkLabel(parent, text=text,
                            font=("Segoe UI", 11, "bold"),
                            text_color=TEXT_MUTED,
                            anchor="w")

    def _divider(self, parent):
        return ctk.CTkFrame(parent, height=1, fg_color=BORDER)

    def switch_frame(self, frame_function):
        if self.current_frame is not None:
            self.current_frame.pack_forget()
        self.current_frame = frame_function()
        self.current_frame.pack(fill="both", expand=True)

    def changeTheme(self):
        # Locked in Dark Mode
        ctk.set_appearance_mode("dark")

    # Pages
    def initialPage(self):
        f = self.frameInitialPage
        f.configure(fg_color=BG_DARK)

        # Clear any previous children
        for w in f.winfo_children():
            w.destroy()

        # Centre column
        centre = ctk.CTkFrame(f, fg_color="transparent")
        centre.place(relx=0.5, rely=0.48, anchor="center")

        # Logo
        logo = self._load_logo((110, 110))
        if logo:
            ctk.CTkLabel(centre, image=logo, text="").pack(pady=(0, 12))

        # University tag
        ctk.CTkLabel(centre,
                     text="HO CHI MINH CITY UNIVERSITY OF TECHNOLOGY",
                     font=("Segoe UI", 9, "bold"),
                     text_color=TEXT_MUTED).pack()

        # App title
        ctk.CTkLabel(centre,
                     text="TRACKER SERVER",
                     font=("Segoe UI", 32, "bold"),
                     text_color=TEXT_MAIN).pack(pady=(4, 2))

        ctk.CTkLabel(centre,
                     text="P2P BitTorrent File Sharing Network",
                     font=("Segoe UI", 13),
                     text_color=ACCENT).pack(pady=(0, 24))

        # Login card 
        card = ctk.CTkFrame(centre,
                            fg_color=BG_CARD,
                            corner_radius=16,
                            border_width=1,
                            border_color=BORDER,
                            width=380)
        card.pack(fill="x")

        ctk.CTkLabel(card,
                     text="Admin Login Portal",
                     font=("Segoe UI", 16, "bold"),
                     text_color=TEXT_MAIN).pack(pady=(22, 16))

        username_entry = ctk.CTkEntry(
            card, placeholder_text="Username",
            width=310, height=40,
            font=("Segoe UI", 13),
            fg_color=BG_CARD2,
            border_color=BORDER,
            text_color=TEXT_MAIN,
            placeholder_text_color=TEXT_MUTED,
            corner_radius=8
        )
        username_entry.pack(pady=(0, 10), padx=34)

        password_entry = ctk.CTkEntry(
            card, placeholder_text="Password",
            width=310, height=40,
            font=("Segoe UI", 13),
            fg_color=BG_CARD2,
            border_color=BORDER,
            text_color=TEXT_MAIN,
            placeholder_text_color=TEXT_MUTED,
            corner_radius=8,
            show="•"
        )
        password_entry.pack(pady=(0, 16), padx=34)

        btn_login = ctk.CTkButton(
            card, text="Sign In",
            font=("Segoe UI", 13, "bold"),
            height=40, corner_radius=8,
            fg_color=ACCENT, hover_color=ACCENT_HOVER,
            text_color="white",
            command=lambda: self.check_login(username_entry, password_entry)
        )
        btn_login.pack(pady=(0, 24), padx=34, fill="x")

        return f

    def check_login(self, username_entry, password_entry):
        username = username_entry.get()
        password = password_entry.get()
        if username == SERVER_USERNAME and password == SERVER_PASSWORD:
            self.username = username
            self.password = password
            messagebox.showinfo("Success", "Login successful!")
            self.switch_frame(self.mainPage)
        else:
            messagebox.showerror("Error", "Invalid credentials. Try again.")

    def mainPage(self):
        f = self.frameMainPage
        f.configure(fg_color=BG_DARK)
        
        # Keep textboxes and animate_panel
        for w in f.winfo_children():
            if w not in (self.outputStatusCenter, self.animate_panel):
                w.destroy()

        # Top nav bar
        navbar = ctk.CTkFrame(f, fg_color=BG_CARD, height=58, corner_radius=0, border_width=0)
        navbar.pack(fill="x", side="top")
        navbar.pack_propagate(False)

        # Logo in navbar
        logo = self._load_logo((36, 36))
        if logo:
            ctk.CTkLabel(navbar, image=logo, text="",
                         fg_color="transparent").pack(side="left", padx=(16, 8), pady=10)

        ctk.CTkLabel(navbar,
                     text="HCMUT Tracker Server",
                     font=("Segoe UI", 15, "bold"),
                     text_color=TEXT_MAIN,
                     fg_color="transparent").pack(side="left", pady=10)

        # Right-side action buttons
        btn_peers = ctk.CTkButton(
            navbar, text="Peers List",
            font=("Segoe UI", 11, "bold"),
            width=100, height=34, corner_radius=8,
            fg_color=BG_CARD2, hover_color=BORDER,
            text_color=TEXT_MAIN, border_width=1, border_color=BORDER,
            command=self.animate_panel.animate
        )
        btn_peers.pack(side="right", padx=12, pady=12)

        btn_files = ctk.CTkButton(
            navbar, text="Shared Files",
            font=("Segoe UI", 11, "bold"),
            width=110, height=34, corner_radius=8,
            fg_color=BG_CARD2, hover_color=BORDER,
            text_color=TEXT_MAIN, border_width=1, border_color=BORDER,
            command=lambda: self.switch_frame(self.listFilesOnSystem)
        )
        btn_files.pack(side="right", padx=0, pady=12)

        # Body layout
        body = ctk.CTkFrame(f, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=20, pady=14)

        # Server info card
        info_card = ctk.CTkFrame(body, fg_color=BG_CARD,
                                 corner_radius=12, border_width=1,
                                 border_color=BORDER)
        info_card.pack(fill="x", pady=(0, 10))

        inner = ctk.CTkFrame(info_card, fg_color="transparent")
        inner.pack(padx=20, pady=10, fill="x")

        # Pulse indicator color status
        status_lbl = ctk.CTkLabel(inner, text="ONLINE",
                                  font=("Segoe UI", 11, "bold"),
                                  text_color=ACCENT2)
        status_lbl.pack(side="left")

        addr_lbl = ctk.CTkLabel(inner,
                                text=f"  IP Address: {self.serverHost}  |  Port: {self.serverPort}",
                                font=("Segoe UI", 12),
                                text_color=TEXT_MAIN)
        addr_lbl.pack(side="left", padx=12)

        univ_lbl = ctk.CTkLabel(inner, text="HCMUT — Computer Networks",
                                font=("Segoe UI", 11),
                                text_color=TEXT_MUTED)
        univ_lbl.pack(side="right")

        # Network activity textbox
        self._section_label(body, "  NETWORK ACTIVITY MONITOR").pack(anchor="w", pady=(2, 4))
        
        self.outputStatusCenter.configure(
            fg_color=BG_CARD2, text_color=TEXT_MAIN,
            border_width=1, border_color=BORDER
        )
        self.outputStatusCenter.pack(in_=body, fill="both", expand=True)
        self.outputStatusCenter.configure(state=DISABLED)

        # Peers panel content (re-packed on animated slide-out panel)
        # Clear slide panel children except peer list box
        for w in self.animate_panel.winfo_children():
            if w is not self.outputListPeer:
                w.destroy()

        peer_header = ctk.CTkFrame(self.animate_panel, fg_color="transparent")
        peer_header.pack(fill="x", padx=12, pady=(12, 4))
        
        ctk.CTkLabel(peer_header,
                     text=" CONNECTED PEERS",
                     font=("Segoe UI", 11, "bold"),
                     text_color=ACCENT).pack(anchor="w")

        self.outputListPeer.configure(fg_color=BG_CARD2, text_color=TEXT_MAIN, border_width=1, border_color=BORDER, corner_radius=6)
        self.outputListPeer.pack(fill="both", expand=True, padx=12, pady=(4, 12))
        self.outputListPeer.configure(state=DISABLED)

        self.animate_panel.lift()
        return f

    def listFilesOnSystem(self):
        f = self.frameListFilesOnSystem
        f.configure(fg_color=BG_DARK)
        
        # Keep output file list textbox
        for w in f.winfo_children():
            if w is not self.outputFileOnSystem:
                w.destroy()

        # Nav bar
        navbar = ctk.CTkFrame(f, fg_color=BG_CARD, height=58, corner_radius=0)
        navbar.pack(fill="x", side="top")
        navbar.pack_propagate(False)

        logo = self._load_logo((36, 36))
        if logo:
            ctk.CTkLabel(navbar, image=logo, text="",
                         fg_color="transparent").pack(side="left", padx=(16, 8), pady=10)

        ctk.CTkLabel(navbar,
                     text="Registered File Registry",
                     font=("Segoe UI", 15, "bold"),
                     text_color=TEXT_MAIN,
                     fg_color="transparent").pack(side="left", pady=10)

        btn_back = ctk.CTkButton(
            navbar, text="← Dashboard",
            font=("Segoe UI", 11, "bold"),
            width=100, height=34, corner_radius=8,
            fg_color=DANGER, hover_color=DANGER_H,
            text_color="white",
            command=lambda: self.switch_frame(self.mainPage)
        )
        btn_back.pack(side="right", padx=12, pady=12)

        # Body
        body = ctk.CTkFrame(f, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=20, pady=14)

        # Left column: server metadata cards
        left = ctk.CTkFrame(body, fg_color=BG_CARD, corner_radius=12,
                            border_width=1, border_color=BORDER,
                            width=200)
        left.pack(side="left", fill="y", padx=(0, 14))
        left.pack_propagate(False)

        logo_big = self._load_logo((110, 110))
        if logo_big:
            ctk.CTkLabel(left, image=logo_big, text="").pack(pady=(20, 8))

        ctk.CTkLabel(left,
                     text="HCMUT P2P",
                     font=("Segoe UI", 12, "bold"),
                     text_color=TEXT_MAIN).pack()
        ctk.CTkLabel(left,
                     text="Network Indexer",
                     font=("Segoe UI", 10),
                     text_color=TEXT_MUTED).pack(pady=(0, 10))

        self._divider(left).pack(fill="x", padx=16, pady=4)

        # Details display
        details_frame = ctk.CTkFrame(left, fg_color="transparent")
        details_frame.pack(fill="x", padx=10, pady=10)

        ctk.CTkLabel(details_frame, text="SERVER HOST", font=("Segoe UI", 9, "bold"), text_color=TEXT_MUTED).pack(anchor="w")
        ctk.CTkLabel(details_frame, text=self.serverHost, font=("Consolas", 11), text_color=TEXT_MAIN).pack(anchor="w", pady=(0, 8))

        ctk.CTkLabel(details_frame, text="SERVER PORT", font=("Segoe UI", 9, "bold"), text_color=TEXT_MUTED).pack(anchor="w")
        ctk.CTkLabel(details_frame, text=str(self.serverPort), font=("Consolas", 11), text_color=TEXT_MAIN).pack(anchor="w")

        # Right column: files list box
        right = ctk.CTkFrame(body, fg_color=BG_CARD, corner_radius=12,
                             border_width=1, border_color=BORDER)
        right.pack(side="left", fill="both", expand=True)

        hdr = ctk.CTkFrame(right, fg_color="transparent")
        hdr.pack(fill="x", padx=16, pady=(12, 6))
        
        ctk.CTkLabel(hdr,
                     text="  ACTIVE SHARED FILES ON NETWORK",
                     font=("Segoe UI", 12, "bold"),
                     text_color=TEXT_MAIN).pack(side="left")

        self._divider(right).pack(fill="x", padx=16)

        self.outputFileOnSystem.configure(
            fg_color=BG_CARD2, text_color=TEXT_MAIN, border_width=1, border_color=BORDER, corner_radius=6
        )
        self.outputFileOnSystem.pack(in_=right, fill="both", expand=True,
                                     padx=16, pady=(8, 16))
        self.outputFileOnSystem.configure(state=DISABLED)

        return f

    # Data display methods
    def showPeers(self, typeOfStatement, informPeer):
        if typeOfStatement == "Join to LAN":
            self.outputListPeer.configure(state=NORMAL)
            self.outputListPeer.insert(ctk.END,
                f"   {informPeer[0]}:{informPeer[1]}\n\n")
            self.outputListPeer.see(ctk.END)
            self.outputListPeer.configure(state=DISABLED)

        elif typeOfStatement == "BYE":
            self.outputListPeer.configure(state=NORMAL)
            lines = self.outputListPeer.get("1.0", ctk.END).strip().split("\n")
            new_lines = [l for l in lines
                         if f"{informPeer[0]}:{informPeer[1]}" not in l]
            formatted = [l.strip() for l in new_lines if l.strip()]
            self.outputListPeer.delete("1.0", ctk.END)
            if formatted:
                self.outputListPeer.insert(ctk.END, "\n".join([f" {l}" for l in formatted]) + "\n\n")
            self.outputListPeer.see(ctk.END)
            self.outputListPeer.configure(state=DISABLED)

    def showListFileOnSystem(self, listFileShared, pieces):
        self.outputFileOnSystem.configure(state=NORMAL)
        counter = 1
        self.outputFileOnSystem.delete(1.0, ctk.END)
        for iterator in listFileShared:
            self.outputFileOnSystem.insert(
                ctk.END,
                f" {counter}.    \"{iterator.fileName}\"  —  {iterator.pieces} pieces\n"
            )
            for peer in iterator.informPeerLocal:
                self.outputFileOnSystem.insert(
                    ctk.END,
                    f"{peer[1]}:{peer[2]}\n"
                )
            self.outputFileOnSystem.insert(ctk.END, "\n")
            counter += 1
        self.outputFileOnSystem.see(ctk.END)
        self.outputFileOnSystem.configure(state=DISABLED)

    def showStatusCenter(self, typeOfStatement, peerHost, peerPort,
                          fileName, pieces):
        self.outputStatusCenter.configure(state=NORMAL)
        icons = {"Download": "⬇ [DL]", "Upload": "⬆ [UL]",
                 "Join to LAN": " [JOIN]", "BYE": " [QUIT]"}
        icon = icons.get(typeOfStatement, "•")
        
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        
        if typeOfStatement == "Download":
            msg = (f"[{timestamp}]  {icon}  Peer {peerHost}:{peerPort} requested download of"
                   f" \"{fileName}\" ({pieces} pieces)\n\n")
        elif typeOfStatement == "Upload":
            msg = (f"[{timestamp}]  {icon}  Peer {peerHost}:{peerPort} registered seeding file"
                   f" \"{fileName}\" ({pieces} pieces)\n\n")
        elif typeOfStatement == "Join to LAN":
            msg = f"[{timestamp}]  {icon}  Peer {peerHost}:{peerPort} connected to LAN\n\n"
        elif typeOfStatement == "BYE":
            msg = f"[{timestamp}]  {icon}  Peer {peerHost}:{peerPort} disconnected\n\n"
        else:
            msg = f"[{timestamp}]  {icon}  Peer {peerHost}:{peerPort} action: {typeOfStatement}\n\n"
            
        self.outputStatusCenter.insert(ctk.END, msg)
        self.outputStatusCenter.see(ctk.END)
        self.outputStatusCenter.configure(state=DISABLED)


# Entry point 
if __name__ == "__main__":
    app = SERVER_FE("localhost", 1000)
    app.mainloop()