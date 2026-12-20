# P2P File Sharing

## Run

Start the tracker with `python TRACKER.py`. Start peers with `python client/peer1.py`, `python client/peer2.py`, or `python client/peer3.py` (default peer ports 1001, 1002, and 1003).

Environment settings: `P2P_PEER_HOST`, `P2P_PEER_PORT`, `P2P_TRACKER_HOST`, `P2P_TRACKER_PORT`, `P2P_PIECE_SIZE`, and `P2P_QUIT_KEY`. Tracker bind host can be set with `P2P_TRACKER_BIND_HOST`.

## Phase 1 — Python Architecture Refactoring

**Status:** In progress

### Completed so far

- Replaced duplicate peer entry-point implementations with wrappers that launch one shared GUI.
- Added centralized peer configuration in `client/config.py`.
- Split the peer GUI into `client/gui/peer_window.py`.
- Moved peer backend behavior to `client/services/peer_backend.py` and added GUI callbacks for completion updates.
- Added the tracker package entry point/config and retained `TRACKER.py` as a compatibility launcher.

### Still required to match the planned architecture

- Split the peer backend into `tracker_client.py`, `peer_server.py`, and `file_transfer.py`.
- Split Tracker state into `peer_registry.py` and `file_catalog.py`; the socket protocol/server is still combined in `tracker/server.py`.
- Separate Tracker GUI callbacks from backend service logic and marshal UI updates to Tk's event loop.
- Standardize network/file exceptions and structured logging.
- Add unit tests.

The current code is a migration in progress; the planned module boundaries above are not all implemented yet.
