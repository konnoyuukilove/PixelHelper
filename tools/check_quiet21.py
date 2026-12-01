from check_daily import *
MID='egskip_daily21_manual_activity_id';MAT='egskip_daily21_manual_activity_at'
def guard(rv,mask=ON,state=None,ident=81,inboss=False,now=1728000000,top=None):
 x,b,ins,after=method(rv);pc=b.header_size;stack=[];state={} if state is None else state
 def pop():return stack.pop()
 for _ in range(300):
  if pc==b.header_size+x['original_start']:return 'native',state
  i=ins[pc];n=i.opcode.name;v=getattr(i.operand,'value',i.operand);nxt=after[pc]
  if n=='ret':return 'blocked',state
  if n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n=='ldarg.1':stack.append(ident if rv==0x41d53 else {'id':ident})
  elif n=='ldc.i4.0':stack.append(0)
  elif n=='ldc.i4.1':stack.append(1)
  elif n=='ldc.i4':stack.append(v)
  elif n=='isinst':obj=pop();stack.append(obj if isinstance(obj,dict) and obj.get('type')==v else None)
  elif n=='dup':stack.append(stack[-1])
  elif n=='pop':pop()
  elif n in ['conv.i4','box']:pass
  elif n=='or':y=pop();z=pop();stack.append(z|y)
  elif n in ['sub','add']:y=pop();z=pop();stack.append(z-y if n=='sub' else z+y)
  elif n=='ldfld':obj=pop();stack.append(obj.get(v,ident))
  elif n in ['call','callvirt']:
   if v==0x0a0000e1:stack.append(bool(mask & int(pop().rsplit('feature',1)[1])))
   elif v==0x06004edd:stack.append(top)
   elif v==0x06004ec0:stack.append(state.get(pop()))
   elif v==0x06004ec1:val=pop();state[pop()]=val
   elif v==0x0a000085:y=pop();stack.append(pop()==y)
   elif v==0x0a000290:stack.append(pop() in [None,''])
   elif v==0x0a00017f:stack.append(int(pop()))
   elif v==0x0a0000ec:stack.append(str(pop()))
   elif v==0x06004f0c:pop();stack.append(now)
   elif v==0x0600147e:stack.append(pop()['id'])
   elif v==0x0a0005fe:stack.append({})
   elif v==0x0a0000bb:stack.append({0x4003d4b:inboss})
   elif v==0x0a0001cf:y=pop();stack.append(str(pop())+str(y))
   else:raise AssertionError(hex(v))
  elif n.startswith('brfalse'):nxt=v if not pop() else nxt
  elif n.startswith('brtrue'):nxt=v if pop() else nxt
  elif n.startswith('br'):nxt=v
  elif n.startswith(('bne','blt','bgt','bge')):
   y=pop();z=pop();take=z!=y if n.startswith('bne') else z<y if n.startswith('blt') else z>=y if n.startswith('bge') else z>y;nxt=v if take else nxt
  else:raise AssertionError(n)
  pc=nxt
 raise AssertionError('loop')
# V23 removes automatic navigation RPCs instead of force-closing manual windows.
for pending in ['', 'chain_data','shop_data','pass_task']:
 assert guard(0x43dc8,state={K('pending'):pending})[0]=='native'
print('V23 manual ChainPackWindow navigation remains native; automatic navigation is checked in check_daily23.')
FL='egskip_daily21_main_flight'
result,s=guard(0x4b520,mask=32);assert result=='native' and s[FL]=='1728000000'
assert guard(0x4b520,mask=32,state=dict(s),now=1728000009)[0]=='blocked'
result,expired=guard(0x4b520,mask=32,state=dict(s),now=1728000010);assert result=='native' and expired[FL]=='1728000010'
result,s=guard(0x64cd8,mask=32,state=s);assert result=='native' and s[FL]=='0'
assert guard(0x4b520,mask=32,state=s)[0]=='native'
assert guard(0x4b520,mask=0)[0]=='native'
print('Main request in-flight dedup: first send, repeated callback blocked, native response immediately unlocks, 10s timeout permits retry; request/reply/timeout logged; disabled mode preserves native.')

for kind in ['mine_detail','mine_snatch']:
 assert guard(0x4b520,mask=32,state={K('pending'):kind})[0]=='blocked'
assert guard(0x4b520,mask=0,state={K('pending'):'mine_snatch'})[0]=='native'
print('V24 automatic main request yields to active mine query/snatch; disabled main automation retains native entry.')

for phase in [9,11]:
 assert guard(0x4b520,mask=32|ON,state={K("adventure_phase"):str(phase)})[0]=="blocked"
assert guard(0x4b520,mask=32|ON,state={K("extra_phase"):"9"})[0]=="blocked"
print("Main yields the next battle slot to ready God, world and friend-mine actions; other automatic work can keep polling.")
