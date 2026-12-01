from check_daily import *
N=1728000000
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**values):
 s=dict(BASE)
 for k,v in values.items():s[K(k)]=str(v)
 return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)));j=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(old for old,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[j-1].Rva)
# Reproduce the screenshot shape: three returned positions, only one filled.
for protocol,kind in [(37302,'mine_self'),(37308,'mine_snatch')]:
 for occupied in [0,1,2,3]:
  s=S(pending=kind,mine_target=9000000001)
  data=[{'TreasureType':1}]*occupied+[{'TreasureType':0}]*(3-occupied)
  _,s=run(ON,rv=rv(protocol),store=s,reply={'PlayerId':9000000001,'PlayerBasicInfo':{'PlayerId':42},'Success':1,'SnatchedTreasureList':data})
  assert s[K('mine_slots')]==str(occupied),(protocol,occupied,s)
  assert s[K('pending')]==''
  if protocol==37308:assert s[K('extra_phase')]=='6' and s[K('service_turn')]=='2'
# Wrong account data cannot replace the self snapshot or clear its request.
s=S(pending='mine_self',mine_slots=1,mine_ready=N-10)
_,s=run(ON,rv=rv(37302),store=s,reply={'PlayerBasicInfo':{'PlayerId':999},'SnatchedTreasureList':[{'TreasureType':1}]*3})
assert s[K('pending')]=='mine_self' and s[K('mine_slots')]=='1' and s[K('mine_ready')]==str(N-10)
# Keeping the player's own mine home open must not prevent filling a gap.
typeid=next(0x2000001+j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineCaveWindow')
for mine_owner,owner_stamp,expected in [(42,0,[37303]),(999,0,[]),(999,N,[37303])]:
 s=S(service_turn=2,extra_phase=7,mine_ready=N,mine_slots=1,mine_owner28=owner_stamp)
 a,s=run(ON,store=s,extra={'MineCaveData':{'PlayerId':mine_owner,'SnatchedTreasureDic':{1:{'TreasureType':1,'TreasureState':1,'LeftSec':N+3600,'PlayerId':42}}}},top={'type':typeid})
 assert codes(a)==expected,(mine_owner,owner_stamp,a)
# A manual native navigation releases automatic mine-home ownership.
s=S(mine_owner28=N);_,s=run(ON,rv=0x1c650,store=s);assert s[K('mine_owner28')]=='0'
# Free God ticket lookup runs even with old local counts or a closed challenge.
s=S(service_turn=0,adventure_phase=11,summon_day=BASE[K('day')],god_ready=N,god_count=100)
god={0x4004024:0,0x4004026:0,0x400402f:100}
a,s=run(ON,store=s,extra={'XWarData':god});assert codes(a)==[36901]
# Resource identifiers may appear later in the response list.
_,s=run(ON,rv=rv(36902),store=s,reply={'ItemIdList':[123,40066],'WayItemList':[{'Type':2,'BuyTime':0,'MaxBuyTime':1,'Param2':0}]})
assert s[K('pending')]=='' and s[K('access_ready')]==str(N) and '40066' in s[K('why_way28')]
s[K('service_turn')]='0';a,s=run(ON,store=s,extra={'XWarData':god,'ResNotEnoughData':{'Way':{'Type':2,'BuyTime':0,'MaxBuyTime':1,'Param2':0}}});assert codes(a)==[36903] and a[0][1][0x06002e11]==2
# Ad cooldown and lack of entitlement must never emit a claim.
for card,cd in [(True,30),(False,0)]:
 ss=S(service_turn=0,adventure_phase=11,summon_day=BASE[K('day')],god_ready=N,access_ready=N,god_count=100)
 a,_=run(ON,store=ss,card=card,extra={'XWarData':god,'ResNotEnoughData':{'Way':{'Type':2,'BuyTime':0,'MaxBuyTime':1,'Param2':cd}}});assert not a
# Real prefab spellings with mixed/lower/upper casing are discovered.
for prefab,kind in [('activity_chainPackWindow','chain_data'),('ACTIVITYSAILWINDOW','sea_data')]:
 s=S(service_turn=4,phase=13,activity_entry25=17)
 a,s=run(ON,store=s,extra={'ActivityData':{'ActyEntryId':17,0x4003892:[{'ActyId':900,'PrefabName':prefab,'TitleText':'key_only','ClientTemplate':8}]}})
 assert codes(a)==[34204] and s[K('pending')]==kind and prefab in s[K('why_activity28')]
# Decisions are in the same durable bundle; log I/O remains optional.
_,s=run(ON,store=S(),full_prefix=True);assert '/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/runtime-state.txt' in s
print('V28 production IL: 0/1/2/3 real mine occupancy with padded slots, mandatory self refresh, wrong-account reply isolation, own-home/manual navigation; God lookup independent of local counters/event state, non-first item ID, real ad type/cooldown/entitlement; mixed-case activity discovery and durable decision snapshot passed. Not device verification.')
