from check_daily import *
from check_daily import _baseline32
N=1728000000
def codes(actions):return [int(n.rsplit('_',1)[1]) for n,_ in actions if n.rsplit('_',1)[-1].isdigit()]
def task(ident=1,status=0,reward=40011,left=14400):return {'Id':ident,'TaskId':ident,'Status':status,'LeftSec':left,'reward':reward}
def world(tasks,count):
 return {'DispatchData':{0x4003af3:{'TavernTaskList':tasks,'LeftTaskNum':count}},'DispatchTasksMainConfig':{t['TaskId']:{0x040002df:[t['reward'],1],0x040002db:[1],'heroes':[1],'condition':True} for t in tasks}}
OVERVIEW={'type':0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='DispatchWindow')}
def S(**kw):
 s=dict(BASE);s[K('dispatch_due30')]='0';s[K('service_turn')]='3';s.update({K('dispatch32_enabled'):'1',K('dispatch_at'):str(N),K('pending'):'',K('sent'):str(N),K('last_action'):'unrelated main lane'})
 s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s,tasks,count=14,now=N,diamonds=100,top=OVERVIEW,mask=ON):return run(mask,store=s,extra=world(tasks,count),top=top,now=now,diamonds=diamonds)
def event(s,n,tasks,count=14,now=N,reply=None):
 rv=next(m.row.Rva for t in _baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
 _,s=run(ON,rv=rv,store=s,extra=world(tasks,count),reply=reply,now=now,post_dispatch32=True)
 return s
# A completed scroll is claimed at reserve once the serial dispatcher owns the scheduler.
s=S();a,s=tick(s,[task(7,2)],count=2);assert codes(a)==[35813]
assert s[K('pending')]=='' and s[K('last_action')]=='unrelated main lane'
assert s[K('dispatch32_pending')]=='dispatch_claim' and s[K('dispatch32_expect_id')]=='7'
s=event(s,35812,[],count=2,reply={'TaskIdList':[8]});a,s=tick(s,[],count=2);assert not codes(a) and s[K('dispatch32_pending')]=='dispatch_claim'
s=event(s,35812,[],count=2,reply={'TaskIdList':[7]});a,s=tick(s,[],count=2);assert not codes(a) and s[K('dispatch32_pending')]==''
assert s[K('pending')]==''
# Whole send -> speed -> claim chain has no intervening query or timer delay.
s=S();a,s=tick(s,[task()]);assert codes(a)==[35804]
assert s[K('dispatch32_quota_before')]=='14'
s=event(s,35805,[task()]);a,s=tick(s,[task()]);assert not codes(a)
s=event(s,35810,[task(status=1)]);a,s=tick(s,[task(status=1)]);assert not codes(a) # quota has not changed
s=event(s,35815,[task(status=1)],count=13);a,s=tick(s,[task(status=1)],count=13);assert codes(a)==[35814]
s=event(s,35815,[task(status=1)],count=13);a,s=tick(s,[task(status=1)],count=13);assert not codes(a) and s[K('dispatch32_ack')]=='0' # quota push is not a speed ACK
s=event(s,35810,[task(status=2)],count=13);a,s=tick(s,[task(status=2)],count=13);assert codes(a)==[35813] and '回包' in s[K('log_req')]
s=event(s,35812,[],count=13,reply={'TaskIdList':[1]});a,s=tick(s,[],count=13);assert not codes(a) and s[K('dispatch32_pending')]==''
# Reverse arrival order also joins correctly; no duplicate command from empty ACKs.
s=S();a,s=tick(s,[task()]);s=event(s,35815,[task()],count=13);s=event(s,35810,[task(status=1)],count=13)
a,s=tick(s,[task(status=1)],count=13);assert not codes(a)
s=event(s,35805,[task(status=1)],count=13);a,s=tick(s,[task(status=1)],count=13);assert codes(a)==[35814]
# Exact configurable reserve, affordability and manual dialog ownership remain.
s=S();s['/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/reserve2']=''
a,s=tick(s,[task()],count=3);assert codes(a)==[35804]
s=event(s,35805,[task(status=1)],count=2);a,s=tick(s,[task(status=1)],count=2);assert not codes(a) and s[K('dispatch32_pending')]==''
assert not codes(tick(S(),[task(status=1)],diamonds=0)[0])
assert not codes(tick(S(),[task()],mask=ON|131072)[0])
for name in ['DispatchTeamWindow','DispatchDetailWindow']:
 top={'type':0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)}
 assert not codes(tick(S(),[task()],top=top)[0])
