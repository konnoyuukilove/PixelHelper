from check_daily import *
from copy import deepcopy
# Execute the generated renderer, retaining its original native scene/node
# lookup and Destroy path. IsVisible deliberately returns TRUE to reproduce
# a live/opaque config not handled by the old name-based JSON lookup.
x,b,ins,after=method(0x3b7ec)
def render(config,on=True,existing=True):
 stack=[];loc={};pc=b.header_size;destroyed=[];created=[];parent=object();marker=object() if existing else None;view=object();memory={}
 for _ in range(5000):
  i=ins[pc];n=i.opcode.name;v=getattr(i.operand,'value',i.operand);nxt=after[pc]
  if n=='ret':assert not stack;return destroyed,created
  elif n=='ldarg.0':stack.append(config)
  elif n.startswith('ldloc') and not n.startswith('ldloca'):stack.append(loc[v.index if hasattr(v,'index') else int(n[-1])])
  elif n.startswith('stloc'):loc[v.index if hasattr(v,'index') else int(n[-1])]=stack.pop()
  elif n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n=='ldnull':stack.append(None)
  elif n in ['ldc.i4','ldc.i4.s']:stack.append(v)
  elif n.startswith('ldc.i4.'):stack.append(int(n[-1]))
  elif n in ['ldfld','ldflda']:stack.append(stack.pop()[v])
  elif n in ['box','conv.i4']:pass
  elif n=='add':y=stack.pop();stack.append(stack.pop()+y)
  elif n=='dup':stack.append(stack[-1])
  elif n=='pop':stack.pop()
  elif n in ['call','callvirt']:
   if v==0x0a0000e1:stack.pop();stack.append(on)
   elif v==0x06004ec0:stack.append(memory.get(stack.pop()))
   elif v==0x06004ec1:value=stack.pop();memory[stack.pop()]=value
   elif v==0x0a00017f:stack.append(int(stack.pop()))
   elif v==0x0a0000ec:stack.append(str(stack.pop()))
   elif v==0x0a000468:stack.append('red data')
   elif v==0x0600628b:stack.pop();stack.pop();stack.append(True)
   elif v==0x06004ee2:stack.pop();stack.append(view)
   elif v in [0x0a000051,0x0a000085,0x0a00003e]:y=stack.pop();z=stack.pop();stack.append(z!=y if v==0x0a00003e else z==y)
   elif v==0x0a00046d:stack.pop();stack.pop();stack.pop();stack.pop();stack.append(parent)
   elif v==0x0a00018e:stack.append(stack.pop())
   elif v==0x0a0000a0:stack.append(str(stack.pop()))
   elif v==0x0a0001cf:y=stack.pop();stack.append(stack.pop()+y)
   elif v==0x0a000266:stack.pop();stack.pop();stack.append(marker)
   elif v==0x0a00004f:stack.append(stack.pop())
   elif v==0x0a0001e5:destroyed.append(stack.pop())
   elif v==0x06004e2d:created.append('red');stack.pop();stack.pop();stack.pop();stack.pop();stack.pop()
   elif v==0x0a000290:stack.append(stack.pop() in [None,''])
   else:
    row=(p.net.mdtables.MethodDef if v>>24==6 else p.net.mdtables.MemberRef).rows[(v&0xffffff)-1];name=str(row.Name)
    if name in ['ToLower','ToLowerInvariant']:stack.append(stack.pop().lower())
    elif name=='Contains':word=stack.pop();stack.append(word in stack.pop())
    else:raise AssertionError((hex(v),name))
  elif n.startswith(('beq','bne')):y=stack.pop();z=stack.pop();nxt=v if (z!=y if n.startswith('bne') else z==y) else nxt
  elif n.startswith('brfalse'):nxt=v if not stack.pop() else nxt
  elif n.startswith('brtrue'):nxt=v if stack.pop() else nxt
  elif n.startswith('br'):nxt=v
  else:raise AssertionError(n)
  pc=nxt
 raise AssertionError('loop')
def cfg(ident,view='Opaque',path='Tab/Node2'):return {0x040000e7:ident,0x040000ed:0,0x040000ee:view,0x040000ef:path}
for ident in [54,70,61,66,82,254]:
 c=cfg(ident);old=deepcopy(c);assert len(render(c)[0])==1;assert render(c,False)[0]==[];assert c==old
for view,path in [('MainUI','Btn_firstCharge'),('MainUI','Btn_mainShop'),('MainUI','Tog_mainUI1'),('MainUI','Tog_mainUI4'),('Main','Btn_mainafk_cheer'),('Main','Btn_mainafk_package'),('FriendWindow','Panel/Tog_page2'),('CommonPassWindow','Btn_buyPass')]:assert len(render(cfg(900,view,path))[0])==1,(view,path)
for view,path in [('TaskWindow','Btn_reward'),('FriendWindow','Tog_page1'),('FriendWindow','Btn_get'),('CommonPassWindow','Btn_reward'),('ActivityWindow','Btn_free')]:assert len(render(cfg(900,view,path))[0])==1,(view,path)
print('83 PASS: actual generated HandleSingleRedDot destroys existing markers with TRUE native flag and opaque numbered paths; real firstCharge/Tog_page2/buy paths hidden; all reward/receive markers hidden, opt-out and original config preserved')
