from check_daily import *
def S(phase=0,**kv):
 s=dict(BASE);s[K('service_turn')]='0';s[K('adventure_phase')]=str(phase);s[K('summon_day')]=s[K('day')]
 for k,v in kv.items():s[K(k)]=str(v)
 return s
def A(phase,ex=None,inv=None,top=None,**kv):
 a,s=run(ON,store=S(phase,**kv),extra=ex,inventory=inv,top=top)
 return [(int(n.rsplit('_',1)[1]),m) for n,m in a],s
now=1728000000
for typ in range(1,5):
 a,s=A((typ-1)*2);assert a[0][0]==37003 and a[0][1]['TrialType']==typ
 data={'TrialType':typ,'NextRecoverLeftSec':3600,'LeftSweepNum':1,'LeftAdNum':0,'AdId':99}
 a,s=A((typ-1)*2+1,{'DailyTrialData':{0x4003aee:data}});assert a[0][0]==37005 and a[0][1]['TrialType']==typ
 data['LeftSweepNum']=0;data['LeftAdNum']=1
 a,s=A((typ-1)*2+1,{'DailyTrialData':{0x4003aee:data}});assert a[0][0]==31610 and a[0][1]['Ad']==99
 data['LeftAdNum']=0;assert A((typ-1)*2+1,{'DailyTrialData':{0x4003aee:data}})[0]==[]
assert A(8)[0][0][0]==33701
boss={'id':1,'left':10,'max':10,'MaxDamage':0,'BossHeroList':[{'Id':1}],0x4003a1c:77,0x4003a1d:[]}
a,s=A(9,{'BossBattleData':boss},world_ready=now);assert a[0][0]==33703 and a[0][1]['LeaderSkillId']==77
boss['MaxDamage']=1000000;boss['left']=9
a,s=A(9,{'BossBattleData':boss},world_ready=now);assert a[0][0]==33707
boss['left']=0;assert A(9,{'BossBattleData':boss},world_ready=now)[0]==[]
form={'BattleHeroList':[{'Id':1}],'LeaderSkillId':77,'SpiritTeamList':[]}
god={0x4004024:1,0x4004026:101,0x400402f:0,0x4004033:form,0x4004043:0,0x4004044:0,0x4004031:{'Id':1001,'Num':50}}
a,s=A(11,{'XWarData':god},{40066:3},god_ready=now);assert a[0][0]==38109 and a[0][1]['HeroList']==form['BattleHeroList']
assert A(11,{'XWarData':god},{40066:3},god_ready=now,god_count=4)[0][0][0]==38109
god[0x400402f]=4;assert A(11,{'XWarData':god},{40066:3},god_ready=now)[0][0][0]==38109;god[0x400402f]=3
# The actual obtain-way advertisement route replaces the obsolete extra-challenge purchase.
a,s=A(11,{'XWarData':god},{40066:0},god_ready=now);assert a[0][0]==36901 and a[0][1]['ItemId']==40066
assert A(11,{'XWarData':god},god_ready=now,god_ad_attempt=1)[0][0][0]==36901
a,s=A(11,{'XWarData':god,'ResNotEnoughData':{'Way':{'BuyTime':0,'MaxBuyTime':1}}},{40066:0},god_ready=now,access_ready=now);assert a[0][0]==36903 and a[0][1][0x06002e11]==2
assert A(11,{'XWarData':god,'ResNotEnoughData':{'Way':{'BuyTime':1,'MaxBuyTime':1}}},{40066:0},god_ready=now,access_ready=now)[0]==[]
god[0x4004043]=1;assert A(11,{'XWarData':god},god_ready=now)[0][0][0]==38111
# Highest three-star result, rather than highest unlocked/partly-completed difficulty.
def diff(n,stars):return {'Difficulty':n,'PveIdUnlocked':1,'ExplorePercentUnlocked':1,'AchieveList':[{'Finished':v} for v in stars]}
fb={0x4003bcf:1,0x4003bd1:999,0x4003bd0:[diff(7,[1,1,1]),diff(12,[1,1,1]),diff(13,[1,1,0]),diff(15,[0,0,0])]}
a,s=A(13,{'FubenData':fb},{999:5},brave_id=1,brave_ready=now);assert a[0][0]==33908 and a[0][1]['Difficulty']==12
assert A(13,{'FubenData':fb},{999:0},brave_id=1,brave_ready=now)[0]==[]
assert A(14)[0][0][0]==33501
for typ,inv,expected in [(0,{},True),(1,{},True),(2,{40011:1},True),(2,{40011:0},False)]:
 a,s=A(15,{'SummonData':{'SingleSummonType':typ}},inv,summon_ready=now);assert bool(a)==expected
 if a:assert a[0][0]==33503 and a[0][1]['SummonType']==0
assert A(15,{'SummonData':{'SingleSummonType':0}},summon_ready=now,summon_count=2)[0]==[]
assert A(14,summon_attempt=2)[0]==[]
# Actual successful replies commit one draw, and preserve the native server-day cap.
row=next(x for x in manifest['methods'] if x['original_rva']==0x6c69c)
s=S(15,expect_id=0);s[K('pending')]='summon_daily'
_,s=run(ON,rv=row['original_rva'],store=s,reply={'CompletedHeroList':[101]});assert s[K('summon_count')]=='1' and s[K('pending')]=='' and s[K('reply_bg')]=='1'
# Opening a screen manually yields no owned-reply flag; same-protocol mismatches stay manual.
for pending,typ,owned in [('',4,False),('town_data',4,True),('town_data',5,False)]:
 s=S();s[K('pending')]=pending;s[K('town_expect')]='4'
 _,s=run(ON,rv=0x61118,store=s,reply={'ShopType':typ});assert (s[K('reply_bg')]=='1')==owned
for phase,name in [(0,'DungeonDetailWindow'),(8,'WorldBossWindow'),(10,'XWarBattleWindow'),(12,'FubenWindow'),(14,'SummonWindow')]:
 token=0x2000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)
 assert A(phase,top={'type':token})[0]==[],(phase,name)
# The fast continuation returns before native one-second AFK counters and optional writes.
s=dict(BASE);s[K('fast_only')]='1';_,s=run(ON,store=s,full_prefix=True);assert s[K('fast_only')]=='0' and 'status' not in s
# Additional entitlements and cooldowns use the actual returned ad IDs.
assert A(16)[0][0][0]==38446
for left,cd,expected in [(1,0,True),(0,0,False),(1,1,False)]:
 a,_=A(17,fertilizer_ready=now,fertilizer_left=left,fertilizer_ad=98,fertilizer_cd=cd);assert bool(a)==expected
 if a:assert a[0][0]==31610 and a[0][1]['Ad']==98
print('V18 production IL: four daily rewards/ads; world first challenge and remaining sweeps; god four-cap/free-only extra/rank; highest fully-three-star sweep; two single summons/day and real-result accounting; ad counts/cooldowns; owned/manual reply separation; manual UI yielding; fast continuation without native counter changes passed.')
