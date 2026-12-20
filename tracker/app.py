"""Tracker process entry point."""

from threading import Thread
import socket

from tracker.config import TrackerConfig
from tracker.server import SERVER_BE
from server_fe_template import SERVER_FE


def main():
    config = TrackerConfig.from_environment()
    backend = SERVER_BE(config.host, config.port)
    Thread(target=backend.implementListenPeer, daemon=True).start()

    app = SERVER_FE(config.host, config.port)
    backend.ui = app
    app.mainloop()


if __name__ == '__main__':
    main()

