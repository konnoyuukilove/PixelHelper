from check_daily import *
import check_daily as d
import ctypes
N=1794696730
path=r/'tools/fixtures72/stalled-state.txt'
values=dict(line.split('=',1) for line in path.read_text().splitlines() if '=' in line)
assert values['busy67']=='1' and values['pending']=='' and values['serial_owner67']==''
assert int(values['last_send67'])==1794615081 and N-int(values['last_send67'])>80000
state=dict(BASE)
for label,key in [('busy67','scheduler_busy52'),('pending','pending'),('serial_owner67','serial_family47'),('serial_since67','serial_started47'),('last_send67','last_send67'),('last_ack67','last_ack67'),('sent','sent'),('manor_phase','worker_phase'),('service_turn','service_turn')]:state[K(key)]=values[label]
# Execute the actual shipped 0.71 image against the uploaded poisoned state.
raw=(r/'build/upgrade_fixtures/runtime_v71.bytes').read_bytes();buf=ctypes.create_string_buffer(raw,len(raw));lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];game_key72=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(raw)//4,game_key72)
old=dnfile.dnPE(data=buf.raw[:-4]);oldmanifest=json.loads((r/'build/runtime_manifest_v71.json').read_text())
saved=d.p,d.manifest,d.rows
try:
 d.p=old;d.manifest=oldmanifest;d.rows={x['original_rva']:x for x in oldmanifest['methods']};d.method.cache_clear()
 a,oldstate=d.run(ON,store=dict(state),now=N,full_prefix=True)
 assert not a and oldstate[K('scheduler_busy52')]=='1'
 assert str(N) in oldstate[next(k for k in oldstate if k.endswith('daily-status.txt'))]
finally:
 d.p,d.manifest,d.rows=saved;d.method.cache_clear()
# Starting a new MainScene clears only the stale guard, never pending RPCs or ledgers.
a,fixed=run(ON,rv=0x921d8,store=dict(state),now=N)
assert fixed[K('scheduler_busy52')]=='0' and fixed[K('last_send67')]==state[K('last_send67')]
a,fixed=run(ON,store=fixed,now=N);assert a and fixed[K('scheduler_busy52')]=='0',(a,fixed.get(K('scheduler_busy52')))
# A genuine nested invocation must NOT clear its outer owner's flag/finally.
a,nested=run(ON,store=dict(state),now=N);assert not a and nested[K('scheduler_busy52')]=='1'
waiting=dict(state);waiting.update({K('pending'):'friend_data',K('sent'):str(N),K('serial_family47'):'friend_data'})
_,waiting=run(ON,rv=0x921d8,store=waiting,now=N);assert waiting[K('pending')]=='friend_data' and waiting[K('serial_family47')]=='friend_data'
a,waiting=run(ON,store=waiting,now=N);assert not a and waiting[K('pending')]=='friend_data' and waiting[K('scheduler_busy52')]=='0'
# CLR exception table protects the acquired region with a real finally. Skip
# branch bypasses it, so the inner call cannot release the outer owner.
x,b,ins,after=method(0x8f0fc);regions=[e for e in b.exception_handlers if e.exception_type==2 and e.handler_start<x['before']];assert len(regions)==1
region=regions[0];body=[i for i in b.instructions if region.try_start<=i.offset-b.header_size<region.try_end]
assert not any(i.opcode.name=='ret' for i in body)
cleanup=[i for i in b.instructions if region.handler_start<=i.offset-b.header_size<region.handler_end]
assert cleanup[-1].opcode.name=='endfinally' and any(i.opcode.name=='call' and getattr(i.operand,'value',0)==0x06004ec1 for i in cleanup)
# Exception cleanup resets ownership before invoking exception.ToString/logging.
handlers=[e for e in b.exception_handlers if e.exception_type==0 and region.try_start<=e.handler_start<region.try_end];assert len(handlers)==1
catch=[i for i in b.instructions if handlers[0].handler_start<=i.offset-b.header_size<handlers[0].handler_end]
assert next(j for j,i in enumerate(catch) if getattr(i.operand,'value',0)==0x06004ec1)<next(j for j,i in enumerate(catch) if i.opcode.name=='stloc.2')-1
print('Scheduler72 PASS: real shipped 0.71 poisoned-busy/healthy-heartbeat failure reproduced; startup resumes requests without resetting RPCs/ledgers; owned CLR finally and genuine reentrancy protection verified.')
