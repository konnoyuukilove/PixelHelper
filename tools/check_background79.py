from check_daily import *
from copy import deepcopy
N=1728000000
PUSH={0x59598:0x060004c7,0x596c0:0x060004d8,0x597c8:0x060004e8,0x598e0:0x060004f8}
KEY={14:'egskip79_combat_god79',20:'egskip79_combat_world79',9:'egskip79_combat_mine79'}
# Execute the emitted DLL prefix and gate, stopping only on a genuine native
# body entry or return. A missing block reproduced the 0.78 foreground bug.
def route(rv,typ,state,mask=ON,now=N):
 x,b,ins,after=method(rv);stack=[];pc=b.header_size
 for _ in range(500):
  if pc==b.header_size+x['original_start']:assert not stack;return 'native'
  i=ins[pc];n=i.opcode.name;v=getattr(i.operand,'value',i.operand);pc=after[pc]
  if n=='ret':assert not stack;return 'background'
  elif n=='ldarg.2':stack.append({'BattleType':typ})
  elif n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n.startswith('ldc.i4.') and n!='ldc.i4.s':stack.append(int(n.rsplit('.',1)[1]))
  elif n in ('ldc.i4','ldc.i4.s'):stack.append(v)
  elif n in ('conv.i4','box'):pass
  elif n=='dup':stack.append(stack[-1])
  elif n=='pop':stack.pop()
  elif n=='sub':y=stack.pop();stack.append(stack.pop()-y)
  elif n in ('call','callvirt'):
   if v==PUSH[rv]:stack.append(stack.pop()['BattleType'])
   elif v==0x06004ec0:stack.append(state.get(stack.pop()))
   elif v==0x0a000290:stack.append(stack.pop() in (None,''))
   elif v==0x0a00017f:stack.append(int(stack.pop()))
   elif v==0x06004f0c:stack.pop();stack.append(now)
   else:raise AssertionError(hex(v))
  elif n.startswith('brfalse'):pc=v if not stack.pop() else pc
  elif n.startswith('brtrue'):pc=v if stack.pop() else pc
  elif n.startswith('br'):pc=v
  elif n.startswith(('bne','blt','bge')):
   y=stack.pop();z=stack.pop();take=z!=y if n.startswith('bne') else z<y if n.startswith('blt') else z>=y;pc=v if take else pc
  else:raise AssertionError(n)
 raise AssertionError('guard loop')
checks=0
for rv in PUSH:
 for typ,key in KEY.items():
  for mask in [0,64,ON,ON|64]:
   for stamp,expected in [(N,'background'),(N-299,'background'),(N-300,'native'),(N+1,'native'),(0,'native')]:
    state={key:str(stamp),K('pending'):'quick_data'};old=deepcopy(state)
    assert route(rv,typ,state,mask)==expected,(hex(rv),typ,stamp)
    assert state==old;checks+=1
  for other in [1,2,3,6,13,52,999]:
   assert route(rv,other,{key:str(N)})=='native';checks+=1
# All four complete native methods retained, including the async-void builder.
o=dnfile.dnPE(str(r/'build/original.dll'))
for rv in PUSH:
 x,b,_,_=method(rv);ob=read_method_body_from_bytes(o.get_data(rv,100000))
 assert b.raw_bytes[b.header_size+x['original_start']:b.header_size+x['changed_start']]==ob.raw_bytes[ob.header_size:ob.header_size+ob.code_size]
# Real automatic send stamps the lease even with battle skip OFF. Neither the
# manual ctor nor a mere query establishes background combat ownership.
s=dict(BASE)
for k,v in dict(service_turn=0,adventure_phase=11,god_ready=N,summon_day=BASE[K('day')]).items():s[K(k)]=str(v)
form={'BattleHeroList':[{'Id':1,'Pos':1,'Tier':1,'SkinId':0}],'LeaderSkillId':0,'SpiritTeamList':[]}
god={'XWarData':{0x4004024:1,0x4004026:1,0x400402f:0,0x4004033:form,0x4004043:0,0x4004044:0}}
a,s=run(ON,store=s,extra=god,inventory={40066:3});assert any(n.endswith('38109') for n,_ in a)
assert s[KEY[14]]==str(N) and route(0x598e0,14,s)=='background'
from copy import deepcopy
_, timed_out=run(ON,store=deepcopy(s),now=N+15,extra=god,inventory={40066:2})
assert not timed_out[K('pending')]
assert timed_out[K('adventure_phase')]=='10'
assert timed_out[K('retry30_god')]==str(N+75)
_,s=run(ON,rv=0x6e1fc,store=s,reply={'ChallengedTimes':1})
assert s[K('pending')]=='' and route(0x598e0,14,s)=='background','ACK first still background'
assert s[K('adventure_phase')]=='10'
assert s[K('retry30_god')]==str(N+15)
for token,typ in [(0x06003403,14),(0x06001140,20),(0x06002fd8,9)]:
 oldrv=next(rv for rv,x in rows.items() if x['new_rva']==p.net.mdtables.MethodDef.rows[(token&0xffffff)-1].Rva)
 state={key:str(N) for key in KEY.values()};state[K('pending')]='coin20_data'
 _,out=run(ON,rv=oldrv,store=state)
 assert out[KEY[typ]]=='0' and out[K('pending')]=='coin20_data'
 assert route(0x598e0,typ,out)=='native'
 for other in KEY:
  if other!=typ:assert out[KEY[other]]==str(N)
# The other two automatic combat send paths also establish their own leases.
s=dict(BASE)
for k,v in dict(service_turn=0,adventure_phase=9,world_ready=N,summon_day=BASE[K('day')]).items():s[K(k)]=str(v)
boss={'id':1,'left':10,'max':10,'MaxDamage':0,'BossHeroList':[{'Id':1}],0x4003a1c:77,0x4003a1d:[]}
a,s=run(ON,store=s,extra={'BossBattleData':boss})
assert any(n.endswith('33703') for n,_ in a) and s[KEY[20]]==str(N)
assert route(0x598e0,20,s)=='background'
from check_mine_background78 import state as mine_state,tick as mine_tick,response as mine_response
s=mine_state();_,s=mine_tick(s);_,s=mine_response(s);a,s=mine_tick(s)
assert any(n.endswith('37307') for n,_ in a) and s[KEY[9]]==str(N)
assert route(0x598e0,9,s)=='background'
print('Background79 PASS:',checks,'push scenarios; independent skip OFF/ON; ACK-first and late pushes; native manual entry/other battle types; no shared presentation-data mutation or fake ACK')
