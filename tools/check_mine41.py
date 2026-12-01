from check_quiet21 import guard
from check_daily import *
from struct import pack
N=1728000000
orig=dnfile.dnPE(str(r/'build/original.dll'))
def native(rv):return read_method_body_from_bytes(orig.get_data(rv,1000000))
def bytescode(b):return b.raw_bytes[b.header_size:b.header_size+b.code_size]
def changed(rv):
 x,b,_,_=method(rv);return bytescode(b)[x['changed_start']:]
# Native request setter fields and the required response-notification overload.
n=bytescode(native(0xf2efc));expected=b'\x20'+pack('<i',37308)+b'\x28'+pack('<I',0x06004f01)
assert expected in n
x,b,ins,_=method(0x8f0fc);assert b'\x28'+pack('<I',0x06004e7e) in bytescode(b)[:x['before']]
s=dict(BASE)
for k,v in dict(service_turn=2,extra_phase=9,mine_detail_ready=N,mine_target=12460004068,mine_slots=1,mine_offset=3).items():s[K(k)]=str(v)
a,s=run(ON,store=s,extra={'MineCaveData':{'ConsumeEnergy':10,'SnatcherBasicInfo':None}},inventory={1039:90})
assert len(a)==1 and a[0][0].endswith('34118') and a[0][1]['PlayerId']==12460004068
assert s['egskip_mine43_ui']=='0' and s[K('pending')]=='mine_team78'
assert s[K('mine_slots')]=='1' and s[K('pending')]=='mine_team78'
# Real complete handler/data updates and bus notification are preserved in both
# native and automatic bodies. All IDs/slots still come from an actual response.
def sem(i):
 n=i.opcode.name;v=getattr(i.operand,'value',i.operand)
 if n.startswith(('br','beq','bne','bge','ble','bgt','blt','leave')):return (n.removesuffix('.s'),'branch')
 return (n,v)
x,b,ins,_=method(0x667cc);ci=[i for i in ins.values() if i.offset>=b.header_size+x['changed_start']];ni=native(0x667cc).instructions[:-1]
assert [sem(i) for i in ci[:len(ni)]]==[sem(i) for i in ni]
assert any(i.opcode.name=='call' and getattr(i.operand,'value',0)==0x06004ef9 for i in ci)
for rv in [0x12982f,0x1267d8]:
 assert guard(rv,mask=ON,state={K('reply_bg'):'1'})[0]=='blocked'
 assert guard(rv,mask=ON,state={K('reply_bg'):'0'})[0]=='native'
 assert guard(rv,mask=0,state={K('reply_bg'):'1'})[0]=='native'
# Tip/report telemetry is optional and scoped to a recently sent mine. Original
# feedback remains byte-identical and is not turned into a success/failure ACK.
for rv,arg0,arg1 in [(0x3abd6,'ChallengeTooFrequent',0),(0x3abf8,'ServerBusy',0),(0x402ff,'NetworkSendError',0),(0x41a38,101,'server message')]:
 x,b,_,_=method(rv);assert bytescode(b)[x['original_start']:x['changed_start']]==bytescode(native(rv))
 for mask,stamp,expected in [(ON,N,True),(ON,N-31,False),(0,N,False),(ON,0,False)]:
  ss=dict(BASE);ss[K('mine_sent_at')]=str(stamp);ss[K('mine_target')]='12460004068';ss[K('pending')]='mine_snatch';ss[K('mine_slots')]='1'
  _,out=run(mask,rv=rv,store=ss,arg0_override41=arg0,arg1=arg1)
  assert bool(out.get(K('log_req')))==expected
  assert out[K('pending')]=='mine_snatch' and out[K('mine_slots')]=='1'
  if expected:assert str(arg0) in out[K('log_req')]
print('Mine41 passed: native rival-team34118 entry (0.41); separate 37308 result bus preserved; send-return is not a slot ACK; byte-identical 37308 native data and completion bus; quiet UI-only callbacks/manual preservation; recent correlated tips/errors retained without altering pending/slots. Offline tests do not prove a server rejection reason or live 3-slot fill.')
