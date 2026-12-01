"""Execute the shipped IL with native-model fixtures; never contact the game."""
from check_daily import *
from copy import deepcopy
N=1728000000
PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
oldK=K
def K(n):return 'egskip102_'+n if '102' in n else oldK(n)
def state(lane=4,**values):
 s=dict(BASE);s[K('service_turn')]=str(lane);s[K('summon_day')]=s[K('day')]
 for k,v in values.items():
  s[K(k)]=str(v)
  if k in {'budget_day102','budget_used102','budget_calls102'}:s[K(k)+' ; 42']=str(v)
 return s
def codes(actions):return [int(n.rsplit('_',1)[1]) for n,_ in actions if n.rsplit('_',1)[-1].isdigit()]
def persisted(s,key,role=42):return s.get(K(key)+' ; '+str(role),s.get(K(key),'0'))

# A valid single draw may return no assembled heroes. It must ACK once only.
for heroes in (None,[],[101]):
 s=state(0,pending='summon_daily',summon_attempt=1,summon_count=0,summon_uncertain102=1)
 _,s=run(ON,rv=0x6c69c,store=s,reply={'CompletedHeroList':heroes,'SummonType':0})
 assert s[K('pending')]=='' and persisted(s,'summon_count')=='1' and persisted(s,'summon_uncertain102')=='0',s
 _,s=run(ON,rv=0x6c69c,store=s,reply={'CompletedHeroList':heroes,'SummonType':0})
 assert persisted(s,'summon_count')=='1'
s=state(0,pending='summon_daily',summon_attempt=1,summon_count=0,summon_uncertain102=1)
_,s=run(ON,rv=0x6c69c,store=s,reply={'CompletedHeroList':[],'SummonType':1})
assert s[K('pending')]=='summon_daily' and persisted(s,'summon_count')=='0'

# Fresh queries reconcile a lost result from actual free-state/ticket changes.
for free,tickets,confirmed in [(0,8,False),(2,8,True),(0,7,True)]:
 s=state(0,pending='summon_data',summon_attempt=1,summon_count=0,summon_uncertain102=1,summon_before_type102=0,summon_before_ticket102=8)
 _,s=run(ON,rv=0x6c5f8,store=s,reply={'SingleSummonType':free},inventory={40011:tickets})
 assert persisted(s,'summon_count')==str(int(confirmed)),(free,tickets,s)
 assert persisted(s,'summon_uncertain102')==str(int(not confirmed))
s=state(0,adventure_phase=15,summon_ready=N,summon_uncertain102=1,summon_attempt=1)
a,s=run(ON,store=s,extra={'SummonData':{'SingleSummonType':0}},now=N)
assert 33503 not in codes(a),'uncertain request must never be resent'
s=state(0,adventure_phase=15,summon_ready=N)
a,s=run(ON,store=s,extra={'SummonData':{'SingleSummonType':0}},now=N)
assert 33503 in codes(a) and persisted(s,'summon_attempt')=='1' and persisted(s,'summon_uncertain102')=='1'

# Failed pass category advances, with independent increasing retry deadlines.
for failures,delay in [(0,60),(1,300),(2,900),(3,1800)]:
 s=state(4,phase=6,category=2,pass_fail102_2=failures)
 a,s=run(ON,store=s,now=N)
 assert 36802 in codes(a)
 s[K('sent')]=str(N-16)
 a,s=run(ON,store=s,now=N)
 assert s[K('category')]=='3' and s[K('phase')]=='6',s
 assert int(s[K('pass_due102_2')])==N+delay
s=state(4,phase=6,category=2,pass_due102_2=N+300)
a,s=run(ON,store=s,now=N)
assert 36802 not in codes(a) and s[K('category')]=='3'
s=state(4,phase=6,category=1)
a,s=run(ON,store=s,now=N)
assert any(n.endswith('_36802') and x['Type']==101 for n,x in a)

# An unachieved task is idle, not permanently day-complete or ready to claim.
tasks={0x4003fe2:[{'state':0,'id':9}],0x4003fe4:[],0x4003fe9:[],0x4003fe8:[]}
s=state(4,phase=3)
a,s=run(ON,store=s,extra={'TaskData':tasks},now=N)
assert int(s[K('retry30_tasks')])==N+300 and int(persisted(s,'done30_tasks'))<=N
tasks[0x4003fe2][0]['state']=1
s=state(4,phase=3)
a,s=run(ON,store=s,extra={'TaskData':tasks},now=N)
assert 32003 in codes(a),'a new ready task must still be claimable'

# Five-minute windows around each fertilizer's full duration, quantity one.
def farm(left):return {0x4003b63:{'IsMyFarm':True,0x4003b59:[{'FarmlandId':7,'FarmlandState':3,'LeftSec':left,'PlantId':111,'TotalSec':7200}]},0x4003b71:[],0x4003b75:{0x04000569:900,0x0400056a:901,0x0400056c:902}}
for left in (0,1799,1800,2100,2101,3599,3600,3900,3901,8567):
 for small in (0,10):
  s=state(1,worker_at=0,worker_phase=1,farm_ready=N,farm20_due=N+600)
  a,s=run(ON,store=s,extra={'FarmData':farm(left)},inventory={900:small,901:99},now=N)
  doses=[v for n,v in a if n.endswith('_38406')]
  expected=900 if small and 1800<=left<=2100 else 901 if 3600<=left<=3900 else None
  assert (len(doses)==1 and doses[0]['FertilizerId']==expected and doses[0]['FertilizerNum']==1) if expected else not doses,(left,small,a)

# A budget blocks paid operations but preserves completed-task claims.
def world(tasks):return {'DispatchData':{0x4003af3:{'TavernTaskList':tasks,'LeftTaskNum':14}},'DispatchTasksMainConfig':{t['TaskId']:{0x040002df:[40011,1],0x040002db:[1],'heroes':[1],'condition':True} for t in tasks}}
def dt(ident,status):return {'Id':ident,'TaskId':ident,'Status':status,'LeftSec':14400,'reward':40011}
for used,limit,allowed in [(0,100,True),(100,100,False),(100,0,True)]:
 s=state(3,dispatch_due30=0,dispatch_at=N,budget_day102=480001,budget_used102=used)
 s[PATH+'dispatch-budget102.txt']=str(limit)
 a,s=run(ON,store=s,extra=world([dt(7,1)]),now=N)
 assert (35814 in codes(a))==allowed,(used,limit,a)
 if allowed:assert int(persisted(s,'budget_used102'))>used
s=state(3,dispatch_due30=0,dispatch_at=N,budget_day102=480001,budget_used102=100)
s[PATH+'dispatch-budget102.txt']='100'
a,s=run(ON,store=s,extra=world([dt(7,2)]),now=N)
assert 35813 in codes(a),'budget must never block reward collection'
print('PASS repairs102: empty-hero ACK, duplicate/ten-draw isolation, lost-result reconciliation, no uncertain resend, durable send reservation, per-category backoff/advance, reward idle/rearm, fertilizer windows and paid-only dispatch budget')
