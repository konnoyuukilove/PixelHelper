import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile,json
from pathlib import Path
from dncil.cil.body.reader import read_method_body_from_bytes
root=Path(__file__).resolve().parents[1];p=dnfile.dnPE(str(root/'build/runtime.dll'));m=json.loads((root/'runtime_manifest.json').read_text());byrva={x['original_rva']:x for x in m['methods']}
from functools import lru_cache
@lru_cache(None)
def _parsed(rv):return read_method_body_from_bytes(p.get_data(rv,1000000))
def parsed(x):return _parsed(x['new_rva'])
for x in m['methods']:
 b=parsed(x);valid={i.offset for i in b.instructions}|{b.header_size+b.code_size}
 for i in b.instructions:
  if i.opcode.name.startswith(('br','beq','bne','bgt','blt','bge','ble','leave')) and isinstance(i.operand,int):assert i.operand in valid,(x,hex(i.offset),i.operand)
  if i.opcode.name=='switch':assert all(v in valid for v in i.operand)
  if i.opcode.name=='ldstr':assert p.net.user_strings.get(i.operand.value&0xffffff)
 for e in b.exception_handlers:
  assert all(t+b.header_size in valid for t in [e.try_start,e.try_end,e.handler_start,e.handler_end])
 print('IL/EH verified',hex(x['original_rva']))
# Interpret production IL entry guards until original or adapted body is selected.
def enter(x,mask,runmode=0,enable=True,inmain=True,inboss=False,ready=False,modal=False,battle_type=4,ended=False,won=False,now=1728000000,state=None,winner=1,bound=True,top63=None,gate_only64=False):
 b=parsed(x);ins={i.offset:i for i in b.instructions};ordered=list(ins);after={k:ordered[i+1] if i+1<len(ordered) else None for i,k in enumerate(ordered)}
 state={} if state is None else state
 model={0x4003d4e:123,0x4003d37:enable,0x4003d4c:inmain,0x4003d4b:inboss,0x4003d51:ready,0x4003d39:'OFF'}
 battle={0x4004061:runmode,0x4004064:{'winner':winner} if bound else None};this=battle if x['original_rva'] in [0x8280c,0x81d24] else {0x4004d2c:battle,0x4004d36:battle}
 stack=[];pc=b.header_size+(x['before'] if gate_only64 else 0);calls=0;refresh=0
 stops={x['original_start']+b.header_size:False,x['changed_start']+b.header_size:True}
 for _ in range(3000):
  if pc in stops:return stops[pc],calls,model,refresh
  i=ins[pc];name=i.opcode.name;operand=i.operand;nextpc=after[pc];v=operand.value if hasattr(operand,'value') else operand
  if name=='ldarg.0':stack.append(this)
  elif name=='ldarg.1':stack.append(runmode)
  elif name=='dup':stack.append(stack[-1])
  elif name=='pop':stack.pop()
  elif name in ['box','conv.i4','conv.i8']:pass
  elif name=='ldfld':stack.append(stack.pop()[v])
  elif name=='stfld':value=stack.pop();obj=stack.pop();obj[v]=value
  elif name=='ldc.i4.1':stack.append(1)
  elif name=='ldc.i4.0':stack.append(0)
  elif name=='ldc.i4.2':stack.append(2)
  elif name=='ldc.i4.4':stack.append(4)
  elif name=='ldc.i4.6':stack.append(6)
  elif name in ['ldc.i4.s','ldc.i4']:stack.append(v)
  elif name=='ldc.i4.8':stack.append(8)
  elif name=='ldnull':stack.append(None)
  elif name=='isinst':obj=stack.pop();stack.append(obj if isinstance(obj,dict) and obj.get('type')==v else None)
  elif name=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif name in ['call','callvirt']:
   if v==0x0a0000e1:
    path=stack.pop();stack.append(bool(mask&(1<<int(path.rsplit('feature',1)[1]).bit_length()-1)) if 'feature' in path else False)
   elif v==0x06004ec0:stack.append(state.get(stack.pop()))
   elif v==0x06004ec1:value=stack.pop();state[stack.pop()]=value
   elif v in [0x0600609c,0x0600609e]:stack.pop();stack.append(object())
   elif v==0x060060b2:stack.pop();stack.append(ended)
   elif v==0x060060b3:stack.pop();stack.append(won)
   elif v==0x06004f0c:stack.pop();stack.append(now)
   elif v==0x0a0000ec:stack.append(str(stack.pop()))
   elif v==0x0a0001cf:y=stack.pop();stack.append(str(stack.pop())+str(y))
   elif v in [0x060064e7,0x060064e8]:stack.pop();model['recovered']='win' if v==0x060064e7 else 'lose'
   elif v==0x0a000290:stack.append(stack.pop() in [None,''])
   elif v==0x0a00017f:stack.append(int(stack.pop()))
   elif v==0x0a0000bb:stack.append(model)
   elif v==0x0a0003f1:stack.append({0x4003f46:0})
   elif v==0x0a000961:stack.append({0x4003d75:battle_type})
   elif v==0x0a0004bf:stack.append('normal_battle_data')
   elif v==0x06005c82:stack.append(stack.pop()['winner'])
   elif v==0x06005c93:stack.pop();stack.append(battle_type)
   elif v==0x0a00076f:stack.append('controller')
   elif v in [0x0a000085,0x0a000051]:bval=stack.pop();aval=stack.pop();stack.append(aval==bval)
   elif v==0x06004edd:stack.append(top63 if top63 is not None else object() if modal else None)
   elif v==0x06004e2a:stack.pop()
   elif v==0x0a000445:stack.pop();stack.append('MockWindow')
   elif v==0x060064e2:stack.pop();refresh+=1
   elif v==0x060050e4:stack.pop();calls+=1
   elif v==0x0a000052:stack.pop()
   elif v>>24==10 and str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name) in ['WriteAllText','AppendAllText']:stack.pop();stack.pop()
   elif v>>24==10 and str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name)=='Copy':stack.pop();stack.pop();stack.pop()
   else:raise AssertionError(hex(v))
  elif name in ['sub','add']:y=stack.pop();z=stack.pop();stack.append(z-y if name=='sub' else z+y)
  elif name in ['or','and']:bval=stack.pop();aval=stack.pop();stack.append(aval|bval if name=='or' else aval&bval)
  elif name in ['br','leave']:nextpc=v
  elif name in ['brtrue','brfalse']:
   test=bool(stack.pop())
   if test==(name=='brtrue'):nextpc=v
  elif name=='blt':bval=stack.pop();aval=stack.pop();nextpc=v if aval<bval else nextpc
  elif name in ['bne.un','beq']:
   bval=stack.pop();aval=stack.pop();test=aval!=bval if name=='bne.un' else aval==bval;nextpc=v if test else nextpc
  else:raise AssertionError(name)
  assert len(stack)<=b.max_stack
  pc=nextpc
 raise AssertionError('entry guard did not finish')
