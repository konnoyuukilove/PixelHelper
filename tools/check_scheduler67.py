from check_daily import *
from copy import deepcopy
N=1728000000

def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s

def tick(s,now=N,**kwargs):
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
 return run(ON,store=s,now=now,**kwargs)
farm={0x4003b63:{'IsMyFarm':True,0x4003b59:[dict(FarmlandId=7,FarmlandState=3,LeftSec=1810,PlantId=111,TotalSec=7200)]},0x4003b71:[],0x4003b75:{0x04000569:900,0x0400056a:901}}
# Original global farm20 query kept worker_phase=6; ack routed into a shop
# request forbidden by the farm's own lease. Replay that real two-step path.
s=S(farm20_at=0,farm20_due=0,worker_phase=6,service_turn=2,manor_check46=N)
a,s=tick(s,extra={'FarmData':farm});assert a[0][0].endswith('_38401'),a
handler=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_38402')
ackrv=next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in handler.MethodList if str(m.row.Name)=='Run'))
_,s=run(ON,rv=ackrv,store=s,extra={'FarmData':farm},reply={})
a,s=tick(s,now=N+1,extra={'FarmData':farm},inventory={900:10,901:10})
assert len(a)==1 and a[0][0].endswith('_38406'),('farm lease deadlock',a,s.get(K('worker_phase')),s.get(K('serial_family47')))
print('Scheduler67: global manor query resumes correct crop phase without 180-second owner deadlock')
# Recover an already stranded lease after updating without resending the query.
s=S(farm20_at=N,farm20_due=N+600,worker_phase=6,service_turn=2,serial_family47='farm_data',serial_lane47=1,serial_started47=N-20,manor_check46=N,farm_ready=N)
a,s=tick(s,extra={'FarmData':farm},inventory={900:10});assert len(a)==1 and a[0][0].endswith('_38406'),a
# Pending commands, including unrelated daily ones, always block a second send.
for pending in ['farm_change','world_fight','shop_supply']:
 s=S(fast_only=1,pending=pending,sent=N,worker_phase=6,farm20_due=N+600,manor_check46=N)
 a,s=tick(s,extra={'FarmData':farm},inventory={900:10,901:10});assert not a,(pending,a)
# After receiving a real ack, unchanged trial counts must not re-send a claim.
for typ in range(1,5):
 phase=(typ-1)*2+1
 data=dict(TrialType=typ,LeftSweepNum=2,LeftAdNum=1,AdId=99)
 s=S(service_turn=0,adventure_phase=phase,summon_day=BASE[K('day')],farm20_due=N+600,manor_check46=N)
 a,s=tick(s,extra={'DailyTrialData':{0x4003aee:data}});assert len(a)==1 and a[0][0].endswith('_37005'),a
 h=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_37006')
 rv=next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in h.MethodList if str(m.row.Name)=='Run'))
 _,s=run(ON,rv=rv,store=s,reply={'TrialType':typ})
 # Query reply restores the phase that uses authoritative counts.
 s.update({K('service_turn'):'0',K('adventure_phase'):str(phase)})
 a,s=tick(s,extra={'DailyTrialData':{0x4003aee:data}})
 assert not a and s.get(K('trial_due47_'+str(typ)))==str(N+300),(typ,a,s)
 # Real progress permits the remaining claim; no false daily completion.
 s=S(service_turn=0,adventure_phase=phase,summon_day=BASE[K('day')],farm20_due=N+600,manor_check46=N)
 a,s=tick(s,extra={'DailyTrialData':{0x4003aee:data}})
 s.update({K('pending'):'',K('service_turn'):'0',K('adventure_phase'):str(phase)})
 data['LeftSweepNum']=1
 a,s=tick(s,extra={'DailyTrialData':{0x4003aee:data}});assert len(a)==1 and a[0][0].endswith('_37005'),(typ,a)
# Deferred continuation skips empty/waiting lanes, but never runs unbounded.
# Keep real protocol families cooling down rather than fabricating a response.
s=S(fast_only=1,service_turn=1,worker_phase=2,cat_due27=N+7200,farm20_due=N+600,manor_check46=N,phase=0,cycle_at=N,extra_phase=4,forge_ready=N,adventure_at=N+300,dispatch_due30=N+300)
s[K('reset30')+' ; 42']=str(N+3600)
s[K('done30_phantom')+' ; 42']=str(N+3600);s[K('done30_phantom_free')+' ; 42']=str(N+3600)
#82 adds an independent owned-material probe; this empty-lane fixture must cool it too.
s['egskip82_phantom_token_due82 ; 42']=str(N+3600)
a,s=tick(s)
# 0.68 adds a legitimate ad-only summon quote in the new service slot.
# Acknowledge that query before requiring the next ready shop action.
if a and a[0][0].endswith('_33501'):
 h=next(t for t in p.net.mdtables.TypeDef if str(t.TypeName)=='Handler_33502')
 rv68=next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in h.MethodList if str(m.row.Name)=='Run'))
 _,s=run(ON,rv=rv68,store=s,reply={})
 a,s=tick(s,extra={'SummonData':{'SingleSummonType':2}})
assert len(a)==1 and a[0][0].endswith('_36401') and s[K('town_expect')]=='4',('fast empty scan',a,s)
checks=int(s.get('egskip67_empty_checks','0'));assert 1<checks<=14,checks
# Ordinary timer still performs only its original single slot.
s=S(service_turn=1,worker_phase=2,cat_due27=N+7200,farm20_due=N+600,manor_check46=N)
a,s=tick(s);assert not a and s[K('worker_phase')]=='4',a
print('Scheduler67 additional: stale lease recovery; pending send exclusion; four trial no-progress/progress paths; same-invocation fast scan finds shop; bounded budget and unchanged normal timer passed')

# Whole-field harvesting clears every harvested crop's guard, including rows
# after the first matching plot, while protecting still-growing plots.
f=deepcopy(farm);f[0x4003b63][0x4003b59]=[dict(FarmlandId=i,FarmlandState=6 if i<3 else 3,LeftSec=0 if i<3 else 1800,PlantId=111,TotalSec=7200) for i in [1,2,3]]
s=S(farm20_at=N,farm20_due=0,service_turn=2,manor_check46=N)
for i in [1,2,3]:s['egskip_fertilizer66_plot_'+str(i)+' ; 42']='111 ; 7200'
a,s=tick(s,extra={'FarmData':f});assert len(a)==1 and a[0][0].endswith('_38414'),a
for i in [1,2]:assert s['egskip_fertilizer66_plot_'+str(i)+' ; 42']=='',i
assert s['egskip_fertilizer66_plot_3 ; 42']=='111 ; 7200'
print('Scheduler67 bulk harvest: all harvested fertilizer guards reset, other growing crops remain protected')
