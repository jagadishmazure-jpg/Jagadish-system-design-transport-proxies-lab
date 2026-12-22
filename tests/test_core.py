import pytest
from transport_proxies.core import *
def test_tcp_no_loss(): assert simulate_tcp([1,2,3],[])["delivered"]==[1,2,3]
def test_tcp_retransmit(): assert simulate_tcp([1,2,3],[2])["retransmitted"]==[2]
def test_tcp_hol_waiting(): assert simulate_tcp([1,2,3,4],[2])["waiting"]==[2,3,4]
def test_tcp_order(): assert simulate_tcp([1,2,3],[1])["delivered"]==[1,2,3]
def test_tcp_empty(): assert simulate_tcp([],[])["delivered"]==[]
def test_udp_drop(): assert simulate_udp([1,2,3],[2])["delivered"]==[1,3]
def test_udp_no_retransmit(): assert simulate_udp([1,2],[1])["retransmitted"]==[]
def test_udp_all_lost(): assert simulate_udp([1,2],[1,2])["delivered"]==[]
def test_quic_isolates_stream():
    r=simulate_quic({"a":[1,2,3],"b":[1,2,3]},{("a",2)})
    assert r["b"]["delivered_now"]==[1,2,3] and r["a"]["waiting"]==[2,3]
def test_quic_no_loss():
    r=simulate_quic({"a":[1,2]},set()); assert r["a"]["waiting"]==[]
def test_rtt(): assert rtt_estimate([10,20,30])==20.0
def test_rtt_empty():
    with pytest.raises(ValueError): rtt_estimate([])
def test_handshakes():
    assert handshake_steps("tcp")==["SYN","SYN-ACK","ACK"]
    assert handshake_steps("udp")==[]
    assert "QUIC" in handshake_steps("quic")[0]
def test_handshake_bad():
    with pytest.raises(ValueError): handshake_steps("sctp-unknown")
def test_forward_hides_client():
    r=forward_proxy("10.0.0.5","203.0.113.9","https://shop.example")
    assert r["seen_by_server"]=="203.0.113.9" and r["hidden"]=="10.0.0.5"
def test_forward_blocked():
    r=forward_proxy("10.0.0.5","203.0.113.9","https://blocked.example",allowed=["https://shop.example"])
    assert r["allowed"] is False
def test_reverse_cache():
    r=reverse_proxy("/logo.png",["srv1","srv2"],cache={"/logo.png":"IMG"})
    assert r["served_from"]=="cache" and r["backend"] is None
def test_reverse_hides_backend():
    r=reverse_proxy("/checkout",["srv1","srv2"]); assert r["hidden_from_client"] is True
def test_choose():
    assert choose_transport("live video")=="UDP"
    assert choose_transport("checkout")=="TCP"
    assert choose_transport("web page http3")=="QUIC"
