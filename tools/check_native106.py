"""Execute shipped IL for a recovered recorded bomb whose center is already empty."""
from check_ore48 import *
from copy import deepcopy
cells=[cell(1156042,0,0),cell(1156043,2,0),cell(1156044,1,7)]
def fire(s,rows=cells,at=N):
 return run(AUTO,store=s,top=deepcopy(page),now=at,inventory={1026:51,1028:676,1029:616},extra={'MineData':{'GridList':rows,'Depth':100}})
a,s=fire(S());nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n0\n1156042\n1029\n'
a,s=fire(s);assert len(reqs(a))==1 and reqs(a)[0][1]['GridId']==1156042 and reqs(a)[0][1]['ToolId']==1029
for n in range(1,10):
 a,s=fire(s,at=N+n);assert not reqs(a) and s[K('ore_nonce49')]==nonce
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':1156042,'Index':0})
a,s=fire(s,[cell(1156042,0,0),cell(1156043,0,0),cell(1156044,0,0)],at=N+10)
assert not reqs(a) and s[K('ore_nonce49')]!=nonce
print('Native106 PASS: empty-center recorded bomb sent once, nine in-flight polls cannot duplicate, matching grid/index ACK accepted with unchanged center and changed neighbouring cells, stale mailbox cannot replay.')
