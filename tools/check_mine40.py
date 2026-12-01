from check_daily import *
N=1728000000
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE)
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)));j=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(old for old,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[j-1].Rva)
def focus(s,now):
 # Isolate an actual visit to the mine lane; leave its deadlines intact.
 for k in ['quick_check','afk_check','friend_check','farm20_at','coin20_at']:s[K(k)]=str(now)
 s[K('manor_check46')]=str(now);s[K('serial_family47')]='';s[K('farm20_due')]=str(now+30);s[K('service_turn')]='2';s[K('extra_phase')]='6';s[K('pending')]='';s[K('active30')]='';s[K('phase')]='16'
# Future scan and timeout waits must retain their original deadlines across
# repeated visits, rather than adding 120 seconds on every visit (0.37 bug).
for due,retry,finish in [(N+120,0,N+120),(0,N+30,N+30),(N+40,N+70,N+70)]:
 s=S(mine_slots=1,mine_due27=due,mine_retry_at=retry)
 for t in range(N,finish):
  focus(s,t);a,s=run(ON,store=s,now=t)
  assert 37301 not in codes(a) and s.get(K('mine_due27'),'0')==str(due) and s.get(K('mine_retry_at'),'0')==str(retry)
 focus(s,finish);a,s=run(ON,store=s,now=finish);assert codes(a)==[37301],(due,retry,a,s)
# Both the shared lane and parked lane timeouts invalidate any old scan deadline
# and retain the 30-second recovery. No ambiguous operation earns a slot.
for parked in [False,True]:
 s=S(service_turn=2,extra_phase=10,mine_slots=1,mine_due27=N+900,mine_detail_ready=N,mine_target=12460004068)
 if parked:s[K('park27_pending')]='mine_snatch';s[K('park27_sent')]=str(N-15)
 else:s[K('pending')]='mine_snatch';s[K('sent')]=str(N-15)
 _,s=run(ON,store=s)
 assert s[K('mine_due27')]=='0' and s[K('mine_retry_at')]==str(N+30) and s[K('mine_slots')]=='1'
 assert s[K('mine_detail_ready')]=='0'
# True list exhaustion schedules once; polling that wait neither appends a
# misleading no-target log nor extends the future scan. At 120s it reopens.
s=S(service_turn=2,extra_phase=8,mine_slots=1,mine_ready=N,mine_offset=0)
a,s=run(ON,store=s,extra={'MineCaveData':{'FriendList':[]}});assert not a and s[K('mine_due27')]==str(N+120)
oldlog=s.get(K('log_req'))
for t in [N+1,N+30,N+119]:
 focus(s,t);a,s=run(ON,store=s,now=t);assert s[K('mine_due27')]==str(N+120) and '矿洞等待既定' in s[K('why_mine28')]
 assert s.get(K('log_req'))==oldlog
# Reproduce one occupied slot plus a failed next target, then fill slots 2 and 3
# from earlier bottom-up friends with full request/ack/requery chains.
owner=12460004596;failed=12460004068;second=12460003000;third=12460002000
friends=[{'PlayerBasicInfo':{'PlayerId':x,'Locked':0},'TreasureType':2,'Occupied':int(x==owner),'MineWarFreeEnabled':0} for x in [third,second,failed,owner]]
s=S(service_turn=2,extra_phase=6,mine_slots=1,mine_retry_at=N+30,mine_offset=3)
s['egskip_mine24_retry_'+str(failed)]=str(N+300)
t=N+30
for expected,count in [(second,2),(third,3)]:
 focus(s,t);a,s=run(ON,store=s,now=t);assert codes(a)==[37301]
 data=[{'TreasureType':2} for _ in range(count-1)]+[{'TreasureType':0} for _ in range(4-count)]
 _,s=run(ON,rv=rv(37302),store=s,now=t,reply={'PlayerBasicInfo':{'PlayerId':42},'SnatchedTreasureList':data})
 cave={'PlayerId':42,'FriendList':friends,'ConsumeEnergy':10,'SnatcherBasicInfo':None,'SnatchedTreasureDic':{i+1:{'TreasureType':2,'TreasureState':1,'LeftSec':N+5000,'PlayerId':owner} for i in range(count-1)}}
 a,s=run(ON,store=s,now=t,extra={'MineCaveData':cave});assert codes(a)==[37303]
 _,s=run(ON,rv=rv(37304),store=s,now=t,reply={'FriendTreasureList':friends})
 a,s=run(ON,store=s,now=t,extra={'MineCaveData':cave});assert not a and s[K('mine_target')]==str(expected)
 a,s=run(ON,store=s,now=t,extra={'MineCaveData':cave});assert codes(a)==[37305] and a[0][1]['PlayerId']==expected
 _,s=run(ON,rv=rv(37306),store=s,now=t,reply={'PlayerId':expected,'CreatedTreasureInfo':{}})
 a,s=run(ON,store=s,now=t,extra={'MineCaveData':cave},inventory={1039:90});assert codes(a)==[34118] and s[K('pending')]=='mine_team78'
 # Preserve reconciliation for an already in-flight request from the prior build.
 s[K('pending')]='mine_snatch';s[K('mine_sent_at')]=str(t);s[K('mine_sent_target')]=str(expected)
 _,s=run(ON,rv=rv(37308),store=s,now=t,reply={'PlayerId':expected,'Success':1,'SnatchedTreasureList':[{'TreasureType':2}]*count})
 assert s[K('mine_slots')]==str(count) and s[K('mine_retry_at')]==str(t+1)
 for f in friends:
  if f['PlayerBasicInfo']['PlayerId']==expected:f['Occupied']=1
 for dt in [0]:
  focus(s,t+dt);a,s=run(ON,store=s,now=t+dt);assert 37301 not in codes(a) and s[K('mine_retry_at')]==str(t+1)
 t+=1
# At full capacity, confirm the own snapshot, then stop scanning friends. An
# earlier mature slot remains eligible at its real deadline.
focus(s,t);a,s=run(ON,store=s,now=t);assert codes(a)==[37301]
_,s=run(ON,rv=rv(37302),store=s,now=t,reply={'PlayerBasicInfo':{'PlayerId':42},'SnatchedTreasureList':[{'TreasureType':2}]*3})
cave['SnatchedTreasureDic']={i:{'TreasureType':2,'TreasureState':1,'LeftSec':t+60*i,'PlayerId':owner} for i in [1,2,3]}
a,s=run(ON,store=s,now=t,extra={'MineCaveData':cave});assert 37303 not in codes(a) and s[K('mine_due27')]==str(t+60)
print('Mine40 production IL passed: fixed immutable wait deadlines over every second until due; both timeout lanes recover at 30s; scan exhaustion polls resume; actual bottom-up 1 -> timeout -> 2 -> 3 request/ACK chains; failed target cooldown; 1s post-response pacing; full capacity and mature deadlines. Server reply success remains required. Not a device test.')
