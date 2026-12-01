from check_mining_manor54 import *
from copy import deepcopy
# Real singleton owner for the main-battle metadata flag; this is not a mining lock.
main_type=next(str(t.TypeName) for t in p.net.mdtables.TypeDef.rows if any(f.row_index==0x3d4a for f in t.FieldList))
for last in [0,N-7200,N-1,N,N+3600]:
 for main_flag in [False,True]:
  grids=[{'GridId':i+1,'GroundType':1,'ResType':0,'Unlocked':1} for i in range(48)]
  extra={'MineData':{'GridList':grids,'Depth':100},main_type:{0x4003d4b:main_flag,0x4003d39:'OFF'}}
  observed={};s=S(main_flight=last,manor_check46=N)
  def advance(ss,at=N):return run(AUTO,store=ss,top=page,extra=extra,now=at,inventory={1026:99,1028:99,1029:99},full_prefix=True,observed64=observed)
  a,s=advance(s);nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n0\n1\n1026\n'
  a,s=advance(s);assert codes(a)==[36605] and a[0][1]['ToolId']==1026,(main_flag,last,a)
  assert observed[0x0a0000bb][0x4003d39]=='OFF' and s.get(K('main_flight'))==str(last)
  _,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':1,'Index':0})
  grids[0]['GroundType']=0;a,s=advance(s,N+1);assert not a
  s[PATH+'mine-plan.txt']=s[K('ore_nonce49')]+'\n1\n2\n1026\n'
  a,s=advance(s,N+2);assert codes(a)==[36605] and a[0][1]['GridId']==2
# Existing background farm lease cannot indefinitely own the mine after its pending ACK drains.
s=S(serial_family47='farm_data',serial_started47=N-50,serial_lane47=1,worker_phase=0,manor_check46=N-50)
a,s=run(AUTO,store=s,top=page,extra=world,inventory={1026:99});s[PATH+'mine-plan.txt']=s[K('ore_nonce49')]+'\n0\n1\n1026\n'
a,s=run(AUTO,store=s,top=page,extra=world,inventory={1026:99});assert codes(a)==[36605],a
# A mining-created farm opportunity gets a query and ONE confirmed mutation before mining resumes.
s=S(manor_check46=N-40);a,s=tick(s);assert codes(a)==[38401]
s[PATH+'mine-plan.txt']=s[K('ore_nonce49')]+'\n0\n1\n1026\n'
a,s=tick(s,N+1);assert not a and s[K('pending')]=='farm_data'
_,s=run(AUTO|ON,rv=rv(38402),store=s,now=N+1)
a,s=tick(s,N+1);assert codes(a)==[38406],a
# Do not interrupt that actual fertilizer request.
a,s=tick(s,N+2);assert not a and s[K('pending')]=='farm_change'
_,s=run(AUTO|ON,rv=rv(38404),store=s,now=N+2)
a,s=tick(s,N+2);assert codes(a)==[36605] and s[K('serial_family47')]=='ore_pick48',a
# App UI refresh must never save an old whole-mask snapshot after the worker committed a feature delta.
ui=(r/'src/com/yuuki/egskip/OverlayService.java').read_text();body=ui[ui.index(' void update('):ui.index(' private boolean readingStatus')]
assert 'patchFeatures64(this,changed64,next' in body and '.putInt("mask",mask)' not in body and 'mask=next;' not in body
control=(r/'src/com/yuuki/egskip/MiningControl.java').read_text();body=control[control.index(' static void startMode('):control.index(' static MinePlanner.MapData full56')]
assert 'RootOps.setMask' not in body and '.putInt("mask"' not in body
print('IndependentMine64: stale/recent/future main request and true/false main battle flag do not block mine; main AUTO remains OFF; two acknowledged pick operations progress; in-flight farm ACK stays serial then mine regains slot; whole-mask stale callbacks removed')

# Old hidden retry bit4 cannot enable the game's main auto while visible bit32 is OFF.
from check_runtime import enter,byrva
for legacy64 in [0,4]:
 for mask64 in [AUTO|legacy64,AUTO|ON|legacy64]:
  assert enter(byrva[0x8f0fc],mask64,gate_only64=True)[0] is False
  assert enter(byrva[0x1825cc],mask64,gate_only64=True)[0] is False
assert enter(byrva[0x8f0fc],32,gate_only64=True)[0] is True
assert enter(byrva[0x8f0fc],32|AUTO,top63={'type':VIEW},gate_only64=True)[0] is False
print('Main64: deprecated retry bit cannot enable main AUTO behind visible OFF switch; explicit main ON still works outside mine')
