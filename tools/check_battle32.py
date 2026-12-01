from check_runtime import *
for mask in [0,16,64,16384,262144,64|16]:
 for mode in range(4):
  for winner in [0,1,2]:
   yes=enter(byrva[0x81d24],mask,mode,winner=winner)[0]
   assert yes==bool(mask&64 and mode!=1 and winner)
 assert not enter(byrva[0x81d24],mask,bound=False)[0]
# Execute the real adapted init; only essential cleanup layers, true End state
# and the native completion callback deferred 1ms are expected.
x=byrva[0x81d24];b=parsed(x);ins={i.offset:i for i in b.instructions};pc=b.header_size+x['changed_start'];ordered=list(ins);after={v:ordered[k+1] if k+1<len(ordered) else None for k,v in enumerate(ordered)}
data={'state':0,'winner':2};obj={0x4004064:data};stack=[];timers=[]
for _ in range(150):
 i=ins[pc];n=i.opcode.name;v=getattr(i.operand,'value',i.operand);pc=after[pc]
 if n=='ldarg.0':stack.append(obj)
 elif n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
 elif n=='ldfld':stack.append(stack.pop()[v])
 elif n=='stfld':val=stack.pop();stack.pop()[v]=val
 elif n.startswith('ldc.i4.') and n!='ldc.i4.s':stack.append(int(n.rsplit('.',1)[1]))
 elif n=='conv.i8':pass
 elif n=='ldftn':stack.append(v)
 elif n=='newobj':method=stack.pop();target=stack.pop();stack.append((target,method))
 elif n in ['call','callvirt']:
  if v==0x0a000154:stack.pop();stack.append('transform')
  elif v==0x0a000266:name=stack.pop();stack.pop();stack.append({'layer':name})
  elif v==0x0a00004f:pass
  elif v==0x06005c75:val=stack.pop();stack.pop()['state']=val
  elif v==0x06004eee:action=stack.pop();ms=stack.pop();timers.append((ms,action));stack.append(99)
  else:raise AssertionError(hex(v))
 elif n=='pop':stack.pop()
 elif n=='ret':assert not stack;break
 else:raise AssertionError(n)
else:raise AssertionError('No return')
assert data=={'state':4,'winner':2}
assert timers==[(1,(obj,0x06006368))]
assert [obj[f]['layer'] for f in [0x4004066,0x4004067,0x4004068]]==['BackEffectLayer','FrontEffectLayer','AoyiLayer']
# The win presentation's native final callback and builder cleanup are retained;
# its initial route jumps past prefab/animation waiting straight to that callback.
x=byrva[0x17d3d8];b=parsed(x);ins={i.offset:i for i in b.instructions};base=b.header_size+x['changed_start']-12
assert ins[base+0x20].opcode.name=='br' and ins[base+0x20].operand==base+0x56
assert ins[base+0x65].operand.value==0x0a000080
assert ins[base+0x3b3].operand.value==0x0a00178b
for rv in [0x81d5c,0x82f60,0x1822dc,0x181f74,0x17abc4]:
 old=read_method_body_from_bytes(original.get_data(rv,1000000));new=read_method_body_from_bytes(p.get_data(rv,1000000));assert old.raw_bytes==new.raw_bytes
print('V32 known-result init gate passed all masks, 4 run modes, missing/unknown/win/lose results; essential disposal layers, End state and exact 1ms native completion callback executed; reward animation wait bypassed with original callback/builder cleanup; native main and disposal preserved. No live timing measurement.')
