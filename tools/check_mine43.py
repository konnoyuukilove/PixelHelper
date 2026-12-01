from check_daily import *
from struct import pack
N=1728000000;TARGET=12460004596
orig=dnfile.dnPE(str(r/'build/original.dll'))
def raw(b):return b.raw_bytes[b.header_size:b.header_size+b.code_size]
def native(rv):return read_method_body_from_bytes(orig.get_data(rv,1000000))
def changed(rv):
 x,b,_,_=method(rv);return raw(b)[x['changed_start']:]
def fixture(stage=1):
 s=dict(BASE)
 for k,v in dict(pending='mine_snatch',sent=N,mine_sent_at=N,mine_sent_target=TARGET,mine_target=TARGET,mine_slots=1).items():s[K(k)]=str(v)
 s['egskip_mine43_ui']=str(stage);s['egskip_mine42_state']='ui';return s
window={'type':0x0200106a,0x0a000448:False,0x0a001360:9}
def simulate(which,s,**kw):
 return run(kw.pop('mask',ON),rv=manifest['mine43'][which+'_rva'],segment42=manifest['mine43'][which+'_segment'],arg0_override41=kw.pop('window',window),top=kw.pop('top',window),store=s,extra={'MineCaveData':{'PlayerId':kw.pop('target',TARGET)}},**kw)
def timer(actions):return [(d['delay'],d['fn']) for n,d in actions if n=='deferred_pump34']
s=fixture();a,s=simulate('init',s);assert timer(a)==[(650,0x06006e29)] and s['egskip_mine43_ui']=='2'
a,s=simulate('timer',s);assert [n for n,_ in a]==['native_one_key','deferred_pump34'] and s['egskip_mine43_ui']=='3'
a,s=simulate('timer',s,now=N+2);assert [n for n,_ in a]==['native_confirm'] and s['egskip_mine43_ui']=='4' and s[K('sent')]==str(N+2)
a,s=simulate('timer',s,now=N+3);assert not a
for which,stage in [('init',1),('timer',2),('timer',3)]:
 for kw in [dict(mask=0),dict(window=dict(window),target=TARGET+1),dict(now=N+16),dict(window={**window,0x0a000448:True}),dict(window={**window,0x0a001360:4}),dict(window={'type':0x020010c0})]:
  a,_=simulate(which,fixture(stage),**kw);assert not a,(which,stage,kw,a)
 s=fixture(stage);s[K('pending')]='quick_data';a,_=simulate(which,s);assert not a
 if which=='timer':
  a,_=simulate(which,fixture(stage),top=None);assert not a
  s=fixture(stage);s[K('pending')]='quick_data';s[K('park27_pending')]='mine_snatch'
  a,s=simulate(which,s);assert s[K('pending')]=='quick_data'
  if stage==3:assert s[K('park27_sent')]==str(N)
for rv in [0xf09fc,0xf503f]:assert changed(rv)[:native(rv).code_size-1]==raw(native(rv))[:-1]
for token in [0x6dfb,0x6df5]:
 row=p.net.mdtables.MethodDef.rows[token-1];old=orig.net.mdtables.MethodDef.rows[token-1]
 assert row.Signature.value==old.Signature.value
 if token==0x6dfb:assert p.get_data(row.Rva,len(raw(native(old.Rva))))==orig.get_data(old.Rva,len(raw(native(old.Rva))))
 else:
  x,b,_,_=method(old.Rva);assert raw(b)[x['original_start']:x['changed_start']]==raw(native(old.Rva))
seq=b'\x20'+pack('<i',37308)+b'\x28'+pack('<I',0x06004f01);assert seq in raw(native(0xf2efc))
x,b,_,_=method(0x8f0fc);worker=raw(b)[:x['before']]
assert b'\x28'+pack('<I',0x06004e7e) in worker and b'\x28'+pack('<I',0x06004f02) not in worker
assert b'\x73'+pack('<I',0x06002fd8) in worker
assert 0x1736a8 not in rows and manifest['rpc42']['disabled']
def gate43(mask):
 x,b,ins,after=method(0xf503f);pc=b.header_size+x['before'];stack=[]
 for _ in range(20):
  if pc==b.header_size+x['original_start']:return 'native'
  if pc==b.header_size+x['changed_start']:return 'changed'
  i=ins[pc];v=getattr(i.operand,'value',i.operand);n=i.opcode.name;nxt=after[pc]
  if n=='ldstr':stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n=='call':assert v==0x0a0000e1;stack.append(bool(mask&int(stack.pop().rsplit('feature',1)[1])))
  elif n=='or':a=stack.pop();stack.append(bool(stack.pop() or a))
  elif n=='brtrue':nxt=v if stack.pop() else nxt
  else:raise AssertionError(n)
  pc=nxt
 raise AssertionError('gate loop')
assert gate43(262144)=='changed' and gate43(65536)=='changed' and gate43(0)=='native'
print('Mine43 native34118 -> native initialization -> one-key -> confirm; 650ms two-stage sequence; ownership/current/type/target/disposal/off/expiry guards; exactly-once submit; original native bodies and callback gates preserved. No device/server test.')
