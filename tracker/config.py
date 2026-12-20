"""Default tracker settings."""

from dataclasses import dataclass
import os
import socket


@dataclass(frozen=True)
class TrackerConfig:
    host: str = socket.gethostbyname(socket.gethostname())
    port: int = 1000

    @classmethod
    def from_environment(cls):
        return cls(
            host=os.getenv('P2P_TRACKER_BIND_HOST', socket.gethostbyname(socket.gethostname())),
            port=int(os.getenv('P2P_TRACKER_PORT', '1000')),
        )
