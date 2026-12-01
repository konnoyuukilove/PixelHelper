from check_daily import *
import check_daily as d
from copy import deepcopy
N=1728000000;D=N+3600
codes=lambda a:[int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def rv(n):return next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
def S(**kw):
 s=dict(BASE);s[K('reset30')+' ; 42']=str(D)
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def tick(s,now=N,**kw):
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+1000)
 return run(ON,store=s,now=now,**kw)
def ack(s,n,data,now=N):return run(ON,rv=rv(n),store=s,now=now,reply=data)[1]
s=S(service_turn=4,phase=3)
task={0x4003fe2:[{'state':1,'id':1},{'state':1,'id':2}],0x4003fe4:[{'state':1,'id':3}],0x4003fe9:[{'state':1,'id':4}],0x4003fe8:[{'BoxState':2},{'BoxState':1},{'BoxState':1}]};seen=[]
for step in range(20):
 s[K('service_turn')]='4';a,s=tick(s,now=N+step,extra={'TaskData':deepcopy(task)});cs=codes(a)
 if not cs:break
 n=cs[0];seen.append(n)
 if n==32001:s=ack(s,32002,{},N+step)
 elif n in [32003,32005,32007]:
  ident=a[0][1][{32003:0x06000b6b,32005:0x06000b75,32007:0x06000b83}[n]];field={32003:0x4003fe2,32005:0x4003fe4,32007:0x4003fe9}[n]
  next(x for x in task[field] if x['id']==ident)['state']=2;s=ack(s,n+1,{'id':ident},N+step)
 elif n==32013:
  ident=a[0][1]['BoxId'];task[0x4003fe8][ident-1]['BoxState']=2;s=ack(s,32014,{'BoxId':ident},N+step)
 else:break
assert seen[:12]==[32003,32001,32003,32001,32005,32001,32007,32001,32013,32001,32013,32001],seen
s=S(pending='task_box82',phase=2,expect_id=3);assert ack(s,32014,{'BoxId':2})[K('pending')]=='task_box82'
s=S(pending='mine_detail');s[K('done30_tasks')+' ; 42']=str(D)
s=ack(s,32015,{'ExsitDailyTaskAward':False,'ExsitWeeklyTaskAward':True,'ExsitMainTaskAward':False});assert s[K('done30_tasks')+' ; 42']=='0' and s[K('pending')]=='mine_detail'
s=S(service_turn=4,phase=3);model={0x4003fe2:[{'state':1,'id':91},{'state':1,'id':92}]}
a,s=tick(s,extra={'TaskData':model});s=ack(s,32004,{'id':91});a,s=tick(s,extra={'TaskData':model});assert codes(a)==[32001];s=ack(s,32002,{})
a,s=tick(s,now=N+1,extra={'TaskData':model});assert codes(a)==[32003] and a[0][1][0x06000b6b]==92
print('tasks continuous daily/week/main/boxes, wrong ACK and no-progress yield PASS',flush=True)
# Receive pass precedes sends across the whole list, so send quota cannot block it.
s=S(friend_check=N);friends=[{'PlayerId':100,'SendLikeState':1},{'PlayerId':101,'SendLikeState':2},{'PlayerId':102,'SendLikeState':2}]
a,s=run(ON,store=s,now=N,friends=friends);assert codes(a)==[35534] and a[0][1]['FriendId']==101,a
assert ack(dict(s),35535,{'FriendId':999})[K('pending')]=='friend_receive82'
s=ack(s,35535,{'FriendId':101});friends[1]['SendLikeState']=0
a,s=run(ON,store=s,now=N+1,friends=friends);assert a[0][0]=='friend_data',a
# Native35508/35509 resolves from the original query handler map.
friend_query=rv(int(str(next(t.TypeName for t in d._baseline32().net.mdtables.TypeDef.rows if any(m.row_index==0x2445 for m in t.MethodList))).rsplit('_',1)[1])+1)
_,s=run(ON,rv=friend_query,store=s,now=N+1)
a,s=run(ON,store=s,now=N+1,friends=friends);assert codes(a)==[35534] and a[0][1]['FriendId']==102,a
print('friend receive precedence, fresh list, two receipts, wrong ID PASS',flush=True)
sm={0x4003fb7:True,0x4003fba:1,'Unlocked':True};cfg={0x04000129:[11,12],0x0400012a:[1,2]};inv={11:21,12:42}
s=S(service_turn=2,extra_phase=5,forge_ready=N);done=0;forged=[]
for step in range(14):
 s[K('service_turn')]='2';a,s=tick(s,now=N+step,inventory=inv,extra={'SmithyData':sm,'SmithyForgeTypeConfig':cfg});cs=codes(a)
 if cs==[32103]:
  qty=10 if a[0][1]['Count']==2 else 1;forged.append(qty);done+=qty;inv={11:21-done,12:42-done*2};s=ack(s,32104,{},N+step)
 elif cs==[32101]:s=ack(s,32102,{},N+step)
 elif s[K('extra_phase')]=='6':break
 else:raise AssertionError((cs,s.get(K('extra_phase'))))
assert forged==[10,10,1] and done==21,(forged,done)
print('forge10+10+1 drains all current materials PASS',flush=True)
mods=[{'ModId':1,'LeftSec':D,'PackList':[{'State':0,'Price':'','PackId':10}]},{'ModId':2,'LeftSec':D,'PackList':[{'State':0,'Price':'','PackId':11}]}];s=S(service_turn=4,phase=17,sea_id=100)
for ident in [10,11]:
 a,s=tick(s,extra={'ChainPackData':{0x4003a68:100,0x4003a69:D,0x4003a6a:mods}});assert codes(a)==[34259] and a[0][1]['PackId']==ident,a
 s=ack(s,34260,{'PackId':ident,'ModId':ident-9});next(m['PackList'][0] for m in mods if m['PackList'][0]['PackId']==ident)['State']=2
s=S(service_turn=4,phase=14,sea_id=100);a,s=tick(s,extra={'ActivityData':{'ActyId':100,'ActyLeftSec':D,'MaxBoxNum':3,'CurBoxNum':3,'CurNum':0}});assert codes(a)==[34234];s=ack(s,34235,{'ActyId':100});assert s[K('phase')]=='14'
print('free activity packs drain two modules; sea box with zero draws PASS',flush=True)

s=S(service_turn=4,phase=3);box={0x4003fe8:[{'BoxState':1}]}
a,s=tick(s,extra={'TaskData':box});assert codes(a)==[32013];s=ack(s,32014,{'BoxId':1})
a,s=tick(s,extra={'TaskData':box});assert codes(a)==[32001];s=ack(s,32002,{})
a,s=tick(s,now=N+1,extra={'TaskData':box});assert 32013 not in codes(a) and s.get(K('done30_tasks')+' ; 42')!=str(D)
assert int(s[K('retry30_tasks')])==N+61
print('unchanged ready weekly box stays retryable, no false daily completion PASS',flush=True)

s=S();s['egskip82_migration82 ; 42']='0'
for f in ['tasks','friend','catalog','god','tower']:
 s[K('done30_'+f)+' ; 42']=str(D)
s['egskip68_resource_due_1002 ; 42']=str(D)
a,s=tick(s)
assert s['egskip82_migration82 ; 42']=='1'
assert all(s[K('done30_'+f)+' ; 42']=='0' for f in ['tasks','friend','catalog'])
assert s[K('done30_god')+' ; 42']==str(D) and s[K('done30_tower')+' ; 42']==str(D) and s['egskip68_resource_due_1002 ; 42']==str(D)
print('upgrade82 repairs only affected completion caches once; ad ledgers preserved PASS',flush=True)
