from app import launch_peer
from config import PeerConfig

if __name__ == '__main__':
    launch_peer(PeerConfig.from_environment(), 'PEER CLIENT 1')
