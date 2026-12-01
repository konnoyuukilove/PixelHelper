import sys,math,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
root=Path(__file__).resolve().parents[1];original=dnfile.dnPE(str(root/'build/original.dll'));p=dnfile.dnPE(str(root/'build/runtime.dll'));rows={r['original_rva']:r for r in json.loads((root/'runtime_manifest.json').read_text())['methods']}
def task(id=1,status=0,reward=40011,left=14400):return {'id':id,'status':status,'left':left,'config':{0x040002df:[reward,1]}}
def execute(rva,*,mask=131072,count=14,reserve=3,tasks=None,t=None,diamonds=100,interval=720,base=1,heroes=3,condition=True,top=True,store=None,arg1=None,epoch=True,refresh_pending=False,updating=False,post=False):
 r=rows[rva];b=read_method_body_from_bytes(p.get_data(r['new_rva'],1000000));ins={i.offset:i for i in b.instructions};pcs=list(ins);after={k:pcs[j+1] if j+1<len(pcs) else None for j,k in enumerate(pcs)};stops={b.header_size+r['original_start'],b.header_size+r['changed_start']}
 t=t or task();tasks=tasks if tasks is not None else [t];self={0x4004472:refresh_pending,0x4004468:t,0x4004469:t['config']};data={0x4003af3:{'tasks':tasks,'remaining':count}};values={} if store is None else dict(store);stack=[];locals={};actions=[];pc=b.header_size
 if post:
  ob=read_method_body_from_bytes(original.get_data(rva,1000000));pc=b.header_size+r['changed_start']+ob.code_size-1;stops=set()
  if rva==0x5cbe8:pc=next(i.offset for i in b.instructions if i.offset>=b.header_size+r['changed_start'] and i.opcode.name=='ldstr' and p.net.user_strings.get(i.operand.value&0xffffff).value=='egskip_dispatch_operation_kind_v10')
 for _ in range(30000):
  if pc in stops:assert not stack;return actions,values
  i=ins[pc];name=i.opcode.name;v=i.operand.value if hasattr(i.operand,'value') else i.operand;nxt=after[pc]
  if name=='ldarg.0':stack.append(self)
  elif name=='dup':stack.append(stack[-1])
  elif name=='pop':stack.pop()
  elif name=='ldarg.1':stack.append(arg1)
  elif name=='ldnull':stack.append(None)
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
  elif name in ['conv.r.un','conv.r4','conv.r8']:stack.append(float(stack.pop()))
  elif name in ['add','sub','div']:
   y=stack.pop();x=stack.pop();stack.append(x+y if name=='add' else x-y if name=='sub' else x/y)
  elif name=='or':y=stack.pop();stack.append(stack.pop()|y)
  elif name in ['call','callvirt']:
   if v==0x0a0000e1:
    path=stack.pop();suffix=path.rsplit('/',1)[1]
    if suffix=='reserve-updating':value=updating
    elif suffix.startswith('reserve'):value=reserve is not None and int(suffix[7:])==reserve
    else:
     bit=int(suffix[7:]);value=epoch if bit==131073 else True if bit==4097 else bool(mask&bit)
    stack.append(value)
   elif v==0x06004edd:stack.append(self if top else {})
   elif v==0x06004f0c:stack.pop();stack.append(1728000000)
   elif v==0x0a000051:y=stack.pop();stack.append(stack.pop() is y)
   elif v==0x0a000085:y=stack.pop();stack.append(stack.pop()==y)
   elif v==0x06004ec0:stack.append(values.get(stack.pop()))
   elif v==0x0a000290:stack.append(stack.pop() in [None,''])
   elif v==0x0a00017f:stack.append(int(stack.pop()))
   elif v==0x0a0001cf:y=stack.pop();stack.append(str(stack.pop() or '')+str(y or ''))
   elif v==0x06004ec1:y=stack.pop();values[stack.pop()]=y
   elif v==0x0a0000ec:stack.append(str(stack.pop()))
   elif v==0x0a000647:stack.append(data)
   elif v==0x060027fa:stack.append(stack.pop()['remaining'])
   elif v==0x060027fe:stack.append(stack.pop()['tasks'])
   elif v==0x0a000648:stack.append({'tasks':stack.pop(),'index':-1})
   elif v==0x0a000649:e=stack.pop();stack.append(e['tasks'][e['index']])
   elif v==0x0a00064a:e=stack.pop();e['index']+=1;stack.append(e['index']<len(e['tasks']))
   elif v==0x0a000019:stack.pop()
   elif v in [0x060027eb,0x060027e7,0x060027e9,0x060027ed]:stack.append(stack.pop()[{0x060027eb:'status',0x060027e7:'id',0x060027e9:'config',0x060027ed:'left'}[v]])
   elif v==0x2b00049b:stack.append(stack.pop())
   elif v==0x2b00049c:stack.pop();stack.append({0x040002e8:interval,0x040002e9:base,0x040002ea:10})
   elif v==0x0a000480:stack.append('controller')
   elif v==0x06004fb1:taskarg=stack.pop();stack.pop();actions.append(('open',taskarg['id']))
   elif v==0x06004fa6:taskid=stack.pop();stack.pop();actions.append(('claim',taskid))
   elif v==0x0a00048f:stack.append('items')
   elif v==0x0600602c:assert stack.pop()==1001;stack.pop();stack.append(diamonds)
   elif v==0x0a0006d8:stack.append(math.ceil(stack.pop()))
   elif v==0x06004fa9:stack.pop();stack.pop();stack.append(list(range(heroes)))
   elif v==0x0a00063d:stack.append(len(stack.pop()))
   elif v in [0x06006d8c,0x06006d8d,0x06006d8e]:
    stack.pop();stack.pop();stack.pop();actions.append(({0x06006d8c:'select',0x06006d8d:'dispatch',0x06006d8e:'speed'}[v],t['id']))
   elif v==0x06006d83:stack.pop();stack.append(condition)
   elif v==0x06006dba:stack.pop();actions.append(('refresh',))
   elif v==0x0a000052:stack.pop()
   else:raise AssertionError((hex(rva),hex(v)))
  elif name=='ret':assert not stack;return actions,values
  elif name=='br':nxt=v
  elif name in ['brtrue','brfalse']:
   value=stack.pop();truth=value is not None and value is not False and value!=0
   if truth==(name=='brtrue'):nxt=v
  elif name in ['beq','bne.un','bge','bge.un','ble','ble.un','blt','blt.un']:
   y=stack.pop();x=stack.pop();passed={'beq':x==y,'bne.un':x!=y,'bge':x>=y,'bge.un':x>=y,'ble':x<=y,'ble.un':x<=y,'blt':x<y,'blt.un':x<y}[name]
   if passed:nxt=v
  else:raise AssertionError((hex(rva),hex(pc),name))
  assert len(stack)<=b.max_stack,(hex(rva),len(stack),b.max_stack)
  pc=nxt
 raise AssertionError('loop')