# A reroll uses a fresh query once; ordinary operations consume their native pushes.
s=S();a,s=tick(s,[task(reward=1001)]);assert codes(a)==[35808]
s=event(s,35809,[task(reward=1001)]);a,s=tick(s,[task(reward=1001)]);assert codes(a)==[35802]
s=event(s,35803,[task()]);a,s=tick(s,[task()]);assert codes(a)==[35804]
# Missing task/quota push: one reconciliation query after 2s, never immediate resend.
s=S();a,s=tick(s,[task()]);s=event(s,35805,[task()]);assert not codes(tick(dict(s),[task()],now=N+1)[0])
a,s=tick(s,[task()],now=N+2);assert codes(a)==[35802]
# A genuine request timeout is isolated from the other lane and backs off.
s=S(dispatch32_pending='dispatch_send',dispatch32_sent=N-16,dispatch32_expect_id=1,serial_family47='dispatch_data',serial_lane47=3,serial_started47=N)
a,s=tick(s,[task()]);assert not codes(a) and s[K('pending')]=='' and s[K('dispatch32_pending')]=='' and int(s[K('dispatch_due30')])==N+60,(a,{k:v for k,v in s.items() if any(w in k for w in ['pending','dispatch_due','serial','stage','service_turn'])})
assert not s.get(K('active30')) and int(s.get(K('retry30_god'),'0'))==0
# Background query/mutation handlers select quiet code for the lane's owned RPC.
s=S(dispatch32_pending='dispatch_data');rv=0x5cab3
_,s=run(ON,rv=rv,store=s);assert s[K('reply_bg')]=='1' and s[K('pending')]==''
print('V32 dispatch generated IL passed: overview active, isolated pending context, push/ack in both orders, same-time send-speed-claim with no per-mutation queries, exact reserve, cost/manual guards, one reroll query, missing-push reconcile, timeout isolation and quiet response ownership.')

# Manual navigation cancels an owned query so a late automatic result cannot
# override the explicit open; mutations retain their correlation context.
s=S(dispatch32_pending='dispatch_data');_,s=run(ON,rv=0x44ce7,store=s)
assert s[K('dispatch32_pending')]=='' and s[K('dispatch_manual')]=='1'
_,s=run(ON,rv=0x5cab3,store=s);assert s[K('reply_bg')]=='0'
s=S(dispatch32_pending='dispatch_speed');_,s=run(ON,rv=0x44ce7,store=s);assert s[K('dispatch32_pending')]=='dispatch_speed'
print('V32 manual dispatch query ownership cancellation and mutation preservation passed.')

# A native send exception inside a context swap must not strand the other RPC
# or leave the lane permanently locked; reconcile later with a fresh query.
s=S();a,s=run(ON,store=s,extra=world([task()],14),top=OVERVIEW,full_prefix=True,fail_dispatch32=True)
assert not codes(a) and s[K('pending')]=='' and s[K('last_action')]=='unrelated main lane'
assert s[K('dispatch32_running')]=='0' and s[K('dispatch32_pending')]=='' and int(s[K('dispatch_due30')])==N+60
print('V32 injected native-send exception restored the unrelated RPC and released the dispatch lane for later fresh reconciliation.')

# Known first overview snapshot/open reply activates independently of service turn.
s=S(pending='god_fight',dispatch32_enabled=0,service_turn=0,active30='god',lane30=0,focus_until30=N+180)
a,s=tick(s,[task(9,2)],count=2);assert not codes(a) and s[K('pending')]=='god_fight'
s=S(dispatch32_enabled=0);s=event(s,35803,[task(9,2)],count=2);assert s[K('dispatch32_enabled')]=='1'
a,s=tick(s,[task(9,2)],count=2);assert codes(a)==[35813]
print('First overview snapshot/open response activates dispatch without waiting for the shared service turn or interrupting another daily batch.')
