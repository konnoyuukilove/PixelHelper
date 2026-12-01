"""Exercise emitted production IL, not a mirror of the selection algorithm."""
from check_manor import state17,farm,now
from check_daily import *
from copy import deepcopy
N=now

def fixture(left=1800,state=3,plot=7,plant=111,total=7200):
 f=deepcopy(farm);f[0x4003b63][0x4003b59]=[dict(FarmlandId=plot,FarmlandState=state,LeftSec=left,PlantId=plant,TotalSec=total)]
 return f

def tick(f,store=None,inv=None,at=N,role=42,age=0,top=None):
 s=state17();s.update(deepcopy(store) if store is not None else {})
 s.update({K('quick_check'):str(at),K('friend_check'):str(at),K('afk_check'):str(at),K('coin20_at'):str(at),K('farm20_due'):str(at+600),K('role30'):str(role)})
 s.update({K('service_turn'):'1',K('worker_at'):'0',K('worker_phase'):'1',K('farm_ready'):str(at-age),K('pending'):'',K('serial_family47'):'',K('farm_batch'):'0'})
 a,s=run(ON,store=s,extra={'FarmData':f},inventory=inv if inv is not None else {900:999,901:999},now=at,role=role,top=top)
 return a,s

def fert(a):return [m for n,m in a if n.endswith('_38406')]

cases=0
for left in [0,249,1499,1500,1799,1800,2100,2101,3299,3300,3599,3600,3900,3901,5400,7200,100000]:
 for inventory in [{900:99,901:99},{900:0,901:99},{900:99,901:0},{900:0,901:0}]:
  a,s=tick(fixture(left),inv=inventory);m=fert(a)
  expected=900 if left>=1800 and inventory[900]>0 else 901 if left>=3600 and inventory[901]>0 else None
  assert (len(m)==1 and (m[0]['FertilizerId'],m[0]['FertilizerNum'])==(expected,1)) if expected else not m,(left,inventory,a)
  cases+=1
# Subtract snapshot age before the threshold; stale snapshots requery first.
assert not fert(tick(fixture(1800),age=1)[0])
assert fert(tick(fixture(3601),age=1,inv={900:0,901:9})[0])[0]['FertilizerId']==901
assert not fert(tick(fixture(1800),age=13)[0])
# Acknowledged yet unchanged data, a timeout, or process restart with saved
# PlayerPrefs must not spend a second unit. Real 38404 ACK does not clear lock.
f=fixture();a,s=tick(f);assert len(fert(a))==1
handler=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_38404')
ackrv=next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in handler.MethodList if str(m.row.Name)=='Run'))
_,s=run(ON,rv=ackrv,store=s,reply={})
assert not fert(tick(f,s,at=N+1)[0])
# Simulate a cold process: retain only durable per-plot guard, no scheduler state.
locked={k:v for k,v in s.items() if 'egskip_fertilizer66_plot_' in k}
assert locked and not fert(tick(f,locked,at=N+30)[0])
assert len(fert(tick(f,locked,at=N+30,role=43)[0]))==1
assert len(fert(tick(fixture(plot=8),locked,at=N+30)[0]))==1
assert len(fert(tick(fixture(plant=222),locked,at=N+30)[0]))==1
# Only own ripe/empty observations reset an existing crop guard, permitting
# another identical seed next cycle. Foreign farm observations never clear it.
for state in [1,4,6]:
 f2=fixture(state=state);a,s2=tick(f2,locked,at=N+31)
 assert not fert(a)
 assert len(fert(tick(fixture(),s2,at=N+32)[0]))==1,state
f2=fixture(state=4);f2[0x4003b63]['IsMyFarm']=False
_,s2=tick(f2,locked);assert not fert(tick(fixture(),s2)[0])
# Correct stock can be supplied later; a skipped request creates no lock.
a,s=tick(fixture(),inv={900:0,901:999});assert not fert(a)
assert len(fert(tick(fixture(),s)[0]))==1
for state in [0,1,4,5,6,7]:assert not fert(tick(fixture(state=state))[0]),state
assert len(fert(tick(fixture(state=2))[0]))==1
for name in ['FarmCropWindow','FarmFertilizerWindow']:
 token=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)
 assert not fert(tick(fixture(),top={'type':token})[0])
print('0.66 fertilizer: %s time/stock cases; exact 1-unit policy; snapshot age; ACK/timeout/restart duplicate lock; role/plot isolation; crop-cycle reset; foreign/manual/state guards passed.'%cases)
