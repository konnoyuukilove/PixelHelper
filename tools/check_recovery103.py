"""Execute the generated native IL: idle freshness, stale plan rejection and ACK barriers."""
from check_ore48 import *
# A map which never changes must still get a live nonce after five seconds.
a,s=tick(grids=[cell(1),cell(2)])
old=s[K('ore_nonce49')]
a,s=tick(s,[cell(1),cell(2)],now=N+4)
assert s[K('ore_nonce49')]==old
# Observer publication changes only after the five second heartbeat.
a,s=tick(s,[cell(1),cell(2)],now=N+5)
assert s[K('ore_nonce49')]!=old
fresh=s[K('ore_nonce49')]
s[PATH+'mine-plan.txt']=old+'\n0\n1\n1026\n'
a,s=tick(s,[cell(1),cell(2)],now=N+5)
assert not reqs(a), 'heartbeat invalidates stale mailbox'
s[PATH+'mine-plan.txt']=fresh+'\n0\n1\n1026\n'
a,s=tick(s,[cell(1),cell(2)],now=N+5)
assert len(reqs(a))==1
# Heartbeat may never change the nonce while a tool is outstanding.
a,s=tick(s,[cell(1),cell(2)],now=N+11)
assert not reqs(a) and s[K('ore_nonce49')]==fresh
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':1,'Index':0})
a,s=tick(s,[cell(1,0),cell(2)],now=N+12)
assert not reqs(a) and s[K('ore_nonce49')]!=fresh
s[PATH+'mine-plan.txt']=s[K('ore_nonce49')]+'\n1\n2\n1026\n'
a,s=tick(s,[cell(1,0),cell(2)],now=N+12)
assert len(reqs(a))==1 and reqs(a)[0][1]['GridId']==2
print('Recovery103 PASS: five-second idle heartbeat; stale mailbox rejected; no nonce changes or duplicate tools in flight; exact ACK then next recorded target.')
