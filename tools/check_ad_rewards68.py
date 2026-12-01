from check_daily import *
from copy import deepcopy
N=1728000000
B='egskip68_'
def S(**kw):
 s=dict(BASE);s.update({K('service_turn'):'7',K('farm20_due'):str(N+600),K('manor_check46'):str(N)})
 for k,v in kw.items():s[B+k]=str(v)
 s[K('reset30')+' ; 42']=str(N+3600)
 return s

def tick(s=None,configs=None,way=None,at=None,card=True,top=None,mail=None,**kwargs):
 s=S() if s is None else s
 if at is None:
  at=int(s.get('_test_now81',N))
  if int(s.get(B+'ad_phase68',0))==0:at=max(at,int(s.get('egskip81_ad_query_due',0)))
 s[K('service_turn')]='7';s[K('manor_check46')]=str(at)
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(at)
 s[K('farm20_due')]=str(at+600)
 extra={'ResourceTipsListConfig':dict(enumerate(configs if configs is not None else [{0x04000247:1002}])), 'ResNotEnoughData':{'Way':way,0x4003f9d:int(s.get(B+'ad_item68',1002))}}
 extra['CommonADExchangeConfig']={k:{0x04000273:v[0x04000247]} for k,v in extra['ResourceTipsListConfig'].items()}
 extra.update(kwargs.pop('extra',{}))
 a,s=run(ON,store=s,now=at,card=card,top=top,extra=extra,mail=mail,**kwargs);s['_test_now81']=str(at);return a,s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef if str(t.TypeName)=='Handler_'+str(n))
 return next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in t.MethodList if str(m.row.Name)=='Run'))
def ack(s,code,reply,at=None):
 at=int(s.get('_test_now81',N)) if at is None else at
 a,s=run(ON,rv=rv(code),store=s,reply=reply,now=at);s['_test_now81']=str(at);return a,s
def codes(a):return [int(n.rsplit('_',1)[1]) for n,m in a if n.rsplit('_',1)[-1].isdigit()]
def way(used=0,maxnum=3,cd=0,typ=2):return {'Type':typ,'BuyTime':used,'MaxBuyTime':maxnum,'Param2':cd}
# The gold resource ad route was absent in 0.67; dynamic config must find it.
a,s=tick();assert codes(a)==[36901] and a[0][1].get('ItemId',a[0][1].get(0x06002e0f))==1002,a
# ItemIdList contains consumable PACK ids, not the queried resource; do not
# reject a legitimate gold ad response because a usable gold package exists.
_,s=ack(s,36902,{'ItemIdList':[400099],'WayItemList':[way()]})
a,s=tick(s,way=way());assert codes(a)==[36903] and a[0][1].get('Type',a[0][1].get(0x06002e11))==2 and a[0][1].get('ItemId',a[0][1].get(0x06002e0f))==1002,a
# Matching progress re-queries the remaining count. Three successful grants,
# then no more queries until the real server reset, including process restart.
for used in range(1,4):
 _,s=ack(s,36904,{'WayItemInfo':way(used)})
 a,s=tick(s,way=way(used))
 if used==3:
  assert 36901 not in codes(a) and 36903 not in codes(a),(used,a)
  continue
 assert codes(a)==[36901],(used,a)
 _,s=ack(s,36902,{'ItemIdList':[400099],'WayItemList':[way(used)]})
 a,s=tick(s,way=way(used))
 assert codes(a)==([36903] if used<3 else []),(used,a)
 if a:assert a[0][1].get('Type',a[0][1].get(0x06002e11))==2
assert s[B+'resource_due_1002 ; 42']==str(N+3600)
restored={k:v for k,v in s.items() if k.startswith(B+'resource_due_')};ss=S();ss.update(restored)
a,ss=tick(ss,at=N+50);assert 36901 not in codes(a),a
# A successful command ACK can precede a stale query snapshot. Retain the
# comparison window across that re-query instead of treating old counts as new.
s=S(ad_phase68=1,ad_item68=1002,ad_ready68=N)
a,s=tick(s,way=way());assert codes(a)==[36903]
_,s=ack(s,36904,{'WayItemInfo':way(1)})
a,s=tick(s);assert codes(a)==[36901]
_,s=ack(s,36902,{'ItemIdList':[],'WayItemList':[way(0)]})
a,s=tick(s,way=way(0));assert 36903 not in codes(a) and s[B+'resource_due_1002 ; 42']==str(int(s.get('_test_now81',N))+60),(a,s)
# The screenshot's 54s cooldown is honored, and not extended on each scan.
s=S(ad_phase68=1,ad_item68=1002,ad_ready68=N)
a,s=tick(s,way=way(1,3,54));assert 36903 not in codes(a) and s[B+'resource_due_1002 ; 42']==str(N+54),(a,s)
ss=S();ss.update({k:v for k,v in s.items() if k.startswith(B+'resource_due_')})
a,ss=tick(ss,at=N+53);assert 36901 not in codes(a),a
ss=S();ss.update({k:v for k,v in s.items() if k.startswith(B+'resource_due_')})
a,ss=tick(ss,at=N+54);assert codes(a)==[36901],a
# Unknown/new resource ids are discovered; old specialized ad routes are not
# double-enqueued, absent ads and paid ways do not cause a purchase.
for ident in [1001,1002,777777]:
 a,s=tick(configs=[{0x04000247:ident}]);assert codes(a)==[36901] and a[0][1]['ItemId']==ident
