from check_daily import *
import check_daily as d
from copy import deepcopy
N=1728000000;D=N+7200
T=lambda n:next(0x02000001+j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==n)
LIST={'type':T('DungeonWindow')};DETAIL={'type':T('DungeonDetailWindow')}
def S(phase,now=N):
 s=dict(BASE)
 for k,v in dict(service_turn=0,adventure_phase=phase,summon_day=BASE[K('day')],farm20_due=now+600,manor_check46=now).items():s[K(k)]=str(v)
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
 s[K('reset30')+' ; 42']=str(D if now<D else D+86400)
 return s
def codes(a):return [int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def tick(phase,typ=1,left=2,ad=1,view=LIST,s=None,now=N):
 data={'DailyTrialData':{0x4003aee:{'TrialType':typ,'LeftSweepNum':left,'LeftAdNum':ad,'AdId':99}}}
 return run(ON,store=s if s is not None else S(phase,now),now=now,top=view,extra=data)
# Actual shipped 0.87 reproduces the list-only blockade, without fabricating a timeout.
oldp=dnfile.dnPE(str(r/'build/runtime_v87.dll'));oldm=json.loads((r/'build/runtime_manifest_v87.json').read_text());saved=d.p,d.manifest,d.rows
try:
 d.p=oldp;d.manifest=oldm;d.rows={x['original_rva']:x for x in oldm['methods']};d.method.cache_clear()
 for typ in range(1,5):
  for phase in [(typ-1)*2,(typ-1)*2+1]:
   a,_=tick(phase,typ);assert not codes(a),('87 list should block',typ,phase,a)
 print('87 reproduced: all four trial queries/claims stop solely because the list is open',flush=True)
finally:d.p,d.manifest,d.rows=saved;d.method.cache_clear()
for typ in range(1,5):
 query=(typ-1)*2;claim=query+1
 a,s=tick(query,typ);assert codes(a)==[37003] and a[0][1]['TrialType']==typ,(typ,a)
 a,s=tick(claim,typ);assert codes(a)==[37005] and a[0][1]['TrialType']==typ,(typ,a)
 a,s=tick(claim,typ,left=0,ad=1);assert codes(a)==[31610],(typ,a)
 # Detail is a manual ownership boundary, not a reason to mark the day complete.
 for phase in [query,claim]:
  a,s=tick(phase,typ,view=DETAIL);assert not a and s.get(K('trial_due47_'+str(typ))+' ; 42') is None,(typ,phase,a)
 # Only an actual exhausted snapshot records completion until the server reset.
 a,s=tick(claim,typ,left=0,ad=0);assert not a
 daykey=K('trial_due47_'+str(typ))+' ; 42';assert s[daykey]==str(D),(typ,s)
 for now in [N+3601,D-1,D+1]:
  again=S(query,now);again[daykey]=str(D)
  a,_=tick(query,typ,s=again,now=now);assert (37003 in codes(a))==(now>D),(typ,now,a)
 # Missing/mismatched data must never be marked as fixed daily completion.
 a,s=tick(claim,typ%4+1,left=0,ad=0);assert s.get(daykey)!=str(D)
# Owned native data replies keep their update but cannot open any foreground window.
x,b,_,_=method(next(x['original_rva'] for x in manifest['methods'] if any(str(t.TypeName)=='Handler_37004' and any(m.row.Rva==x['new_rva'] and str(m.row.Name)=='Run' for m in t.MethodList) for t in p.net.mdtables.TypeDef.rows)))
changed=[i for i in b.instructions if i.offset>=b.header_size+x['changed_start']]
for i in changed:
 v=getattr(i.operand,'value',0)
 if i.opcode.name=='call' and v>>24==43:assert 'Open' not in str(p.net.mdtables.MethodSpec.rows[(v&0xffffff)-1].Method.row.Name)
print('88 PASS: four list-page query/sweep/ad paths continue; detail yields without false completion; exhausted day stays silent until reset; owned reply opens no foreground page',flush=True)
