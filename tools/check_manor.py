from check_daily import *
def state17(phase=0,**values):
 s=dict(BASE);s[K('service_turn')]='1';s[K('worker_at')]='0';s[K('worker_phase')]=str(phase)
 for k,v in values.items():s[K(k)]=str(v)
 return s
def check(phase=0,ex=None,inv=None,**values):
 acts,s=run(ON,store=state17(phase,**values),extra=ex,inventory=inv)
 return [(int(n.rsplit('_',1)[1]),m) for n,m in acts],s
now=1728000000
farm={0x4003b63:{'IsMyFarm':True,0x4003b59:[]},0x4003b71:[],0x4003b75:{0x04000569:900,0x0400056a:901,0x0400056c:902}}
assert check(0)[0][0][0]==38401
for state,code in [(4,38407),(6,38408)]:
 farm[0x4003b63][0x4003b59]=[{'FarmlandId':7,'FarmlandState':state}]
 a,s=check(1,{'FarmData':farm},farm_ready=now);assert a[0][0]==code and a[0][1]['FarmlandId']==7
# Do not touch another player's farm.
farm[0x4003b63]['IsMyFarm']=False;assert check(1,{'FarmData':farm},farm_ready=now)[0]==[];farm[0x4003b63]['IsMyFarm']=True
farm[0x4003b63][0x4003b59]=[{'FarmlandId':7,'FarmlandState':1}]
a,s=check(1,{'FarmData':farm,'FarmController':{'Seeds':[{'Id':1},{'Id':2}]}},{1:0,2:5},farm_ready=now);assert a[0][0]==38405 and a[0][1]['SeedId']==2
# Full-duration thresholds, small first, no oversized fertilizer on a shorter crop.
for left,inv,expected in [(7200,{901:9,900:9},(900,1)),(5400,{901:9,900:9},(900,1)),(3599,{901:9,900:9},(900,1)),(1800,{901:9,900:9},(900,1)),(1799,{901:9,900:9},None),(10000,{901:1,900:9},(900,1)),(1800,{901:9,900:0},None),(3600,{901:0,900:9},(900,1)),(3600,{901:9,900:0},(901,1))]:
 farm[0x4003b63][0x4003b59]=[{'FarmlandId':7,'FarmlandState':3,'LeftSec':left}]
 a,s=check(1,{'FarmData':farm},inv,farm_ready=now)
 assert (a[0][1]['FertilizerId'],a[0][1]['FertilizerNum'])==expected if expected else a==[],(left,a)
farm[0x4003b63][0x4003b59][0]['LeftSec']=1801
assert check(1,{'FarmData':farm},{900:10},farm_ready=now-1)[0][0][1]['FertilizerNum']==1
assert check(0,farm_batch=36)[0]==[] and check(0,farm_batch=36)[1][K('worker_phase')]=='2'
assert check(2)[0][0][0]==39001
cat={0x4003a36:2,0x4003a39:10,0x4003a3d:[]}
assert check(3,{'CatSpriteData':cat},cat_ready=now)[0][0][0]==39004
cat[0x4003a36]=0
a,s=check(3,{'CatSpriteData':cat,'FarmData':farm,'CatSpriteController':{'Formula':[5,600]}},cat_ready=now);assert a[0][0]==39003 and a[0][1]['FormulaId']==5 and a[0][1]['Num']==10
cat[0x4003a36]=1;assert check(3,{'CatSpriteData':cat},cat_ready=now)[0]==[]
for phase,typ in [(4,4),(6,5)]:assert check(phase)[0][0][1]['ShopType']==typ
base={'Unlocked':True,'LeftBuyNum':1,'MaxBuyNum':1,'BuyId':88,'ItemInfo':{'Id':902},'Consume':{'Id':1001,'Num':0}}
for price,currency,owned,allowed in [(0,1001,0,True),(200000,1002,200000,True),(200000,1002,199999,False),(1,1001,999999,False),(1,40066,9999,False)]:
 item=dict(base,Consume={'Id':currency,'Num':price});ex={'GuildData':{'ShopType':4,'ShopItemList':[item]}}
 a,_=check(5,ex,{currency:owned},town_ready=now,town_type=4);assert bool(a)==allowed,(price,currency,a)
 if a:assert a[0][0]==36403 and a[0][1]['BuyNum']==1
for change in [{'Unlocked':False},{'LeftBuyNum':0}]:
 item=dict(base,**change);assert check(5,{'GuildData':{'ShopType':4,'ShopItemList':[item]}},town_ready=now,town_type=4)[0]==[]
for seed,maxnum,left,allowed in [(902,2,2,True),(903,2,2,False),(902,999,2,False),(902,2,0,False)]:
 item=dict(base,ItemInfo={'Id':seed},MaxBuyNum=maxnum,LeftBuyNum=left,Consume={'Id':999,'Num':150})
 a,_=check(7,{'GuildData':{'ShopType':5,'ShopItemList':[item]},'FarmData':farm},{999:150},town_ready=now,town_type=5)
 assert bool(a)==allowed,(seed,maxnum,left,a)
# A sea chest is independent from remaining draw count and regular daily phase.
a,s=check(0,sea_ready=1,known_sea=101,sea_until=now+3600,sea_box_count=3,sea_box_max=3,sea_left=0)
assert a[0][0]==34234 and a[0][1]['ActyId']==101 and s[K('expect_id')]=='101'
# A matching reply clears the shared lock and rearms live observations.
s=state17();s.update({K('pending'):'sea_box',K('expect_id'):'101',K('known_sea'):'101'})
_,s=run(ON,rv=0x53f40,store=s,reply={'ActyId':101,'CurBoxNum':0});assert s[K('pending')]=='' and s[K('sea_ready')]=='1'
pack={'State':0,'Price':'','PackId':9};mod={'ModId':3,'LeftSec':now+1000,'PackList':[pack]};chain={0x4003a68:100,0x4003a69:now+1000,0x4003a6a:[mod]}
a,s=check(0,{'ChainPackData':chain},chain_ready=1);assert a[0][0]==34259
pack['Price']='160';assert check(0,{'ChainPackData':chain},chain_ready=1)[0][0][0]==38401
print('V17 production IL: harvesting/picking/sowing; foreign-farm protection; fertilizer time/inventory boundaries; worker fairness; cat start/collect/wait; free/gold/diamond/locked/sold-out shop gates; daily contract seed; live sea chest and free activity pack passed.')
