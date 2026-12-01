from check_daily import *
import check_daily as d
from copy import deepcopy
N=1795048684;OLD_DUE=1795075201;GLOBAL=N+7200
LIST={'type':next(0x02000001+i for i,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='DungeonWindow')}
def S(phase=0,now=N):
 s=dict(BASE)
 for k,v in dict(service_turn=0,adventure_phase=phase,summon_day=BASE[K('day')],farm20_due=now+600,manor_check46=now).items():s[K(k)]=str(v)
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
 s[K('reset30')+' ; 42']=str(GLOBAL)
 for typ in range(1,5):s['egskip_daily44_trial_due_'+str(typ)+' ; 42']=str(OLD_DUE)
 s['egskip81_ad_no_way_40034 ; 42']=str(OLD_DUE)
 return s
def codes(a):return [int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def tick(phase,typ=1,left=0,ad=0,seconds=1800,s=None,now=N,view=LIST):
 data={'DailyTrialData':{0x4003aee:{'TrialType':typ,'LeftSweepNum':left,'LeftAdNum':ad,'NextRecoverLeftSec':seconds,'AdId':99}}}
 return run(ON,store=s if s is not None else S(phase,now),now=now,top=view,extra=data)
# Historical fixture uses pre-update tokens; execute only against its original baseline.
if len(p.net.mdtables.MethodDef.rows)==34886:
 # Exact user time/deadlines against the actual shipped 0.88 image.
 oldp=dnfile.dnPE(str(r/'build/runtime_v88.dll'));oldm=json.loads((r/'build/runtime_manifest_v88.json').read_text());saved=d.p,d.manifest,d.rows
 try:
  d.p=oldp;d.manifest=oldm;d.rows={x['original_rva']:x for x in oldm['methods']};d.method.cache_clear()
  for typ in range(1,5):
   a,_=tick((typ-1)*2,typ);assert not codes(a),a
  print('88 reproduced: exact uploaded four deadlines prevent every trial query before 16:00:01',flush=True)
 finally:d.p,d.manifest,d.rows=saved;d.method.cache_clear()

for typ in range(1,5):
 query=(typ-1)*2;claim=query+1
 a,s=tick(query,typ);assert codes(a)==[37003] and a[0][1]['TrialType']==typ,a
 assert s['egskip81_ad_no_way_40034 ; 42']==str(OLD_DUE)
 # Existing sweep and ad reward requests remain unchanged.
 a,_=tick(claim,typ,left=2);assert codes(a)==[37005],a
 a,_=tick(claim,typ,ad=1);assert codes(a)==[31610],a
 # A real function-specific countdown wins over the unrelated global day.
 a,s=tick(claim,typ,seconds=1800);key=K('trial_due47_'+str(typ))+' ; 42'
 assert not a and s[key]==str(N+1801),(typ,a,s.get(key))
 for now in [N+100,N+1800,N+1802]:
  fresh=S(query,now);fresh[key]=s[key];a,_=tick(query,typ,s=fresh,now=now)
  assert (37003 in codes(a))==(now>N+1801),(typ,now,a)
 # A zero clock gets exactly one native refresh, then a new authoritative query.
 a,s=tick(claim,typ,seconds=0);assert codes(a)==[37007] and s[K('pending')]=='trial_refresh89',a
 before=deepcopy(s);_,wrong=run(ON,rv=0x5ca33,store=deepcopy(s),now=N+1,reply={'TrialType':typ%4+1});assert wrong[K('pending')]=='trial_refresh89'
 _,s=run(ON,rv=0x5ca33,store=s,now=N+1,reply={'TrialType':typ});assert s[K('pending')]=='' and s[K('adventure_phase')]==str(query)
 s[K('service_turn')]='0';a,s=tick(query,typ,seconds=0,s=s,now=N+1);assert codes(a)==[37003],a
 # If the server still returns no quota/clock, do not loop refresh or claim.
 s[K('pending')]='';s[K('adventure_phase')]=str(claim);s[K('service_turn')]='0'
 a,s=tick(claim,typ,seconds=0,s=s,now=N+2);assert not a and s[key]==str(N+62),(typ,a,s.get(key))
 # A mismatched response cannot cache terminal completion.
 a,s=tick(claim,typ%4+1);assert not a and s[key]==str(N+60),(typ,a,s.get(key))
print('89 PASS: old cache ignored once, normal/ad commands retained, own-clock wait/restart/expiry, refresh->matching ACK->requery, unchanged-server backoff and wrong-type protection',flush=True)
# A real quota response invalidates only its trial's previous cached wait.
s=S();s[K('trial_due47_2')+' ; 42']=str(N+5000)
h=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_37004');new=next(m.row.Rva for m in h.MethodList if str(m.row.Name)=='Run');rv=next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==new)
_,s=run(ON,rv=rv,store=s,now=N,reply={'TrialType':2,'LeftSweepNum':1,'LeftAdNum':0,'NextRecoverLeftSec':500})
assert s[K('trial_due47_2')+' ; 42']=='0' and s['egskip81_ad_no_way_40034 ; 42']==str(OLD_DUE)
assert any('试炼真实回包' in str(v) for v in s.values())
print('89 PASS: authoritative quota response wakes its own cache and is exported; ad completion records untouched',flush=True)
