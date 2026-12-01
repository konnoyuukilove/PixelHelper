from check_daily import *
s=dict(BASE);_,s=run(524288,store=s,full_prefix=True);assert 'Main' in s['red_refresh_views']
s=dict(BASE);_,s=run(ON|524288,store=s,full_prefix=True,top={'type':0x02001025});assert not s.get('closed_chain22')
s=dict(BASE);_,s=run(524288,store=s,full_prefix=True,top={'type':0x02001025});assert not s.get('closed_chain22')
s=dict(BASE);_,s=run(ON|524288,store=s,full_prefix=True,top={'type':0x02000001});assert not s.get('closed_chain22')
assert method(0x7f6e4)[0]['before']>0
assert method(0x3b92c)[0]['before']>0
assert method(0x3b7ec)[0]['flag']==524288
from check_red83 import render,cfg
for ident in [54,70,61,66,82]:
 actions,_=run(524288,rv=0x7f6e4,arg1=ident);assert actions==[('return',0)]
 assert len(render(cfg(ident))[0])==1
print('83 red policy tested through actual generated renderer and concrete native IDs')
# Execute the real HandleSingleRedDot body for an already-instantiated native marker.
b=read_method_body_from_bytes(p.get_data(0x3b7ec,10000));ins={i.offset:i for i in b.instructions};ks=list(ins);after={k:ks[j+1] if j+1<len(ks) else None for j,k in enumerate(ks)}
def existing_marker(hidden):
 config={0x040000e7:57,0x040000ed:0,0x040000ee:'Main',0x040000ef:'Bottom/Btn_hero'}
 stack=[];loc={};pc=b.header_size;destroyed=[];marker=object();parent=object();view=object()
 for _ in range(200):
  i=ins[pc];n=i.opcode.name;v=getattr(i.operand,'value',i.operand);nxt=after[pc]
  if n=='ret':return destroyed
  elif n=='ldarg.0':stack.append(config)
  elif n.startswith('ldloc') and not n.startswith('ldloca'):stack.append(loc[v.index if hasattr(v,'index') else int(n[-1])])
  elif n.startswith('stloc'):loc[v.index if hasattr(v,'index') else int(n[-1])]=stack.pop()
  elif n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n=='ldnull':stack.append(None)
  elif n.startswith('ldc.i4.') and n!='ldc.i4.s':stack.append(int(n[-1]))
  elif n=='ldfld':stack.append(stack.pop()[v])
  elif n=='ldflda':stack.append(stack.pop()[v])
  elif n in ['call','callvirt']:
   if v==0x0a000468:stack.append('red data')
   elif v==0x0600628b:stack.pop();stack.pop();stack.append(not hidden)
   elif v==0x06004ee2:stack.pop();stack.append(view)
   elif v in [0x0a000051,0x0a000085,0x0a00003e]:y=stack.pop();z=stack.pop();stack.append(z!=y if v==0x0a00003e else z==y)
   elif v==0x0a00046d:stack.pop();stack.pop();stack.pop();stack.pop();stack.append(parent)
   elif v==0x0a00018e:stack.append(stack.pop())
   elif v==0x0a0000a0:stack.append(str(stack.pop()))
   elif v==0x0a0001cf:y=stack.pop();stack.append(stack.pop()+y)
   elif v==0x0a000266:stack.pop();stack.pop();stack.append(marker)
   elif v==0x0a00004f:stack.append(stack.pop())
   elif v==0x0a0001e5:destroyed.append(stack.pop())
   else:raise AssertionError(hex(v))
  elif n.startswith(('beq','bne')):y=stack.pop();z=stack.pop();nxt=v if (z!=y if n.startswith('bne') else z==y) else nxt
  elif n.startswith('brfalse'):nxt=v if not stack.pop() else nxt
  elif n.startswith('brtrue'):nxt=v if stack.pop() else nxt
  elif n.startswith('br'):nxt=v
  else:raise AssertionError(n)
  pc=nxt
 raise AssertionError('loop')
assert len(existing_marker(True))==1 and existing_marker(False)==[]
print('Native HandleSingleRedDot executes Destroy on an existing marker when hidden, preserves it on opt-out; server red-dot data is untouched.')
