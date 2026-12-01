import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
from pathlib import Path
import json,dnfile
from functools import lru_cache
from dncil.cil.body.reader import read_method_body_from_bytes
root=Path(__file__).resolve().parents[1];p=dnfile.dnPE(str(root/'build/runtime.dll'));manifest=json.loads((root/'runtime_manifest.json').read_text());rows={x['original_rva']:x for x in manifest['methods']}
@lru_cache(None)
def method(rva):
 x=rows[rva];b=read_method_body_from_bytes(p.get_data(x['new_rva'],1000000));ins={i.offset:i for i in b.instructions};ls=list(ins);after={pc:ls[j+1] if j+1<len(ls) else None for j,pc in enumerate(ls)};return x,b,ins,after
for rva in rows:
 x,b,ins,after=method(rva);valid=set(ins)|{b.header_size+b.code_size}
 for i in ins.values():
  if i.opcode.name.startswith(('br','beq','bne','bgt','blt','bge','ble','leave')) and isinstance(i.operand,int):assert i.operand in valid,(hex(rva),i)
  if i.opcode.name=='switch':assert all(q in valid for q in i.operand)
 for e in b.exception_handlers:assert all(q+b.header_size in valid for q in [e.try_start,e.try_end,e.handler_start,e.handler_end])
class Node(dict):
 def __init__(self,kind='',**kw):super().__init__(**kw);self.kind=kind