PENDING='egskip_dispatch_operation_epoch_v10';PID='egskip_dispatch_operation_task_v10'
# Thresholds are user-configurable. Every boundary must stop, not issue a final request.
for reserve in range(31):
 for count in [0,3,4,9,10,11,14,30]:
  for status in [0,1,2]:
   actions,_=execute(0xef814,count=count,reserve=reserve,tasks=[task(status=status)])
   expected=[] if count<=reserve else [('claim',1)] if status==2 else [('open',1)] if status==0 or count>=10 else []
   assert actions==expected,(reserve,count,status,actions,expected)
for count in [0,1,3]:assert execute(0xef814,count=count,reserve=None)[0]==[]
# Prioritize completed scrolls, then existing running tasks at ten or above, then unstarted tasks.
a,_=execute(0xef814,tasks=[task(id=1),task(id=2,status=1),task(id=3,status=2)]);assert a==[('claim',3)]
assert execute(0xef814,count=11,tasks=[task(id=1),task(id=2,status=1)])[0]==[('open',2)]
assert execute(0xef814,count=10,tasks=[task(id=1),task(id=2,status=1)])[0]==[('open',2)]
assert execute(0xef814,tasks=[task(reward=1001)])[0]==[]
# The native team-selection and dispatch routes are used, only above the selected reserve.
for count in [3,4,10,11,30]:
 a,st=execute(0xee9e8,count=count,t=task(status=0));assert a==([] if count<=3 else [('select',1),('dispatch',1)])
