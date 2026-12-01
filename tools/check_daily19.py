from check_daily import *
def S(phase=0,**kv):
 s=dict(BASE);s[K('service_turn')]='2';s[K('extra_phase')]=str(phase)
 for k,v in kv.items():s[K(k)]=str(v)
 return s
def W(phase,ex=None,inv=None,top=None,**kv):
 a,s=run(ON,store=S(phase,**kv),extra=ex,inventory=inv,top=top)
 # Selection reserves the combat lane; the next timer requests fresh detail.
 if phase==8 and not a and s.get(K('extra_phase'))=='9':a,s=run(ON,store=s,extra=ex,inventory=inv,top=top)
 return [(int(n.rsplit('_',1)[1]),m) for n,m in a],s
now=1728000000
assert W(0)[0][0][0]==38401
farm={0x4003b6c:3,0x4003b6e:now,0x4003b71:[{'BuildingId':1,'LeftSec':3000}]}
a,s=W(1,{'FarmData':farm},farm19_ready=now);assert a[0][0]==38457 and a[0][1]['BuildingId']==1
farm[0x4003b6c]=0;assert W(1,{'FarmData':farm},farm19_ready=now)[0]==[]
farm[0x4003b6c]=3;farm[0x4003b6e]=now+1;assert W(1,{'FarmData':farm},farm19_ready=now)[0]==[]
assert W(2)[0][0][0]==38477
assert W(3,farm_gift_ready=now,farm_gift_id=90)[0][0][0]==38479
# Inspect actual response with paid/consumable/claimed packs before a free pack.
gift=lambda id,left=1,product='',cost=None:{'GiftPackId':id,'LeftBuyNum':left,'ProductId':product,'ConsumeList':cost}
s=S();s[K('pending')]='farm_gifts'
a,s=run(ON,rv=0x5de38,store=s,reply={'PageList':[{'GiftPackList':[gift(1,product='paid'),gift(2,cost=[{'Id':1001,'Num':10}]),gift(3,left=0),gift(90)]}]})
assert s[K('farm_gift_id')]=='90' and s[K('reply_bg')]=='1'
# Forge costs cover every material and tenfold costs; fall back to one with no UI purchase.
sm={0x4003fb7:True,0x4003fba:1,'Unlocked':True};cfg={0x04000129:[11,12,1002],0x0400012a:[100,1,500000]}
for inv,expected in [({11:1000,12:10,1002:5000000},2),({11:100,12:1,1002:500000},1),({11:99,12:1,1002:500000},0),({11:100,12:0,1002:500000},0)]:
 a,s=W(5,{'SmithyData':sm,'SmithyForgeTypeConfig':cfg},inv,forge_ready=now)
 assert bool(a)==bool(expected),(a,inv)
 if a:assert a[0][0]==32103 and a[0][1]['Count']==expected
# No reward progress loss when god replies arrive during passport iteration.
for kind,phase in [('god_data',7),('common_list',7)]:
 s=S();s[K('pending')]=kind;s[K('phase')]=str(phase)
 _,s=run(ON,rv=0x6de9c,store=s)
 assert s[K('phase')]==('7' if kind=='god_data' else '9')
 assert s[K('pending')]=='' and s[K('reply_bg')]=='1'
# Existing farm reply and new building query share a protocol without stealing ownership.
for kind in ['farm_data','farm19_data']:
 s=S();s[K('pending')]=kind;_,s=run(ON,rv=0x5d1a0,store=s);assert s[K('pending')]=='' and s[K('reply_bg')]=='1'
# Native friend order is descending power; all friends are considered bottom to top, no rank RPC.
friends=[{'PlayerBasicInfo':{'PlayerId':9000000000+j,'Locked':0},'TreasureType':1,'Occupied':0,'MineWarFreeEnabled':0} for j in range(10)]
for offset in range(10):
 a,s=W(8,{'MineCaveData':{'FriendList':friends}},mine_ready=now,mine_offset=offset,mine_slots=0)
 assert a[0][0]==37305 and a[0][1]['PlayerId']==9000000009-offset
assert W(8,{'MineCaveData':{'FriendList':friends}},mine_ready=now,mine_offset=10,mine_slots=0)[0]==[]
assert W(8,{'MineCaveData':{'FriendList':friends}},mine_ready=now,mine_offset=0,mine_slots=3)[0]==[]
# Only an unoccupied, freshly queried friend's mine with enough energy is challenged.
boss={'BossHeroList':[{'Id':1}],0x4003a1c:0,0x4003a1d:[]};mine={'SnatcherBasicInfo':None,'ConsumeEnergy':10,'MineWarFreeEnabled':0}
a,s=W(9,{'MineCaveData':mine,'BossBattleData':boss},{1039:10},mine_detail_ready=now,mine_target=9000000009)
assert a[0][0]==34118 and s[K('pending')]=='mine_team78'
assert W(9,{'MineCaveData':mine,'BossBattleData':boss},{1039:9},mine_detail_ready=now,mine_target=9000000009)[0]==[]
# Matching Int64 IDs matter: stale replies cannot clear another pending mine operation.
for ident,owned in [(9000000009,True),(9000000008,False)]:
 s=S(mine_target=9000000009);s[K('pending')]='mine_detail';_,s=run(ON,rv=0x6668c,store=s,reply={'PlayerId':ident,'CreatedTreasureInfo':{}})
 assert (s[K('reply_bg')]=='1')==owned
