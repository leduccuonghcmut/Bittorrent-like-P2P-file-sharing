"""Application entry point shared by all peer instances."""

from threading import Thread

if __package__:
    from .config import PeerConfig
    from .gui import peer_window
    from .services.peer_backend import PEER_BE
else:
    from config import PeerConfig
    from gui import peer_window
    from services.peer_backend import PEER_BE


def launch_peer(config=None, display_name="PEER CLIENT"):
    config = config or PeerConfig.from_environment()
    backend = PEER_BE(config.peer_host, config.peer_port, quit_key=config.quit_key)
    backend.serverHost = config.tracker_host
    backend.serverPort = config.tracker_port
    backend.subFileSize = config.piece_size
    peer_window.PEER_BEObject = backend

    Thread(target=backend.listenServerOrPeers, daemon=True).start()
    Thread(target=backend.listenForQuitKey, daemon=True).start()

    app = peer_window.PEER_FE(config.peer_host, config.peer_port, display_name)
    backend.on_upload = lambda name: app.after(0, lambda: app.showFileUploaded(name))
    backend.on_download = lambda name: app.after(0, lambda: app.showFileDownloaded(name))
    backend.on_error = lambda message: app.after(
        0, lambda: peer_window.messagebox.showerror("Error", message)
    )
    app.mainloop()