for mask in range(128):
 assert enter(byrva[0x1825cc],mask)[0]==bool(mask&32)
 for enable,inmain,inboss,ready,modal in [(1,1,0,0,0),(0,1,0,0,0),(1,0,0,0,0),(1,1,1,0,0),(1,1,0,1,0),(1,1,0,0,1)]:
  decision,calls,model,refresh=enter(byrva[0x8f0fc],mask,enable=enable,inmain=inmain,inboss=inboss,ready=ready,modal=modal)
  assert calls==int(bool(mask&32) and enable and inmain and not inboss)
  assert decision==bool(mask&32)
assert enter(byrva[0x7aecd],mask)[0]==bool(mask&16 and mask&64)
original=dnfile.dnPE(str(root/'build/original.dll'))
# These callbacks were mistakenly removed in 0.4 and must now be byte-for-byte native.
for rva in [0x1822dc,0x181f74,0x17abc4]:
 a=read_method_body_from_bytes(original.get_data(rva,2240000));b=read_method_body_from_bytes(p.get_data(rva,2240000));assert a.raw_bytes==b.raw_bytes
assert 0x1822dc not in byrva
# Main speed variant returns a bounded client playback speed, not an early completion call.
x=byrva[0x7aecd];b=parsed(x);adapted=[i for i in b.instructions if i.offset>=x['changed_start']+b.header_size]
assert adapted[0].opcode.name=='ldc.r4' and adapted[0].operand==60.0 and adapted[1].opcode.name=='ret'
print('128 combinations passed. Native main summon, refresh and round-completion callbacks preserved; ready/modal states no longer block the manual entry; main replay acceleration is bounded at 60x.')

for mask in range(128):
 for typ in [1,2,3,4,8,999]:
  assert enter(byrva[0x7121d],mask,battle_type=typ)[0]==bool(mask&64 and typ in [4,8])
  for mode in range(4):assert enter(byrva[0x83f4c],mask,mode,battle_type=typ)[0]==bool(mask&64 and typ in [4,8] and mode==0)
# The tower entry variant changes only two fade durations and retains both completion registrations.
x=byrva[0x83f4c];b=parsed(x);changed=bytes(p.get_data(x['new_rva']+b.header_size+x['changed_start'],b.code_size-x['changed_start']))
ob=read_method_body_from_bytes(original.get_data(0x83f4c,12000));raw=original.get_data(0x83f4c+ob.header_size,ob.code_size)
allowed={i-ob.header_size for begin in [0x59,0x83] for i in range(begin,begin+4)}
assert len(changed)==len(raw) and all(i in allowed for i,(a,z) in enumerate(zip(changed,raw)) if a!=z)
assert sum(i.opcode.name=='ldftn' for i in ob.instructions)==sum(i.opcode.name=='ldftn' for i in b.instructions if i.offset>=b.header_size+x['changed_start'])
print('Tower gating verified across 128 masks, six battle types and four run modes; fade callbacks preserved byte-for-byte.')

