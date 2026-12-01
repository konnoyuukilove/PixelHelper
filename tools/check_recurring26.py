from check_daily import *
N=1728000000
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def state(phase=0,**kw):
 s=dict(BASE);s[K('service_turn')]='0';s[K('adventure_phase')]=str(phase);s[K('summon_day')]=s[K('day')]
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def tick(s,now=N,extra=None,card=True):
 # Isolate the service under test, while running its production scheduling IL.
 s[K('service_turn')]='0';s[K('manor_check46')]=str(now)
 for k in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+30)
 return run(ON,store=s,now=now,extra=extra,card=card)
# Both mine resource routes repeatedly query actual native counts; three claims, then stop.
for phase,item in [(20,1026),(22,1039)]:
 s=state(phase);count=0
 for used in range(4):
  a,s=tick(s);assert codes(a)==[36901] and a[0][1]['ItemId']==item
  _,s=run(ON,rv=0x6b724,store=s,reply={'ItemIdList':[item]});assert s[K('pending')]=='' and s[K('mine_ad_ready26')]==str(N) and s[K('reply_bg')]=='1'
  a,s=tick(s,extra={'ResNotEnoughData':{'Way':{'Type':2,'BuyTime':used,'MaxBuyTime':3}}})
  if used==3:assert not a;break
  assert codes(a)==[36903] and a[0][1].get('ItemId',a[0][1].get(0x06002e0f))==item and a[0][1].get('Type',a[0][1].get(0x06002e11))==2
  _,s=run(ON,rv=0x6b7e0,store=s,reply={'WayItemInfo':{'Type':2,'BuyTime':used+1,'MaxBuyTime':3}})
  assert s[K('pending')]=='' and s[K('mine_ad_ready26')]=='0';count+=1
 assert count==3
 # Counts reset in the same server day: resume after hourly recheck, without a daily-done flag.
 s[K('adventure_phase')]=str(phase);a,s=tick(s,now=N+3601);assert codes(a)==[36901]
 _,s=run(ON,rv=0x6b724,store=s,now=N+3601,reply={'ItemIdList':[item]})
 a,s=tick(s,now=N+3601,extra={'ResNotEnoughData':{'Way':{'Type':2,'BuyTime':0,'MaxBuyTime':3}}});assert codes(a)==[36903]
 assert s[K('day')]==BASE[K('day')]
# ItemIdList is inventory packages, not a response resource echo.
s=state(21,mine_ad_item26=1026);s[K('pending')]='mine_ad_data26'
_,s=run(ON,rv=0x6b724,store=s,reply={'ItemIdList':[1039]});assert s[K('pending')]=='' and s[K('mine_ad_ready26')]==str(N) and s[K('reply_bg')]=='1'
# Ad-only claim: missing entitlement or exhausted quota produces no purchase request.
for used,maximum,card in [(3,3,True),(0,0,True),(0,3,False)]:
 a,_=tick(state(21,mine_ad_item26=1026,mine_ad_seen26=1026,mine_ad_ready26=N),card=card,extra={'ResNotEnoughData':{'Way':{'Type':2,'BuyTime':used,'MaxBuyTime':maximum}}});assert not a
# A reply with no observed count progression backs off and re-queries; it is not treated as a completed quota.
s=state(20,mine_ad_item26=1026,mine_ad_buy26=1);s[K('pending')]='mine_ad_claim26'
_,s=run(ON,rv=0x6b7e0,store=s,reply={'WayItemInfo':{'Type':2,'BuyTime':1,'MaxBuyTime':3}});assert s[K('mine_ad_due26_20')]==str(N+60)
# God and mine share a protocol, but cannot reuse each other's cached obtain-way counts.
s=state(mine_ad_item26=1026,access_ready=N);s[K('pending')]='mine_ad_data26'
_,s=run(ON,rv=0x6b724,store=s,reply={'ItemIdList':[1026]});assert s[K('access_ready')]=='0'
s=state();s[K('pending')]='access_data'
_,s=run(ON,rv=0x6b724,store=s,reply={'ItemIdList':[40066]});assert s[K('access_ready')]==str(N) and s[K('pending')]==''
# Attribute tower: 2 -> 1 -> 0, requery after each acknowledgement, no assumed daily completed flag.
s=state(18);draws=0
for left in [2,1,0]:
 a,s=tick(s);assert codes(a)==[33201]
 _,s=run(ON,rv=0x5cce0,store=s,reply={'LeftAdTime':left,'MaxAdTime':2,'AdId':777});assert s[K('reply_bg')]=='1'
 a,s=tick(s)
 if left==0:assert not a;break
 assert codes(a)==[31610] and a[0][1]['Ad']==777
 _,s=run(ON,rv=0x579f5,store=s,reply={'Ad':777});assert s[K('pending')]=='';draws+=1
