from check_daily import *
import check_daily as d
N=1728000000
codes=lambda a:[int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def rv(n):return next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
s=dict(BASE)
for k,v in dict(pending='mine_snatch',mine_target=9000000009,mine_sent_target=9000000009,mine_sent_at=N,serial_family47='mine_self',serial_lane47=2,serial_started47=N,service_turn=2).items():s[K(k)]=str(v)
s['egskip_mine24_retry_9000000009']=str(N+300)
friends=[{'PlayerBasicInfo':{'PlayerId':9000000000+j,'Locked':0},'TreasureType':1,'Occupied':0,'MineWarFreeEnabled':0} for j in range(10)]
occupied=1;now=N;slots=lambda n:[{'TreasureType':1}]*n+[{'TreasureType':0}]*(3-n)
def ack(n,data):
 global s
 _,s=run(ON,rv=rv(n),store=s,now=now,reply=data)
def tick():
 for key in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(key)]=str(now)
 s[K('farm20_due')]=str(now+1000);s[K('service_turn')]='2'
 return run(ON,store=s,now=now,inventory={1039:100},extra={'MineCaveData':{'PlayerId':42,'FriendList':friends,'SnatcherBasicInfo':None,'ConsumeEnergy':10,'SnatchedTreasureDic':{i+1:{'TreasureType':1,'TreasureState':1,'LeftSec':N+3600,'PlayerId':42} for i in range(occupied)}}})
ack(37308,{'PlayerId':9000000009,'Success':1,'SnatchedTreasureList':slots(1)});a,s=tick();assert not a and s[K('extra_phase')]=='6'
seen=[];targets=[]
for step in range(1,40):
 now=N+step;a,s=tick();cs=codes(a)
 if not cs:
  if occupied==3 and s[K('extra_phase')]=='0':break
  continue
 n=cs[0];seen.append(n)
 if n==37301:ack(37302,{'PlayerBasicInfo':{'PlayerId':42},'SnatchedTreasureList':slots(occupied)})
 elif n==37303:ack(37304,{'FriendTreasureList':friends})
 elif n==37305:ack(37306,{'PlayerId':int(s[K('mine_target')]),'CreatedTreasureInfo':{}})
 elif n==34118:ack(34119,{'PlayerId':int(s[K('mine_target')]),'BattleType':9,'RivalBattleInfo':None})
 elif n==37307:
  target=int(s[K('mine_target')]);assert target not in targets and target!=9000000009;targets.append(target);occupied+=1;ack(37308,{'PlayerId':target,'Success':1,'SnatchedTreasureList':slots(occupied)})
 else:raise AssertionError((n,a))
assert occupied==3 and targets==[9000000008,9000000007] and s[K('mine_slots')]=='3' and seen.count(37301)==3,(occupied,targets,seen)
print('82 continuous mine1->2->3: retry retained, fresh own slots, bottom-up detail/team/occupation ACK chain; stops full; no foreground navigation')