for count in [3,4,10,11,30]:
 a,st=execute(0xee9e8,count=count,t=task(status=1));assert a==([('speed',1)] if count>=10 else [])
assert execute(0xee9e8,count=11,t=task(status=1),diamonds=20)[0]==[] # native price is 21
assert execute(0xee9e8,count=11,t=task(status=1),diamonds=21)[0]==[('speed',1)]
for kw in [dict(interval=0),dict(diamonds=0),dict(top=False),dict(updating=True)]:assert execute(0xee9e8,t=task(status=1),**kw)[0]==[]
assert execute(0xee9e8,heroes=0)[0]==[]
assert execute(0xee9e8,condition=False)[0]==[('select',1)]
assert execute(0xee9e8,t=task(reward=1001))[0]==[]
# A request remains locked until an update for the matching task; toggling re-arms the epoch.
_,state=execute(0xee9e8,t=task(id=5,status=1));assert state[PENDING]=='1'
assert execute(0xef814,store=state)[0]==[]
_,different=execute(0x73f6c,arg1=task(id=6),store=state,post=True);assert different[PENDING]=='1'
_,same=execute(0x73f6c,arg1=task(id=5),store=state,post=True);assert same[PENDING]==''
assert execute(0xef814,store=state,epoch=False)[0]==[('open',1)]
_,claimed=execute(0x44d31,arg1=5);assert claimed[PENDING]=='1' and claimed[PID]=='5'
_,removed=execute(0x73fec,arg1=5,store=claimed);assert removed[PENDING]==''
# When combined with refresh, reaching the reserve or having a request in flight blocks both.
assert execute(0xef814,mask=131072|4096,count=3,tasks=[task(reward=1001)])[0]==[]
assert execute(0xef814,mask=131072|4096,count=4,tasks=[task(reward=1001)])[0]==[('refresh',)]
assert execute(0xef814,mask=131072|4096,count=14,tasks=[task(reward=1001)],store=state)[0]==[]
print('Dispatch operation IL passed: 0–30 configurable reserves, exact 10/11 and 3/4 boundaries, scroll-only priority, native select/dispatch, cost-21 affordability, request/ack ID locking, rearm, empty heroes, page and shared-refresh pause guards.')

# Existing tasks at ten must be cleared even when their reward is not a scroll.
assert execute(0xef814,count=10,tasks=[task(status=1,reward=1001)])[0]==[('open',1)]
assert execute(0xee9e8,count=10,t=task(status=1,reward=1001))[0]==[('speed',1)]
assert execute(0xee9e8,count=9,t=task(status=1,reward=1001))[0]==[]
# Starting a task requires task acknowledgement AND a changed native visible quota.
_,st=execute(0xee9e8,count=4,reserve=3,t=task(id=7));assert st[PENDING]=='1' and st['egskip_dispatch_quota_before_v12']=='4'
_,waiting=execute(0x73f6c,count=4,arg1=task(id=7,status=1),store=st,post=True);assert waiting[PENDING]=='1' and waiting['egskip_dispatch_operation_kind_v10']=='quota_wait'
_,unlocked=execute(0x5cbe8,count=3,store=waiting,post=True);assert unlocked[PENDING]==''
assert execute(0xef814,count=3,store=unlocked)[0]==[]
# The count update can also arrive before the task update.
_,first=execute(0x5cbe8,count=3,store=st,post=True);assert first[PENDING]=='1'
_,second=execute(0x73f6c,count=3,arg1=task(id=7,status=1),store=first,post=True);assert second[PENDING]==''

# The page engine pauses only for an enabled daily lane's owned request.
owned32={'egskip_daily32_dispatch32_pending':'dispatch_speed'}
assert execute(0xef814,mask=131072|262144,store=owned32)[0]==[]
assert execute(0xef814,mask=131072,store=owned32)[0]==[('open',1)]
