# Notes — Transport and Proxies

By Aventure Cloud

- TCP: handshake, numbered, retransmit, head-of-line blocking.
- UDP: no handshake, datagrams, late data is useless for live media.
- QUIC: on UDP, encrypted, per-stream delivery, connection migration, carries HTTP/3.
- Forward proxy hides client; reverse proxy hides server.
- Honest limit: deterministic simulation, no real sockets or packet capture.
