"""Default settings for the shared peer application."""

from dataclasses import dataclass
import os
import socket


@dataclass(frozen=True)
class PeerConfig:
    peer_host: str = socket.gethostbyname(socket.gethostname())
    peer_port: int = 1001
    tracker_host: str = "127.0.0.1"
    tracker_port: int = 1000
    piece_size: int = 512 * 1024
    quit_key: str = "q"

    @classmethod
    def from_environment(cls):
        return cls(
            peer_host=os.getenv("P2P_PEER_HOST", socket.gethostbyname(socket.gethostname())),
            peer_port=int(os.getenv("P2P_PEER_PORT", "1001")),
            tracker_host=os.getenv("P2P_TRACKER_HOST", "127.0.0.1"),
            tracker_port=int(os.getenv("P2P_TRACKER_PORT", "1000")),
            piece_size=int(os.getenv("P2P_PIECE_SIZE", str(512 * 1024))),
            quit_key=os.getenv("P2P_QUIT_KEY", "q"),
        )
