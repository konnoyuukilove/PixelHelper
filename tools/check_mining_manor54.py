from check_daily import *
N=1728000000;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
page={'type':VIEW,0x4004662:False,0x400465e:0,0x400465a:-1,0x400464d:{'CurSnapNearestItemIndex':0},0x4004650:0}
cells=[{'GridId':i+1,'GroundType':1,'ResType':0,'Unlocked':1} for i in range(48)]
farm={0x4003b63:{'IsMyFarm':True,0x4003b59:[{'FarmlandId':1,'FarmlandState':3,'LeftSec':2000}]},0x4003b71:[],0x4003b75:{0x04000569:900,0x0400056a:901}}
world={'MineData':{'GridList':cells,'Depth':100},'FarmData':farm}
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});s[K('farm20_due')]=str(N+600);return s
def tick(s,now=N):return run(ON|AUTO,store=s,top=page,now=now,extra=world,inventory={1026:99,900:20,901:20})
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n));return next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in t.MethodList if str(m.row.Name)=='Run'))
# A completed mine action releases ownership; an overdue manor claims the next slot.
s=S(manor_check46=N-40,ore_wait48=1,ore_ack48=1,ore_grid48=1,ore_index48=0,serial_family47='ore_pick48',serial_started47=N-1,serial_lane47=-1)
a,s=tick(s);assert codes(a)==[38401] and s[K('serial_family47')]=='farm_data',(a,s.get(K('serial_family47')))
assert not any(c in codes(a) for c in [36605])
# While that farm query is outstanding, mining must not send another tool.
a,s=tick(s,N+1);assert not a and s[K('pending')]=='farm_data'
_,s=run(ON|AUTO,rv=rv(38402),store=s,now=N+1)
a,s=tick(s,N+1);assert codes(a)==[38406] and a[0][1]['FertilizerId']==900 and a[0][1]['FertilizerNum']==1,a
# Still one-in-flight while fertilizing; follow response with fresh data.
a,s=tick(s,N+2);assert not a
_,s=run(ON|AUTO,rv=rv(38404),store=s,now=N+2);a,s=tick(s,N+2);assert codes(a)==[38401],a
# A manual-recording session doesn't let the new handoff overwrite its native capture/plan barrier.
s=S(manor_check46=N-40);s[PATH+'mine-record-mode']='100:200';a,s=tick(s);assert 36605 not in codes(a)
# Never preempt a waiting mine request, unrelated outstanding request or owned batch.
for opts in [dict(ore_wait48=1,ore_ack48=0,ore_sent48=N,serial_family47='ore_pick48'),dict(pending='farm_data',sent=N,serial_family47='farm_data'),dict(pending='god_fight',sent=N,serial_family47='god_data')]:
 a,s=tick(S(manor_check46=N-40,**opts),N+1);assert not a,(opts,a)
print('MiningManor54: acknowledged mining yields to overdue farm query/fertilizer/requery; pending mine/farm/other owners remain serial; recording stays non-automatic passed')
