from check_daily import *
from struct import pack
orig=dnfile.dnPE(str(r/'build/original.dll'))
N=1794240000

def native(rv):return read_method_body_from_bytes(orig.get_data(rv,20000))
def raw(b):return b.raw_bytes[b.header_size:b.header_size+b.code_size]
def changed(rv):
 x,b,_,_=method(rv);return raw(b)[x['changed_start']:]
# Native initialization and its finite lock remain byte-identical; the obsolete
# synchronous adjustment is absent from the initializer's appended code.
nb=native(0x11cc5c);c=changed(0x11cc5c)
assert c[:nb.code_size-1]==raw(nb)[:-1]
assert b'\x20'+pack('<i',600)+b'\x28'+pack('<I',0x06004f24) in c
append=c[nb.code_size:]
assert b'\xfe\x06'+pack('<I',0x06006e29) in append
assert b'\x28'+pack('<I',0x06007263) not in append
# Retain native Start's 1000ms recovery and its existing current-team request.
x,b,_,_=method(0xf2efc);assert raw(b)[x['original_start']:x['changed_start']]==raw(native(0xf2efc))
assert b'\x20'+pack('<i',1000) in raw(native(0xf2efc))
# Off stays fully native. New public visibility preserves original signatures.
for token in [0x6e29,0x7263]:
 row=p.net.mdtables.MethodDef.rows[token-1];assert row.Flags.mdPublic
 assert row.Signature.value==orig.net.mdtables.MethodDef.rows[token-1].Signature.value

def simulate(rv,*,kind=4,enemy=True,multi=False,disposed=False,current=True,on=True,typed=True,stamp=0,now=N):
 x,b,ins,after=method(rv);nb=native(rv)
 pc=b.header_size+(x['changed_start']+nb.code_size if rv in [0x11cc5c,0xf503f] else 0)
 stop=b.header_size+x['before'] if rv in [0xf2efc,0x11d4f8] else -1
 self={'type':0x020010c0 if typed else 0x02000001,0x0a000448:disposed,0x40045d9:kind,0x4004491:{'enemy':object() if enemy else None,'multi':multi}}
 stack=[];state={'egskip_arena39_stamp':str(stamp)};events=[]
 for _ in range(3000):
  if pc==stop:assert not stack;events.append(('native',rv));return events,state
  i=ins[pc];n=i.opcode.name;v=i.operand.value if hasattr(i.operand,'value') else i.operand;nxt=after[pc]
  if n=='ldarg.0':stack.append(self)
  elif n=='ldnull':stack.append(None)
  elif n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n=='ldc.i4':stack.append(v)
  elif n.startswith('ldc.i4.'):stack.append(-1 if n.endswith('m1') else int(n[-1]))
  elif n=='ldfld':stack.append(stack.pop()[v])
  elif n=='isinst':obj=stack.pop();stack.append(obj if obj['type']==v else None)
  elif n=='castclass':assert stack[-1]['type']==v
  elif n in ['box','conv.i8','conv.i4','nop']:pass
  elif n=='ldftn':stack.append(v)
  elif n=='dup':stack.append(stack[-1])
  elif n=='pop':stack.pop()
  elif n in ['add','sub']:
   y=stack.pop();z=stack.pop();stack.append(z+y if n=='add' else z-y)
  elif n=='br':nxt=v
  elif n in ['brfalse','brtrue']:
   if bool(stack.pop())==(n=='brtrue'):nxt=v
  elif n in ['beq','bge','blt']:
   y=stack.pop();z=stack.pop()
   if (z==y if n=='beq' else z>=y if n=='bge' else z<y):nxt=v
  elif n=='newobj':assert v==0x0a0000ab;fn=stack.pop();obj=stack.pop();stack.append((obj,fn))
  elif n in ['call','callvirt']:
   if v==0x0a0000e1:stack.pop();stack.append(on)
   elif v==0x06004edd:stack.append(self if current else {})
   elif v in [0x0a000051,0x0a000085]:y=stack.pop();z=stack.pop();stack.append(z==y)
   elif v==0x06005c3d:stack.append(stack.pop()['enemy'])
   elif v==0x06005bef:stack.append(stack.pop()['multi'])
   elif v==0x06004ec0:stack.append(state.get(stack.pop()))
   elif v==0x06004ec1:y=stack.pop();state[stack.pop()]=y
   elif v==0x0a000290:stack.append(stack.pop() in [None,''])
   elif v==0x0a00017f:stack.append(int(stack.pop()))
   elif v==0x0a0000ec:stack.append(str(stack.pop()))
   elif v==0x06004f0c:stack.pop();stack.append(now)
   elif v==0x0a0001cf:y=stack.pop();z=stack.pop();stack.append(str(z or '')+str(y or ''))
   elif v==0x06004eee:
    fn=stack.pop();delay=stack.pop();assert fn[0] is self;events.append(('timer',delay,fn[1]));stack.append(1)
   elif v==0x06007263:assert stack.pop() is self;events.append(('adjust',))
   elif v==0x06006df5:assert stack.pop() is None and stack.pop() is None and stack.pop() is self;events.append(('start',))
   else:raise AssertionError(('unsupported',hex(v),n,hex(pc)))
  elif n=='ret':assert not stack;return events,state
  else:raise AssertionError((n,hex(pc)))
  pc=nxt
 raise AssertionError('loop')

for kind in [0,1,2,3,4,5,8,9,13,19,1001,1002,1003,1004]:
 for enemy in [False,True]:
  e,s=simulate(0x11cc5c,kind=kind,enemy=enemy,current=False,stamp=N)
  assert ('timer',650,0x06006e29) in e if kind in [4,13,1001] and enemy else not e
  assert s['egskip_arena39_stamp']=='0'
for multi,expected in [(False,[('start',)]),(True,[('adjust',)])]:
 assert simulate(0xf503f,multi=multi)[0]==expected
 for kw in [dict(disposed=True),dict(current=False),dict(on=False),dict(typed=False),dict(enemy=False),dict(kind=1003),dict(stamp=N)]:
  assert simulate(0xf503f,multi=multi,**kw)[0]==[]
for rv in [0xf2efc,0x11d4f8]:
 e,s=simulate(rv);assert e==[('native',rv)] and s['egskip_arena39_stamp']==str(N)
 for stamp in [N,N-1,N-2]:assert simulate(rv,stamp=stamp)[0]==[]
 assert simulate(rv,stamp=N-3)[0]==[('native',rv)]
 e,s=simulate(rv,on=False,stamp=N);assert e==[('native',rv)] and s['egskip_arena39_stamp']==str(N)
 e,s=simulate(rv,kind=1003,stamp=N);assert e==[('native',rv)] # defense edit stays native
# Native timer unlock runs first; no replacement global/unconditional unlock.
nt=native(0xf503f);assert changed(0xf503f)[:nt.code_size-1]==raw(nt)[:-1]
print('Arena39 passed: exact 600ms native initializer; 650ms deferred single/multi branching; current/disposed/off/defense guards; manual race dedup and 3s retry; native 1s input recovery and saved team retained. Host IL simulation only.')
