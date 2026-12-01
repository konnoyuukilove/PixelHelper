from check_daily import *
from copy import deepcopy
N=1728000000;D=N+7200
codes=lambda a:[int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S():
 s=dict(BASE);s[K('reset30')+' ; 42']=str(D);s['egskip68_ad_summon_due68 ; 42']=str(D);return s
def tick(s,now=N,cfg=None):
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+1000);s[K('service_turn')]='7'
 # Navigation hints exist for thousands of resources; none declares ad eligibility.
 nav={i:{0x04000247:40000+i,0x04000248:[1]} for i in range(1000)}
 return run(ON,store=s,now=now,extra={'ResourceTipsListConfig':nav,'CommonADExchangeConfig':cfg or {},'ResNotEnoughData':{'Way':None,0x4003f9d:int(s.get('egskip68_ad_item68',0))}})
s=S()
for i in range(3):
 a,s=tick(s,N+i*301);assert 36901 not in codes(a),(a,s)
# Only a concrete ad-config reward item is queried; navigation entry40047 never is.
s=S();cfg={1:{0x04000273:1002}}
a,s=tick(s,cfg=cfg);assert codes(a)==[36901] and s['egskip68_ad_item68']=='1002',a
_,s=run(ON,rv=0x6b724,store=s,now=N,reply={'ItemIdList':[],'WayItemList':[]})
a,s=tick(s,N+1,cfg=cfg);assert not a and s['egskip68_resource_due_1002 ; 42']==str(D)
for when in [N+60,N+3600,D-1]:
 # A restarted worker retains only durable per-role completion, with the same real config.
 ss=S();ss['egskip68_resource_due_1002 ; 42']=str(D)
 a,_=tick(ss,when,cfg);assert 36901 not in codes(a)
# Missing ad config cannot fall back to the unrelated obtain-way catalog.
a,_=tick(S(),cfg={});assert 36901 not in codes(a)
print('83 PASS: 1000 navigation-only resources cause ZERO ad probes; only real ad-exchange item queried; negative/exhausted cached to reset across restart; no catalog fallback')