assert draws==2
# Late tower replies are silent; an actual native manual query releases that ownership.
s=state(tower_owner26=1);s[K('pending')]='coin20_data'
_,s=run(ON,rv=0x5cce0,store=s,reply={'LeftAdTime':2,'AdId':777});assert s[K('reply_bg')]=='1' and s[K('pending')]=='coin20_data'
_,s=run(ON,rv=0x45400,store=s);_,s=run(ON,rv=0x5cce0,store=s,reply={'LeftAdTime':2,'AdId':777});assert s[K('reply_bg')]=='0'
# Coins: use the real server refresh endpoint even if it arrives before the 30s fallback.
s=state(coin20_phase=0,count=10);s[K('pending')]='coin20_data'
_,s=run(ON,rv=0x5cfa0,store=s,reply={'LeftRefreshSec':5});assert s[K('coin_due26')]==str(N+5)
s[K('coin20_phase')]='0';s[K('service_turn')]='4'
a,s=run(ON,store=s,now=N+4);assert not a
s[K('afk_check')]=str(N+5);s[K('service_turn')]='4';a,s=run(ON,store=s,now=N+5);assert codes(a)==[34801]
# Three replenishments in one day, including a diamond-cost tier after free claims, remain claimable.
for now in [N,N+3600,N+7200]:
 s=state(coin20_phase=1,coin20_at=now);s[K('service_turn')]='4'
 for k in ['quick_check','friend_check','afk_check','farm20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+30)
 a,s=run(ON|8388608,store=s,now=now,diamonds=100,extra={'ExchangeCoinData':{'list':[{'id':2,'left':1,'price':20,'type':0}]}});assert codes(a)==[34803]
 _,s=run(ON,rv=0x5d028,store=s,now=now,reply={'id':2});assert s[K('coin20_phase')]=='0' and s[K('coin20_at')]=='0' and s[K('day')]==BASE[K('day')]
print('V26 production IL: three native-count mine claims on both resource routes; exhaustion, same-day reset/recheck, mismatched replies, no-progress backoff and God-route cache isolation; two attribute-tower claims, late silent/manual ownership; server-timed and repeated same-day paid coin exchanges passed.')

# Keep the SAME scheduler store through three server replenishments in the SAME day.
s=state();s[K('coin20_at')]='0';total=0
for now in [N,N+3600,N+7200]:
 for claim_id,lefts in [(1,[1,1]),(2,[0,1]),(None,[0,0])]:
  for k in ['quick_check','friend_check','afk_check','farm20_at']:s[K(k)]=str(now)
  s[K('farm20_due')]=str(now+30);s[K('service_turn')]='4';s[K('phase')]='16'
  a,s=run(ON,store=s,now=now);assert codes(a)==[34801],(now,claim_id,a)
  _,s=run(ON,rv=0x5cfa0,store=s,now=now,reply={'LeftRefreshSec':3600})
  s[K('service_turn')]='4';s[K('phase')]='16'
  offers=[{'id':j+1,'left':lefts[j],'price':j*20,'type':0} for j in range(2)]
  a,s=run(ON|8388608,store=s,now=now,extra={'ExchangeCoinData':{'list':offers}})
  if claim_id is None:assert not a;continue
  assert codes(a)==[34803] and a[0][1].get('ExchangeId',a[0][1].get(0x06002232))==claim_id
  _,s=run(ON,rv=0x5d028,store=s,now=now,reply={'id':claim_id});total+=1
 assert s[K('day')]==BASE[K('day')]
assert total==6
print('V26 same-store three-refresh regression: six free/diamond coin exchanges completed while preserving one server-day identity; no once-per-day latch.')

# The same attribute-tower worker accepts replenished counts later in the same day.
s[K('adventure_phase')]='18';a,s=tick(s,now=N+9000);assert codes(a)==[33201]
_,s=run(ON,rv=0x5cce0,store=s,now=N+9000,reply={'LeftAdTime':2,'MaxAdTime':2,'AdId':777})
a,s=tick(s,now=N+9000);assert codes(a)==[31610] and s[K('day')]==BASE[K('day')]
print('V26 attribute-tower replenishment remains eligible in the same server day.')

# User now limits normal AFK to ten successful claims per server day.
s=state(count=10,budget=10);s[K('service_turn')]='4';a,s=run(ON,store=s,seconds=61);assert not a
# An uncertain AFK operation backs off, then re-queries real server time before another claim.
s=state(count=9);s[K('pending')]='afk';s[K('sent')]=str(N-15)
_,s=run(ON,store=s);assert s[K('pending')]=='' and s[K('afk_need26')]=='1' and s[K('afk_retry26')]==str(N)
s[K('service_turn')]='4';s[K('phase')]='16';a,s=run(ON,store=s,seconds=61);assert not a
for k in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(k)]=str(N+60)
s[K('farm20_due')]=str(N+90);s[K('service_turn')]='4'
a,s=run(ON,store=s,seconds=61,now=N+60);assert a[0][0]=='afk_data'
print('V26 normal AFK stops at ten successful claims; failed/unconfirmed work backs off and requires a fresh server snapshot rather than a daily stop.')
