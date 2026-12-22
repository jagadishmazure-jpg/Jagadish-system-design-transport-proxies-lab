import sys; sys.path.insert(0,"src")
from transport_proxies.core import *
checks=[]
def check(name,cond): checks.append((name,bool(cond))); print(("PASS" if cond else "FAIL"),name)
check("tcp retransmits lost",simulate_tcp([1,2,3],[2])["retransmitted"]==[2])
check("tcp head-of-line waits",simulate_tcp([1,2,3],[2])["waiting"]==[2,3])
check("udp drops without retransmit",simulate_udp([1,2,3],[2])["delivered"]==[1,3])
check("quic isolates other stream",simulate_quic({"a":[1,2],"b":[1,2]},{("a",1)})["b"]["waiting"]==[])
check("forward proxy hides client",forward_proxy("10.0.0.5","203.0.113.9","https://x.example")["seen_by_server"]=="203.0.113.9")
check("forward proxy rejects blocked site (bypass attempt)",forward_proxy("10.0.0.5","203.0.113.9","https://evil.example",allowed=["https://shop.example"])["allowed"] is False)
check("reverse proxy serves cache",reverse_proxy("/a",["s1"],cache={"/a":"A"})["served_from"]=="cache")

try:
    handshake_steps("bogus"); check("unknown protocol rejected",False)
except ValueError:
    check("unknown protocol rejected",True)
failed=[n for n,ok in checks if not ok]
print(f"Gate: {len(checks)-len(failed)}/{len(checks)} passed")
sys.exit(1 if failed else 0)
