import os
from dataclasses import replace
from app import launch_peer
from config import PeerConfig

if __name__ == '__main__':
    config = replace(PeerConfig.from_environment(), peer_port=int(os.getenv('P2P_PEER_PORT', '1003')))
    launch_peer(config, 'PEER CLIENT 3')
