# System Design Transport and Proxies Lab

By Aventure Cloud

Deterministic, offline, standard-library-only Python simulations of TCP retransmission and head-of-line blocking, UDP loss, QUIC per-stream isolation, and forward/reverse proxy hiding, for fictional NorthHarvest Retail Group scenarios.

## Run

```bash
python3 demo.py
python3 eval_gate.py
~/.local/bin/uv run --with pytest python -m pytest -q
```

## Verified results

- Tests: 19 passed.
- Demo output includes `TCP lost packet 2: {'delivered': [1, 2, 3, 4], 'retransmitted': [2], 'waiting': [2, 3, 4], 'order_preserved': True}` and `UDP lost packet 2: {'delivered': [1, 3, 4], 'dropped': [2], 'retransmitted': []}`.
- Evaluation gate: 8/8 passed, including forward-proxy bypass rejection and unknown-protocol rejection.

## Honest limits

Simulation only: no real sockets, packet capture, TLS, or cloud resources. QUIC behaviour is modelled at stream level, not wire level. Local only; nothing deployed.
