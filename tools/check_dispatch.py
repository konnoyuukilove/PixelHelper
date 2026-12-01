import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
"""Execute generated dispatch IL with mock native objects; never sends game requests."""
from check_automation import method,p,Node

def dispatch(tasks=None,enabled=True,top=True,pending=False,diamonds=100,price=10,now=8,epoch=True,latch=None,broken=False):
 x,b,ins,after=method(0xef814);obj={0x4004472:pending};data={0x4003af3:None if broken else {'tasks':tasks}};state={'egskip_dispatch_scroll_stop_v08':latch};actions=[];stack=[];locals={};pc=b.header_size
 stops={b.header_size+x['original_start'],b.header_size+x['changed_start']}
 for _ in range(4000):
  if pc in stops:assert not stack;return actions,state
  i=ins[pc];name=i.opcode.name;v=i.operand.value if hasattr(i.operand,'value') else i.operand;nxt=after[pc]
  if name=='ldarg.0':stack.append(obj)
  elif name.startswith('ldc.i4.') and name!='ldc.i4.s':stack.append(-1 if name.endswith('m1') else int(name.rsplit('.',1)[1]))
  elif name in ['ldc.i4','ldc.i4.s']:stack.append(v)
  elif name.startswith(('ldloc.','stloc.')) and not name.endswith('.s'):
   idx=int(name.rsplit('.',1)[1]);stack.append(locals[idx]) if name.startswith('ldloc') else locals.__setitem__(idx,stack.pop())
  elif name=='ldloca.s':stack.append(locals[v.index])
  elif name=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif name=='ldfld':stack.append(stack.pop()[v])
  elif name=='ldlen':stack.append(len(stack.pop()))
  elif name=='ldelem.i4':idx=stack.pop();stack.append(stack.pop()[idx])
  elif name in ['conv.i8','conv.i4','box','constrained.']:pass
  elif name in ['add','rem']:
   second=stack.pop();first=stack.pop();stack.append(first+second if name=='add' else first%second)
  elif name in ['call','callvirt']:
   if v==0x0a0000e1:
    bit=int(stack.pop().rsplit('feature',1)[1]);stack.append(enabled if bit==4096 else epoch if bit==4097 else False)
   elif v==0x06004edd:stack.append(obj if top else {})
   elif v==0x0a000051:second=stack.pop();stack.append(stack.pop() is second)
   elif v==0x0a000085:second=stack.pop();stack.append(stack.pop()==second)
   elif v==0x06004ec0:stack.append(state.get(stack.pop()))
   elif v==0x06004ec1:value=stack.pop();state[stack.pop()]=value
   elif v==0x0a000647:stack.append(data)
   elif v==0x060027fe:stack.append(stack.pop()['tasks'])
   elif v==0x0a000648:stack.append({'tasks':stack.pop(),'index':-1})
   elif v==0x0a000649:e=stack.pop();stack.append(e['tasks'][e['index']])
   elif v==0x0a00064a:e=stack.pop();e['index']+=1;stack.append(e['index']<len(e['tasks']))
   elif v==0x0a000019:stack.pop() # native collection enumerator Dispose
   elif v==0x060027eb:stack.append(stack.pop()['status'])
   elif v==0x060027e9:stack.append(stack.pop()['config'])
   elif v==0x2b00049b:cfg=stack.pop();stack.append(None if cfg is None else {0x040002df:cfg})
   elif v==0x2b00049c:stack.pop();stack.append(None if price is None else {0x040002ea:price})
   elif v==0x0a00048f:stack.append('items')
   elif v==0x0600602c:item=stack.pop();assert item==1001;stack.pop();stack.append(diamonds)
   elif v==0x06004f0c:stack.pop();stack.append(now)
   elif v==0x0a000052:stack.pop()
   elif v==0x06006dba:assert stack.pop() is obj;actions.append('refresh')
   else:raise AssertionError(hex(v))
  elif name=='br':nxt=v
  elif name in ['brtrue','brfalse']:
   value=stack.pop();truth=value is not None and value is not False and value!=0
   if truth==(name=='brtrue'):nxt=v
  elif name in ['beq','bne.un','bge','bgt','ble','blt']:
   second=stack.pop();first=stack.pop();passed={'beq':first==second,'bne.un':first!=second,'bge':first>=second,'bgt':first>second,'ble':first<=second,'blt':first<second}[name]
   if passed:nxt=v
  else:raise AssertionError((hex(pc),name))
  assert len(stack)<=b.max_stack
  pc=nxt
 raise AssertionError('loop')

def task(reward,status=0):return {'status':status,'config':None if reward is None else [reward,1]}
# Only status 0 is refreshable. Already-dispatched/completed scrolls do not count.
for status in [1,2]:assert dispatch([task(40011,status),task(1002)])[0]==['refresh']
for order in [[task(40011),task(1002)],[task(1002),task(40011)]]:
 actions,state=dispatch(order);assert actions==[] and state['egskip_dispatch_scroll_stop_v08']=='1'
assert dispatch([task(40011,1)])[0]==[]
for kwargs in [dict(enabled=False),dict(top=False),dict(pending=True),dict(diamonds=9),dict(price=None),dict(price=0),dict(price=-1),dict(broken=True),dict(latch='1')]:assert dispatch([task(1002)],**kwargs)[0]==[],kwargs
assert dispatch([task(1002)],now=9)[0]==['refresh'] # no fixed two-second pacing
assert dispatch([])[0]==[]
assert dispatch(None)[0]==[]
assert dispatch([None])[0]==[]
assert dispatch([task(None)])[0]==[]
assert dispatch([{'status':0,'config':[]}])[0]==[]
assert dispatch([task(1002)],diamonds=10)[0]==['refresh']
assert dispatch([task(1002)],diamonds=14,price=15)[0]==[]
assert dispatch([task(1002)],diamonds=15,price=15)[0]==['refresh']
# A found result latches across subsequent polls, including after it is manually dispatched.
_,found=dispatch([task(40011)])
assert dispatch([task(1002)],latch=found['egskip_dispatch_scroll_stop_v08'])[0]==[]
# Turning off/on toggles the epoch in RootOps, immediately rearming; other switch changes do not.
assert dispatch([task(1002)],epoch=False,latch='1')[0]==['refresh']
assert dispatch([task(1002)],epoch=False,latch='2')[0]==[]
assert dispatch([task(40011)],epoch=False)[1]['egskip_dispatch_scroll_stop_v08']=='2'
print('Dispatch IL passed: eligible-task filtering, exact scroll ID, complete-list scan, balance/config/null guards, pending requests, page isolation, immediate response-driven pacing, persistent stop latch and rearm epoch.')
