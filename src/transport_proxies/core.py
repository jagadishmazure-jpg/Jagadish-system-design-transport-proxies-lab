"""Deterministic simulations. No sockets, no cloud, stdlib only."""
def simulate_tcp(packets, lost):
    """Numbered packets; lost ones retransmitted; later data waits (head-of-line)."""
    if not packets: return {"delivered":[],"retransmitted":[],"waiting":[]}
    lost=set(lost); delivered=[]; waiting=[]
    for p in packets:
        if p in lost:
            waiting.append(p)  # blocks everything after until resent
        elif waiting:
            waiting.append(p)
        else:
            delivered.append(p)
    retransmitted=[p for p in packets if p in lost]
    # after retransmit, waiting delivered in order
    return {"delivered":delivered+waiting,"retransmitted":retransmitted,"waiting":waiting,"order_preserved":True}
def simulate_udp(packets, lost):
    lost=set(lost)
    return {"delivered":[p for p in packets if p not in lost],"dropped":[p for p in packets if p in lost],"retransmitted":[]}
def simulate_quic(streams, lost):
    """streams: dict name->[packets]; lost: set of (stream,packet). Only that stream waits."""
    out={}
    for name,pkts in streams.items():
        waiting=[]; delivered=[]
        for p in pkts:
            if (name,p) in lost or waiting:
                waiting.append(p)
            else:
                delivered.append(p)
        out[name]={"delivered_now":delivered,"waiting":waiting}
    return out
def rtt_estimate(samples):
    if not samples: raise ValueError("no samples")
    return round(sum(samples)/len(samples),2)
def handshake_steps(protocol):
    p=protocol.lower()
    if p=="tcp": return ["SYN","SYN-ACK","ACK"]
    if p=="udp": return []
    if p=="quic": return ["QUIC Initial (TLS inside)"]
    raise ValueError(protocol)
def forward_proxy(client_ip, proxy_ip, url, allowed=None):
    if allowed is not None and not any(url.startswith(a) for a in allowed):
        return {"allowed":False,"seen_by_server":None,"reason":"blocked by office policy"}
    return {"allowed":True,"seen_by_server":proxy_ip,"hidden":client_ip,"url":url}
def reverse_proxy(request_path, backends, cache=None):
    cache=cache or {}
    if request_path in cache:
        return {"served_from":"cache","backend":None,"body":cache[request_path],"hidden":backends}
    backend=backends[abs(hash(request_path))%len(backends)] if False else backends[len(request_path)%len(backends)]
    return {"served_from":"backend","backend":backend,"hidden_from_client":True,"tls_terminated_at_proxy":True}
def choose_transport(need):
    table={"checkout":"TCP","file download":"TCP","live video":"UDP","online game":"UDP","dns lookup":"UDP","web page http3":"QUIC"}
    return table.get(need.lower(),"TCP")