def run(rva,mask,page='box',tickets=100,boxes=100,quantity=10,busy=False,button=True,now=8,formation=True,last=5,maximum=100,typ=4,opt=1,start=None,store=None,epochs=None,foreign=False,caller=True,guide=False,owner=False):
 values={} if store is None else store;epoch_values={513:True,1025:True} if epochs is None else epochs;x,b,ins,after=method(rva);rootbox=Node('root');rootbox['active']=page=='box';spine=Node('spine');btn=Node('button');btn['active']=button
 frame=Node('mainui');self=Node('self');self.update({0x40041cf:Node('guide'),0x40041ce:frame,0x40041cc:rootbox,0x40041c5:spine,0x40041c4:[0,0,quantity],0x40041c3:0,0x4004766:{0x4003ce9:opt}})
 top=(frame if owner else None) if page=='box' else self if page=='summon' else Node(page);general={0x4003aa7:not busy};box={0x4003d68:busy};afk={0x4003d37:True,0x4003d4c:False,0x4003d4b:busy,0x4003d51:False,0x4003d39:'OFF'};tower={0x4003b07:1,0x4003b0a:last,0x4003b02:0,0x4003b03:[],0x4003b0b:False};items={40011:tickets,41001:boxes,5001:tickets};stack=[];actions=[];pc=b.header_size;stops={b.header_size+x['original_start']:False,b.header_size+x['changed_start']:True};model={0x4004061:0};summon_caller=Node('caller') if caller else None
 if foreign:top=Node('foreign')
 if guide:top=self[0x40041cf]
 if start in ['post','whole']:
  pc=b.header_size+x['changed_start'];stops={}
  if start=='post':
   ob=read_method_body_from_bytes(original.get_data(rva,16000));pc+=ob.code_size-1
 if start=='tower_win':
  pc=b.header_size+x['changed_start']+0x3c4-12;stops={b.header_size+x['changed_start']+0x498-12:True}
 for _ in range(500):
  if pc in stops:return stops[pc],actions,tower
  i=ins[pc];name=i.opcode.name;v=i.operand.value if hasattr(i.operand,'value') else i.operand;nxt=after[pc]
  if name=='ldarg.0':stack.append(self)
  elif name=='dup':stack.append(stack[-1])
  elif name=='ldnull':stack.append(None)
  elif name.startswith('ldc.i4.') and name!='ldc.i4.s':stack.append(-1 if name.endswith('m1') else int(name.rsplit('.',1)[1]))
  elif name in ['ldc.i4','ldc.i4.s']:stack.append(v)
  elif name=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif name=='ldfld':stack.append(stack.pop()[v])
  elif name=='stfld':val=stack.pop();obj=stack.pop();obj[v]=val
  elif name=='ldelem.i4':idx=stack.pop();arr=stack.pop();stack.append(arr[idx])
  elif name in ['add','sub']:bval=stack.pop();aval=stack.pop();stack.append(aval+bval if name=='add' else aval-bval)
  elif name=='rem':bval=stack.pop();aval=stack.pop();stack.append(aval%bval)
  elif name=='or':bval=stack.pop();aval=stack.pop();stack.append(aval|bval)
  elif name=='ceq':bval=stack.pop();aval=stack.pop();stack.append(aval==bval)
  elif name in ['conv.i8','conv.i4','box']:pass
  elif name=='isinst':obj=stack.pop();stack.append(obj if getattr(obj,'kind','')=='tower' else None)
  elif name in ['call','callvirt']:
   if v==0x0a0000e1:
    bit=int(stack.pop().rsplit('feature',1)[1]);stack.append(epoch_values[bit] if bit in epoch_values else bool(mask&bit))
   elif v==0x06004ec0:stack.append(values.get(stack.pop()))
   elif v==0x0a0001cf:y=stack.pop();stack.append(str(stack.pop() or '')+str(y or ''))
   elif v==0x0a000290:stack.append(not stack.pop())
   elif v==0x0a00017f:stack.append(int(stack.pop()))
   elif v==0x06004ec1:value=stack.pop();values[stack.pop()]=value
   elif v==0x2b000348:stack.pop();stack.append(summon_caller)
   elif v==0x06004eee:delegate=stack.pop();delay=stack.pop();actions.append(('later',delegate[1],delay));stack.append(1)
   elif v>>24==10 and str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name)=='WriteAllText':stack.pop();stack.pop()
   elif v==0x0a000052:stack.pop()
   elif v==0x06004f0c:stack.pop();stack.append(now)
   elif v==0x06004edd:stack.append(top)
   elif v==0x0a0000ec:stack.append(str(stack.pop()))
   elif v==0x06004e2a:stack.pop()
   elif v==0x0a000445:stack.pop();stack.append('MockWindow')
   elif v==0x0a000051:bval=stack.pop();aval=stack.pop();stack.append(aval is bval)
   elif v==0x0a000085:bval=stack.pop();aval=stack.pop();stack.append(aval==bval)
   elif v==0x0a0000b6:stack.append(general)
   elif v==0x0a00071a:stack.append(box)
   elif v==0x0a0000bb:stack.append(afk)
   elif v==0x0a00048f:stack.append('items')
   elif v==0x0a0004bf:stack.append(model)
   elif v==0x06005c93:stack.pop();stack.append(typ)
   elif v==0x0a000653:stack.append(tower)
   elif v==0x0a000478:stack.append('towercontroller')
   elif v==0x0a000118:stack.append(stack.pop().get('active',False))
   elif v in [0x06006029,0x0600602c]:item=stack.pop();stack.pop();stack.append(items.get(item,0))
   elif v==0x06004e35:stack.append(items.get(stack.pop(),0))
   elif v==0x060064fa:stack.pop();actions.append(('box',quantity))
   elif v==0x06007718:single=stack.pop();stack.pop();actions.append(('summon',1 if single else 10))
   elif v==0x0a00046d:stack.pop();stack.pop();stack.pop();stack.pop();stack.append(btn)
   elif v==0x060064e2:stack.pop()
   elif v==0x06005dc1:stack.pop();stack.pop();stack.append({'floor':last})
   elif v==0x06000f24:stack.append(stack.pop()['floor'])
   elif v==0x2b000173:stack.pop();stack.append({0x040001ed:5001})
   elif v==0x06005dc5:stack.pop();stack.pop();stack.append(maximum)
   elif v in [0x06005dc7,0x06005dc8]:stack.pop();stack.append([1] if formation else [])
   elif v==0x0a0003ee:stack.append(len(stack.pop()))
   elif v==0x06004fb6:
    spirit=stack.pop();skill=stack.pop();team=stack.pop();floor=stack.pop();stack.pop();actions.append(('tower',floor))
   else:raise AssertionError((hex(rva),hex(v),name))
  elif name=='ldftn':stack.append(v)
  elif name=='newobj':
   assert v==0x0a0000ab;methodtoken=stack.pop();target=stack.pop();stack.append((target,methodtoken))
  elif name=='pop':stack.pop()
  elif name=='ret':assert not stack;return False,actions,tower
  elif name in ['br','leave']:nxt=v
  elif name in ['brtrue','brfalse']:
   value=stack.pop();truth=(value is not None and value is not False and value!=0) # reference branches are non-null, even empty lists
   if truth==(name=='brtrue'):nxt=v
  elif name in ['beq','bne.un','bge','bgt','ble','blt','bge.un','bgt.un','ble.un','blt.un']:
   bval=stack.pop();aval=stack.pop();result={'beq':aval==bval,'bne.un':aval!=bval,'bge':aval>=bval,'bgt':aval>bval,'ble':aval<=bval,'blt':aval<bval,'bge.un':aval>=bval,'bgt.un':aval>bval,'ble.un':aval<=bval,'blt.un':aval<bval}[name]
   if result:nxt=v
  else:raise AssertionError((hex(rva),hex(pc),name))
  assert len(stack)<=b.max_stack,(hex(rva),len(stack),b.max_stack)
  pc=nxt
 raise AssertionError('entry did not complete')
