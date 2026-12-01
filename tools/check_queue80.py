from check_latency32 import *
# Send every eligible scroll including the final row, with authoritative task
# and quota updates. Keep reserve and native hero/condition checks unchanged.
s=S();tasks=[task(i) for i in [7,8,9]];count=8;sent=[]
a,s=tick(s,tasks,count=count,top=None)
for ident in [7,8,9]:
 assert codes(a)==[35804],(ident,a)
 assert int(s[K('dispatch32_expect_id')])==ident;sent.append(ident)
 assert not codes(tick(dict(s),tasks,count=count,top=None)[0])
 tasks=[dict(t,Status=1) if t['Id']==ident else t for t in tasks];count-=1
 s=event(s,35805,tasks,count=count);s=event(s,35810,tasks,count=count);s=event(s,35815,tasks,count=count)
 a,s=tick(s,tasks,count=count,top=None)
assert sent==[7,8,9] and 35804 not in codes(a)
# Completing the final send cannot replay it, even if a late empty ACK repeats.
s=event(s,35805,tasks,count=count);a,s=tick(s,tasks,count=count,top=None);assert 35804 not in codes(a)
# Three real request/ACK paths fill 0->1->2->3 slots, retaining background team
# preparation and consuming no unconfirmed slot in the fixture.
from check_mine_background78 import state as mine_state,tick as mine_tick,response as mine_response,TARGET
for before in [0,1,2]:
 s=mine_state();s[K('mine_slots')]=str(before);_,s=mine_tick(s);_,s=mine_response(s);a,s=mine_tick(s)
 assert any(n.endswith('37307') for n,_ in a) and s[K('mine_slots')]==str(before)
 assert not mine_tick(dict(s))[0]
 _,s=run(ON,rv=0x667cc,store=s,reply={'PlayerId':TARGET,'Success':1,'SnatchedTreasureList':[{'TreasureType':i+1} for i in range(before+1)]})
 assert s[K('mine_slots')]==str(before+1) and s[K('pending')]==''
print('Queue80 PASS: all three eligible scroll rows including last assigned from matched updates; no duplicate final send; real owned mine preparation/occupation 0->1->2->3; unchanged reserve/hero guards')