print('V19 production IL: building ad counts/cooldowns, genuinely free farm packs, all forge costs/ten-single fallback, passport/god ownership isolation, shared farm ownership, friend-only full bottom-to-top order, Int64 identities, mine capacity/energy and no occupied-player attacks passed.')

# Fill all three slots from successive bottom-up friends; actual result-list sizes drive the cap.
for slots in range(3):
 a,s=W(8,{'MineCaveData':{'FriendList':friends}},mine_ready=now,mine_offset=slots,mine_slots=slots)
 target=9000000009-slots;assert a[0][0]==37305 and a[0][1]['PlayerId']==target
 a,s=W(9,{'MineCaveData':mine,'BossBattleData':boss},{1039:100},mine_detail_ready=now,mine_target=target,mine_slots=slots,mine_offset=slots+1)
 assert a[0][0]==34118
 # Preserve reconciliation for an already in-flight request from the prior build.
 s[K('pending')]='mine_snatch';s[K('mine_sent_at')]=str(now);s[K('mine_sent_target')]=str(target)
 _,s=run(ON,rv=0x667cc,store=s,reply={'PlayerId':target,'Success':1,'SnatchedTreasureList':[{'TreasureType':1}]*(slots+1)})
 assert s[K('mine_slots')]==str(slots+1)
print('Three-slot fill regression: all three independent snatch replies update capacity 1/2/3; subsequent scans stop only at full capacity or end of complete friend list.')

# Protection and lock guards mirror native friend navigation.
for field in ['Locked','MineWarFreeEnabled']:
 fs=[dict(friends[-1],PlayerBasicInfo=dict(friends[-1]['PlayerBasicInfo']))]
 if field=='Locked':fs[0]['PlayerBasicInfo'][field]=1
 else:fs[0][field]=1
 assert W(8,{'MineCaveData':{'FriendList':fs}},mine_ready=now,mine_offset=0,mine_slots=0)[0]==[]
# The global protection field belongs to our own home, not this friend; friend row protection is checked above.
assert W(9,{'MineCaveData':dict(mine,MineWarFreeEnabled=1),'BossBattleData':boss},{1039:100},mine_detail_ready=now,mine_target=9000000009)[0][0][0]==34118
# A submitted target is not immediately retried after an ambiguous result.
a,s=W(9,{'MineCaveData':mine,'BossBattleData':boss},{1039:100},mine_detail_ready=now,mine_target=9000000009)
assert s['egskip_mine24_retry_9000000009']==str(now+300)
s=S(8,mine_ready=now,mine_offset=0,mine_slots=0);s['egskip_mine24_retry_9000000009']=str(now+300)
a,s=run(ON,store=s,extra={'MineCaveData':{'FriendList':friends}});assert not a and s[K('mine_offset')]=='2'
a,s=run(ON,store=s,extra={'MineCaveData':{'FriendList':friends}});assert a[0][0].endswith('37305')
# Timeout releases the queue; it does not reset all unrelated query deadlines.
s=S(10);s[K('pending')]='mine_snatch';s[K('sent')]=str(now-15)
_,s=run(ON,store=s);assert s[K('pending')]=='' and s[K('extra_phase')]=='6' and s[K('mine_retry_at')]==str(now+30) and s[K('quick_check')]==str(now)
s[K('service_turn')]='2';a,s=run(ON,store=s);assert not a and s[K('extra_phase')]=='6'
# Log actual returned identity/result even if it cannot own the pending operation.
s=S(mine_target=9000000009);s[K('pending')]='mine_snatch'
_,s=run(ON,rv=0x667cc,store=s,reply={'PlayerId':9000000008,'Success':0,'SnatchedTreasureList':[]})
assert s[K('pending')]=='mine_snatch' and '9000000008' in s[K('log_req')] and '原生Success值=0' in s[K('log_req')]
print('V24 friend protection/locked guards, per-target 300s ambiguity cooldown, timeout fresh-self reconciliation, unrelated deadline preservation and actual reply identity/result audit passed.')

# A late owned snatch response updates native data silently without consuming another task's lock.
s=S(mine_sent_at=now-16,mine_sent_target=9000000009,mine_target=9000000008);s[K('pending')]='coin20_data'
_,s=run(ON,rv=0x667cc,store=s,reply={'PlayerId':9000000009,'Success':1,'SnatchedTreasureList':[{'TreasureType':1}]})
assert s[K('reply_bg')]=='1' and s[K('pending')]=='coin20_data'
s=S(mine_sent_at=now-301,mine_sent_target=9000000009);s[K('pending')]='coin20_data'
_,s=run(ON,rv=0x667cc,store=s,reply={'PlayerId':9000000009,'Success':1,'SnatchedTreasureList':[{'TreasureType':1}]});assert s[K('reply_bg')]=='0'
print('V24 late owned mine result remains silent for bounded 300s ownership, preserves unrelated pending work; expired ownership restores native navigation.')

s=S(9,mine_detail_ready=now,mine_target=9000000009);s['egskip_daily21_main_flight']=str(now-1)
a,s=run(ON,store=s,extra={'MineCaveData':mine,'BossBattleData':boss},inventory={1039:100});assert not a
print('V24 mine mutation waits for a current main request instead of initiating overlapping battle requests.')
