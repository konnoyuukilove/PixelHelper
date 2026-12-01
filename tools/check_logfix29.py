from check_daily import *
N=1728000000
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE)
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)));j=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(old for old,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[j-1].Rva)
# Actual uploaded 36902: zero echoed resource IDs, a valid unclaimed type-2 route.
for kind,item in [('access_data',40066),('mine_ad_data26',1026),('mine_ad_data26',1039)]:
 s=S(pending=kind,mine_ad_item26=item,adventure_phase=11 if item==40066 else 21 if item==1026 else 23,service_turn=0,god_ready=N,summon_day=BASE[K('day')])
 reply={'ItemIdList':[],'WayItemList':[{'Type':2,'BuyTime':0,'MaxBuyTime':1 if item==40066 else 3,'Param2':0}]}
 _,s=run(ON,rv=rv(36902),store=s,reply=reply)
 assert s[K('pending')]=='', (item,s)
 assert s[K('reply_bg')]=='1'
 s[K('service_turn')]='0'
 a,s=run(ON,store=s,extra={'ResNotEnoughData':{'Way':reply['WayItemList'][0]}})
 assert codes(a)==[36903],(item,a,s)
 assert a[0][1][0x06002e0f]==item and a[0][1][0x06002e11]==2
# Nonempty inventory package ids do not reject the owned resource query.
s=S(pending='access_data');_,s=run(ON,rv=rv(36902),store=s,reply={'ItemIdList':[1039]})
assert s[K('pending')]=='' and s[K('access_ready')]==str(N)
# Empty route list is a completed query, not a fifteen-second synthetic timeout.
s=S(pending='access_data');_,s=run(ON,rv=rv(36902),store=s,reply={'ItemIdList':[],'WayItemList':[]});assert s[K('pending')]==''
# Reproduce 52 already claimed today: no further normal claims, but coins continue.
for n in [9,10,52]:
 s=S(count=n,service_turn=4)
 a,s=run(ON,store=s,seconds=120)
 assert ([x[0] for x in a]==['afk'])==(n<10)
s=S(count=52,coin20_at=0);a,s=run(ON,store=s,seconds=120);assert codes(a)==[34801]
# Exhausted daily checks skip their stale-cache actions until due; due check resumes.
s=S(phase=0,cycle_at=0,service_turn=4);s[K('done30_month')+' ; 42']=str(N+3600)
a,s=run(ON,store=s);assert not a and s[K('phase')]=='2'
s=S(phase=0,cycle_at=0,service_turn=4);s[K('done30_month')+' ; 42']=str(N-1)
a,s=run(ON,store=s);assert codes(a)==[35101]
# A confirmed mutation rearms immediately, rather than waiting thirty minutes.
# Month ack obtains the matching query invalidation through the real request log text.
s=S(phase=1,cycle_at=0,service_turn=4,poll29_month_data=N)
a,s=run(ON,store=s,extra={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:6}});assert codes(a)==[35103]
_,s=run(ON,rv=rv(35104),store=s);assert s[K('pending')]==''
# Long protected tail: find the first available friend in this same bounded tick.
fs=[{'PlayerBasicInfo':{'PlayerId':9000000001,'Locked':0},'TreasureType':1,'Occupied':0,'MineWarFreeEnabled':0}]
fs += [{'PlayerBasicInfo':{'PlayerId':9000000002+i,'Locked':0},'TreasureType':1,'Occupied':1,'MineWarFreeEnabled':0} for i in range(49)]
s=S(service_turn=2,extra_phase=8,mine_ready=N,mine_slots=2,mine_offset=0)
a,s=run(ON,store=s,extra={'MineCaveData':{'FriendList':fs}})
assert not codes(a) and s[K('extra_phase')]=='9' and s[K('mine_offset')]=='50'
a,s=run(ON,store=s,extra={'MineCaveData':{'FriendList':fs}})
assert codes(a)==[37305] and a[0][1]['PlayerId']==9000000001
print('Actual-log regression: absent route identity with valid quotas claims correct resource; inventory-package response semantics retained; empty result releases lock; normal AFK ten/day while coins continue; daily cadence skips stale action and rearms on confirmed reward; fifty-row friend scan finds remaining available mine in one tick. Local generated-IL verification only.')
