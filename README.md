# BitTorrent-Like P2P File Sharing System

A peer-to-peer (P2P) file sharing application inspired by BitTorrent, developed using Python and TCP socket programming.

The project explores peer discovery, direct peer-to-peer communication, concurrent connections, and chunk-based file transfer.

## Current Implementation

The current version provides the following functionalities:

- **Tracker Server:** Maintains peer registration and shared-file information.
- **Peer Discovery:** Allows peers to register with the Tracker and discover available peers.
- **File Sharing:** Supports direct file transfers between peers over TCP.
- **Chunk-Based Transfer:** Transfers files in smaller chunks.
- **Multithreading:** Handles concurrent network operations.
- **GUI:** Provides interfaces for peer and tracker interactions.

## Architecture

The system follows a Tracker-based P2P architecture:

```text
             Tracker Server
                   |
          Peer Registration
          & Peer Discovery
                   |
        +----------+----------+
        |          |          |
      Peer 1     Peer 2     Peer 3
        |          |          |
        +---- Direct TCP -----+
             File Transfer
```

## Future Improvements

The project is currently undergoing architectural and technical improvements.

- [ ] **Python Refactoring:** Consolidate Peer Clients and separate GUI from backend logic.
- [ ] **Network Protocol:** Implement reliable TCP message framing and a language-independent protocol.
- [ ] **Modern C++ Engine:** Develop a C++ networking and file transfer core.
- [ ] **Cross-Language Integration:** Integrate Python and C++ through IPC.
- [ ] **File Integrity:** Implement SHA-256 verification.
- [ ] **Parallel Download:** Support concurrent chunk downloading.
- [ ] **Reliability:** Improve error handling, timeout, and reconnection mechanisms.
- [ ] **Testing:** Add unit tests and integration tests.
- [ ] **Performance:** Benchmark and optimize file transfer performance.

## Project Direction

The long-term goal is to evolve this project into a modular, multi-language P2P file sharing system using **Python and Modern C++**, with an emphasis on networking, concurrency, software architecture, and system reliability.

---

*This project is continuously evolving. New features and architectural improvements will be documented here as development progresses.*
