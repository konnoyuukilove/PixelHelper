from check_fertilizer66 import *

def handler_rva(code):
 h=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(code))
 return next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in h.MethodList if str(m.row.Name)=='Run'))
ACK_CHANGE=handler_rva(38404);ACK_QUERY=handler_rva(38402)
# Real request/ACK/query/ACK cycle, not clearing pending to fake another send.
f=fixture(10000);a,s=tick(f,inv={900:10,901:99});assert len(fert(a))==1 and fert(a)[0]['FertilizerId']==900
original=dict(s)
a,s=run(ON,store=s,extra={'FarmData':f},inventory={900:9,901:99},now=N+1);assert not fert(a) and s[K('pending')]=='farm_change'
_,s=run(ON,rv=ACK_CHANGE,store=s,reply={},now=N+1);assert s[K('farm_ready')]=='0'
a,s=run(ON,store=s,extra={'FarmData':f},inventory={900:9,901:99},now=N+1);assert len(a)==1 and a[0][0].endswith('_38401'),a
fresh=fixture(8199)
_,s=run(ON,rv=ACK_QUERY,store=s,reply={},extra={'FarmData':fresh},now=N+1)
a,s=run(ON,store=s,extra={'FarmData':fresh},inventory={900:9,901:99},now=N+2);assert len(fert(a))==1 and fert(a)[0]['FertilizerId']==900,'same crop can fertilize again after confirmed progress'
# Multiple doses follow actual freshly observed progress, until less than 30min.
small=2;big=99;at=N;left=9000;state=None;used=[]
while True:
 a,state=tick(fixture(left),store=state,inv={900:small,901:big},at=at)
 m=fert(a)
 if not m:break
 assert len(m)==1 and m[0]['FertilizerNum']==1
 ident=m[0]['FertilizerId'];used.append(ident);duration=1800 if ident==900 else 3600
 assert left>=duration,'no oversized dose'
 if ident==900:small-=1
 else:big-=1
 _,state=run(ON,rv=ACK_CHANGE,store=state,reply={},now=at)
 left-=duration+1;at+=1
assert used==[900,900,901] and 0<left<1800,(used,left)
# Every run with enough small stock picks small even with huge big stock.
for left in [1800,3600,7200,1000000]:
 a,_=tick(fixture(left),inv={900:1,901:10000});assert fert(a)[0]['FertilizerId']==900
# No small: big needs >=3600; no big-only substitution below that boundary.
for left in [1799,1800,3599,3600,9000]:
 a,_=tick(fixture(left),inv={900:0,901:10000});assert bool(fert(a))==(left>=3600)
# Time naturally elapsing is not proof that fertilizer was applied: deadline
# stays constant. Neither ACK alone nor a cold restart authorizes a repeat.
durable={k:v for k,v in original.items() if 'egskip_fertilizer66_plot_' in k}
for delta,left in [(1,9999),(600,9400),(1799,8201)]:
 a,_=tick(fixture(left),store=durable,at=N+delta);assert not fert(a),(delta,a)
a,_=tick(fixture(8199),store=durable,at=N+1);assert len(fert(a))==1
# Old 0.66/0.72 one-dose marker is migrated, rather than blocking this crop.
legacy={k:v for k,v in durable.items() if 'expected73' not in k}
a,migrated=tick(fixture(10000),store=legacy);assert len(fert(a))==1
assert not fert(tick(fixture(9999),store=migrated,at=N+1)[0])
# A held first plot must not prevent another eligible plot being fertilized.
f2=fixture(9999);f2[0x4003b63][0x4003b59].append(dict(FarmlandId=8,FarmlandState=3,LeftSec=9000,PlantId=111,TotalSec=7200))
a,_=tick(f2,store=durable,at=N+1);assert fert(a)[0]['FarmlandId']==8
print('Fertilizer73 PASS: true ACK/requery repeat flow; small-first; full 1800/3600 thresholds; no per-crop cap; explicit legacy migration; quantity1; no repeat from natural elapsed time/stale ACK/restart; role/plot isolation retained.')