# Core ordinary battle methods must remain native, regardless of legacy flags.
for rva in [0x8280c,0x17cff0,0x17d3d8]:
 x=byrva[rva];b=parsed(x);ob=read_method_body_from_bytes(original.get_data(rva,2240000));assert p.get_data(x['new_rva']+b.header_size+x['original_start'],ob.code_size)==original.get_data(rva+ob.header_size,ob.code_size)
for mask in [0,1,16,64,8192,16384,32768,65536,131071]:
 for typ in [1,4,6,8,12,13,18,52,999]:
  assert enter(byrva[0xccddf],mask,battle_type=typ)[0]==bool(mask&64 and mask&16384 and typ==6)
  for rva in [0x124c84,0x19de74]:assert enter(byrva[rva],mask,battle_type=typ)[0]==bool(mask&64 and mask&16384 and typ in [13,52])
 for rva in [0x94ba0,0x18e81c,0x18e738]:assert enter(byrva[rva],mask)[0]==bool(mask&8192)
 for rva in [0x12a260,0x129d6c,0x129e28,0x12a3fa]:assert enter(byrva[rva],mask)[0]==bool(mask&32768)
 assert enter(byrva[0x11cc5c],mask)[0]==bool(mask&65536)
# An Action must bind a zero-argument method. This catches the old phantom Close handler mismatch.
for x in m['methods']:
 instructions=parsed(x).instructions
 for k,i in enumerate(instructions):
  if i.opcode.name=='newobj' and i.operand.value==0x0a0000ab and k>0 and instructions[k-1].opcode.name=='ldftn':
   token=instructions[k-1].operand.value;row=(p.net.mdtables.MethodDef if token>>24==6 else p.net.mdtables.MemberRef).rows[(token&0xffffff)-1]
   assert row.Signature.value[1]==0,(hex(x['original_rva']),str(row.Name),row.Signature.value.hex())
for rva in [0x11ddad,0x13ae74,0x19dd30,0x18ef39,0xf2efc,0x94a4c,0x96180,0x421a0,0x44d19,0x12a1ee,0x12a222]:
 a=read_method_body_from_bytes(original.get_data(rva,2240000));b=read_method_body_from_bytes(p.get_data(rva,2240000));assert a.raw_bytes==b.raw_bytes
print('V09: native ordinary battle restored, Action signatures valid, arena/mine/formation switches isolated and native submit/result handlers preserved.')

# V11: completion shortcut is arena-only. Main and ordinary modes select the original body.
for mask in [0,1,64,16384,262143,262144]:
 for mode in [0,1,2,3]:
  for typ in [1,3,4,6,8,13,52,999]:
   for rva in [0x8280c,0x17cff0,0x17d3d8]:assert enter(byrva[rva],mask,mode,battle_type=typ)[0]==bool(mask&64 and mode!=1)
x=byrva[0x17cff0];b=parsed(x);ob=read_method_body_from_bytes(original.get_data(0x17cff0,2240000));assert p.get_data(x['new_rva']+b.header_size+x['original_start'],ob.code_size)==original.get_data(0x17cff0+ob.header_size,ob.code_size)
print('Non-main completion shortcut verified for all supported run modes; main run mode retains native body and 60x speed.')

# Ended main replay watchdog preserves actual native win/lose callbacks and is once per battle.
for win in [False,True]:
 state={};_,_,data,_=enter(byrva[0x8f0fc],32,inboss=True,ended=True,won=win,state=state);assert 'recovered' not in data
 _,_,data,_=enter(byrva[0x8f0fc],32,inboss=True,ended=True,won=win,now=1728000014,state=state);assert 'recovered' not in data
 _,_,data,_=enter(byrva[0x8f0fc],32,inboss=True,ended=True,won=win,now=1728000015,state=state);assert data['recovered']==('win' if win else 'lose')
 _,_,data,_=enter(byrva[0x8f0fc],32,inboss=True,ended=True,won=win,now=1728000060,state=state);assert 'recovered' not in data
print('V19 main watchdog: unfinished battles untouched, 15s ended-only recovery, actual native result callbacks and one recovery per battle passed.')

for auto_mask in [0,262144,2097152,65536,16384,32,262144|2097152|16384|65536|32]:
 for mode in [0,1,2,3]:
  for rv in [0x81d24,0x8280c,0x17cff0,0x17d3d8]:
   assert not enter(byrva[rv],auto_mask,mode,winner=1)[0]
   assert enter(byrva[rv],auto_mask|64,mode,winner=1)[0]==(mode!=1)
 assert not enter(byrva[0x7aecd],auto_mask|16)[0]
 assert enter(byrva[0x7aecd],auto_mask|16|64)[0]
print('V78 battle: daily/mine/arena/main automation cannot enable skipping without independent switch')