for typ in [1,3,4]:
 s=S(ad_phase68=1,ad_item68=1002,ad_ready68=N);a,s=tick(s,way=way(typ=typ));assert 36903 not in codes(a)
for ident in [1026,1039,40066]:
 a,s=tick(configs=[{0x04000247:ident}]);assert 36901 not in codes(a),a
assert not tick(card=False)[0]
# Empty/no-progress claims never authorize a repeated spend; a different type
# does not acknowledge our ad. Another pending family stays exclusive.
s=S(ad_phase68=1,ad_item68=1002,ad_ready68=N);a,s=tick(s,way=way());_,s=ack(s,36904,{'WayItemInfo':way(0)})
a,s=tick(s);assert 36903 not in codes(a) and s[B+'resource_due_1002 ; 42']==str(N+60)
s=S(ad_phase68=1,ad_item68=1002,ad_ready68=N);a,s=tick(s,way=way());_,s=ack(s,36904,{'WayItemInfo':way(1,typ=1)});assert s[K('pending')]=='ad_claim68'
s=S();s[K('pending')]='farm_change';s[K('sent')]=str(N);assert not tick(s)[0]
for name in ['ResNotEnoughWindow','CommonADExchangeWindow']:
 token=next(j+0x2000001 for j,t in enumerate(p.net.mdtables.TypeDef) if str(t.TypeName)==name)
 assert not tick(top={'type':token})[0]
# Only unclaimed ad mail with actual attachments. No package-use request.
base={'MailId':99,'state':0,'ad':1,'items':[{'Id':1002,'Num':10000}]}
s=S(ad_phase68=2);a,s=tick(s,configs=[],mail=[base]);assert codes(a)==[31702] and a[0][1]['MailId']==99,a
_,s=ack(s,31703,{'MailId':100});assert s[K('pending')]=='ad_mail68'
_,s=ack(s,31703,{'MailId':99});assert s[K('pending')]==''
for change in [{'state':1},{'ad':0},{'items':[]}]:
 a,s=tick(S(ad_phase68=2),configs=[],mail=[dict(base,**change)]);assert 31702 not in codes(a),a
# AdTask marker is mandatory; ordinary unfinished rows never get ad claims.
for field,kind,want in [(0x4003fe2,'task_daily',32020),(0x4003fe9,'task_main',32007)]:
 for admarked in [0,1]:
  s=S();s[K('service_turn')]='4';s[K('phase')]='3'
  data={0x4003fe2:[],0x4003fe4:[],0x4003fe9:[]};data[field]=[{'id':77,'state':0,'AdTask':admarked}]
  a,s=run(ON,store=s,extra={'TaskData':data});assert (want in codes(a))==bool(admarked),(kind,admarked,a)
  if admarked:
   s[K('pending')]='';s[K('phase')]='3';s[K('service_turn')]='4'
   a,s=run(ON,store=s,extra={'TaskData':data});assert want not in codes(a),a
# Summon worker uses only the native advertising quote, never tokens/diamonds.
for quote in [0,1,2]:
 s=S(ad_phase68=4,ad_summon_ready68=N)
 a,s=tick(s,configs=[],extra={'SummonData':{'SingleSummonType':quote}});assert (33503 in codes(a))==(quote==1),(quote,a)
print('AdRewards68: config-discovered gold/new resources; three-claim quota; 54-second CD; durable completion; inventory-package response semantics; paid/manual/no-card exclusions; ACK progress/type guards; ad mail; AdTask-marked daily/main rewards; summon ad-only quote passed')

# Keep the inventory tied to the exact native bytes whose callers were audited.
import hashlib,json
inventory=json.loads((r/'build/ad_audit68.json').read_text())
assert inventory['native_sha256']==hashlib.sha256((r/'build/original.dll').read_bytes()).hexdigest()
assert len(inventory['sites'])==21 and inventory['reward_sites']==18
print('Exact native client inventory: 18 reward call sites accounted for; reroll and hint calls kept separate')

for at in [N+1,N+60,N+1800,N+3599]:
 ss=S();ss[B+'resource_due_1002 ; 42']=str(N+3600)
 a,ss=tick(ss,at=at);assert 36901 not in codes(a) and 36903 not in codes(a)
ss=S();ss[K('reset30')+' ; 42']=str(N+90000);ss[B+'resource_due_1002 ; 42']=str(N+3600)
a,ss=tick(ss,at=N+3600);assert codes(a)==[36901]
print('V78 ads: exhausted ACK persists across restart until server reset, next day resumes')