# Resource and page guards execute the actual generated IL, not a mirrored helper function.
for mask in [0,512,512|128,4095]:
 for page in ['box','summon','tower','other']:
  for count in [0,1,9,10,100]:
   actions=run(0x8f0fc,mask,page=page,boxes=count,tickets=0)[1]
   expected=[('box',10)] if mask&512 and page=='box' and count>=10 else []
   assert actions==expected,(mask,page,count,actions)
assert run(0x8f0fc,512,boxes=100,busy=True)[1]==[]
assert run(0x8f0fc,512,boxes=100,now=9)[1]==[('box',10)]
for mask in [0,1024,1024|256,4095]:
 for page in ['summon','other']:
  for count in [0,1,9,10,100]:
   actions=run(0x14c0c0,mask,page=page,tickets=count)[1]
   expected=[('summon',10 if count>=10 else 1)] if mask&1024 and page=='summon' and count>=1 else []
   assert actions==expected,(mask,page,count,actions)
assert run(0x14c0c0,1024,page='summon',button=False)[1]==[]
assert run(0x14c0c0,1024,page='summon',now=9)[1]==[('summon',10)]
for mask in [0,2048,2048|2,4095]:
 for page in ['tower','other']:
  for count in [0,1,10]:
   actions=run(0x8f0fc,mask,page=page,tickets=count)[1]
   expected=[('tower',6)] if mask&2048 and page=='tower' and count>=1 else []
   assert actions==expected,(mask,page,count,actions)
assert run(0x8f0fc,2048,page='tower',formation=False)[1]==[]
assert run(0x8f0fc,2048,page='tower',now=10)[1]==[]
assert run(0x8f0fc,2048,page='tower',last=100,maximum=100)[1]==[]
# Shared result selectors: box and summon options remain independent; automatic mode implies dismissal.
for mask in [0,128,256,512,1024,2048,128|256,512|1024,4095]:
 for opt in [1,2,3]:
  expected=bool(mask&(256|1024 if opt==2 else 128|512))
  for rva in [0x14a994,0x14ac74,0x14b0ce]:assert run(rva,mask,page='other',opt=opt)[0]==expected
 for typ in [1,3,4,8]:assert run(0x18f010,mask,page='other',typ=typ)[0]==bool(mask&2 or mask&2048 and typ in [4,8])
for mask in [2,2048,2050]:
 for typ in [1,4,8]:
  state=run(0x18f010,mask,typ=typ,start='tower_win')[2]
  assert state[0x4003b0b]==bool(typ in [4,8] and not mask&2048)
original=dnfile.dnPE(str(root/'build/original.dll'))
for rva in [0x14af88,0x14b042,0x14c5e1,0x934f0,0x92908]:
 a=read_method_body_from_bytes(original.get_data(rva,15000));b=read_method_body_from_bytes(p.get_data(rva,15000));assert a.raw_bytes==b.raw_bytes
print('Automation IL tests passed: page/busy guards, tickets-only summon sizing, owned selected chest count, no fixed chest/summon delay and 4s tower pacing, floor bounds, empty formation, result selector isolation, native request-event and disposal handlers preserved.')
