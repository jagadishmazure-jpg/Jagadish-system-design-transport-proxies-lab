import sys; sys.path.insert(0,"src")
from transport_proxies.core import simulate_tcp,simulate_udp,simulate_quic,forward_proxy,reverse_proxy
print("TCP lost packet 2:",simulate_tcp([1,2,3,4],[2]))
print("UDP lost packet 2:",simulate_udp([1,2,3,4],[2]))
print("QUIC stream a lost 2:",simulate_quic({"a":[1,2,3],"b":[1,2,3]},{("a",2)}))
print("Forward proxy:",forward_proxy("10.0.0.5","203.0.113.9","https://shop.example"))
print("Reverse proxy cache:",reverse_proxy("/logo.png",["srv1","srv2"],cache={"/logo.png":"IMG"}))
