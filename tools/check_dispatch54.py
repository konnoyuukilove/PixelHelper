# Native-protocol regression: accelerate has no independent 35815 ACK.
from check_daily import *
import check_daily as d
import ctypes
N=1728000000
PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
def task(ident=7,status=1):return {'Id':ident,'TaskId':ident,'Status':status,'LeftSec':14400,'reward':40011}
def world(tasks,count=14):
 return {'DispatchData':{0x4003af3:{'TavernTaskList':tasks,'LeftTaskNum':count}},'DispatchTasksMainConfig':{t['TaskId']:{0x040002df:[40011,1],0x040002db:[1],'heroes':[1],'condition':True} for t in tasks}}
def S():
 s=dict(BASE);s.update({K('dispatch_due30'):'0',K('service_turn'):'3',K('dispatch_at'):str(N),K('pending'):'',K('quick_check'):str(N)})
 return s
OVERVIEW={'type':0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='DispatchWindow')}
def tick(s,tasks,now=N,count=14):return run(ON,store=s,extra=world(tasks,count),top=OVERVIEW,now=now)
def event(s,n,tasks,now=N,count=14):
 rv=next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
 return run(ON,rv=rv,store=s,extra=world(tasks,count),now=now,post_dispatch32=True)[1]
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def chain():
 s=S();a,s=tick(s,[task()]);assert codes(a)==[35814]
 s=event(s,35810,[task(status=2)])
 a,s=tick(s,[task(status=2)]);return a,s
# Prove the exact previously delivered binary waits on the unrelated level push.
old=(r/'build/upgrade_fixtures/runtime_v48.bytes').read_bytes();lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];buf=ctypes.create_string_buffer(old,len(old));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(old)//4,key)
saved=(d.p,d.manifest,d.rows)
try:
 d.p=dnfile.dnPE(data=buf.raw[:-4]);d.manifest=json.loads((r/'build/runtime_manifest_v48.json').read_text());d.rows={x['original_rva']:x for x in d.manifest['methods']};d.method.cache_clear()
 a,s=chain();assert 35813 not in codes(a) and s[K('dispatch32_pending')]=='dispatch_speed'
 a,s=tick(s,[task(status=2)],now=N+16);assert not codes(a) and '超时' in s[K('log_req')]
finally:
 d.p,d.manifest,d.rows=saved;d.method.cache_clear()
# Fixed production IL: matching completed target is sufficient, no level push.
a,s=chain();assert codes(a)==[35813] and s[K('dispatch32_pending')]=='dispatch_claim'
assert '回包' in s[K('log_req')]
# Level/quota pushes, a different finished target, and incomplete updates cannot
# cause a claim or another paid accelerate. Late correct updates still complete.
s=S();a,s=tick(s,[task(),task(8)]);assert codes(a)==[35814]
for n,tasks in [(35815,[task(),task(8,status=2)]),(35810,[task(),task(8,status=2)]),(35810,[task(),task(8)])]:
 s=event(s,n,tasks);a,s=tick(s,tasks);assert not codes(a) and s[K('dispatch32_pending')]=='dispatch_speed'
s=event(s,35810,[task(status=2),task(8)],now=N+10);a,s=tick(s,[task(status=2),task(8)],now=N+10);assert codes(a)==[35813]
# Exact 10 remaining still speeds running jobs; <= reserve only claims finished.
a,s=tick(S(),[task()],count=10);assert codes(a)==[35814]
s=S();s[PATH+'reserve3']='';a,s=tick(s,[task()],count=3);assert not codes(a)
s=S();s[PATH+'reserve3']='';a,s=tick(s,[task(status=2)],count=3);assert codes(a)==[35813]
# The completion push retains every original native task write/notification.
rv=next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_35810' for m in t.MethodList if str(m.row.Name)=='Run');x,b,ins,_=method(rv)
refs=[i.operand.value for i in b.instructions if i.opcode.name in ['call','callvirt']]
assert 0x06005dba in refs and 0x06004ef9 in refs
names={str(t.TypeName) for t in d._baseline32().net.mdtables.TypeDef.rows}
assert 'M2C_UpdateTavernLvResponse_35815' in names and 'M2C_UpdateTaskResponse_35810' in names
print('0.49 native dispatch: exact delivered 0.48 missing-35815 timeout reproduced; 35810 completed-target claim succeeds without quota push; wrong/unfinished updates cannot release or spend; late target completion, ten-count/reserve rules, and native task updates retained. Local production-IL checks only.')
