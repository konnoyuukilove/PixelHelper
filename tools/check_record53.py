from check_daily import *
import subprocess,tempfile
from pathlib import Path
N=1728000000;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
rec=next(h for h in manifest['helpers'] if h['name'].endswith('CaptureMineAction'))
def R(k):return 'egskip53_'+k
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
REQ=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='C2M_UseMineToolRequest_36605')
page={'type':VIEW,0x4004662:False,0x400465e:0,0x400465a:-1,0x400464d:{'CurSnapNearestItemIndex':0},0x4004650:0}
cells=[{'GridId':i+1,'GroundType':1,'ResType':77 if i==4 else 0,'Unlocked':1} for i in range(48)]
world={'MineData':{'GridList':cells,'Depth':100}}
orig=dnfile.dnPE(str(r/'build/original.dll'));send=orig.net.mdtables.MethodDef.rows[0x4f00-1].Rva
state=dict(BASE);state[PATH+'mine-record-mode']='1234567';state[PATH+'mine-demo-events.log']=''
# Recording-only never consumes even an otherwise valid stale automatic plan.
_,state=run(AUTO,store=state,top=page,extra=world,inventory={1026:100})
state[PATH+'mine-plan.txt']=state[K('ore_nonce49')]+'\n4\n5\n1026\n'
a,state=run(AUTO,store=state,top=page,extra=world,inventory={1026:100});assert not a,a
# Capture the actual manual request immediately before dispatch, but persist only on its matching ACK.
request={'type':REQ,'GridId':5,'Index':4,'ToolId':1026}
a,state=run(AUTO,rv=send,store=state,top=page,extra=world,inventory={1026:100},arg0_override41=request)
assert state[R('record_wait53')]=='1' and not state[PATH+'mine-demo-events.log']
frame=state[R('record_frame53')];assert frame.startswith('E53,1234567:1,1026,4,5\n') and '4,5,1,77,1\n' in frame and frame.endswith('END46\nEND53\n'),frame
_,state=run(AUTO,rv=0x65d34,store=state,reply={'GridId':6,'Index':4});assert not state[PATH+'mine-demo-events.log']
_,state=run(AUTO,rv=0x65d34,store=state,reply={'GridId':5,'Index':3});assert not state[PATH+'mine-demo-events.log']
_,state=run(0,rv=0x65d34,store=state,reply={'GridId':5,'Index':4});assert state[PATH+'mine-demo-events.log']==frame and state[R('record_wait53')]=='0'
_,state=run(0,rv=0x65d34,store=state,reply={'GridId':5,'Index':4});assert state[PATH+'mine-demo-events.log']==frame
# Read failures/append failures are caught inside the helper, not allowed to break native send/reward handlers.
state[R('record_stage53')]='1';state[R('record_wait53')]='1';_,failed=run(AUTO,rv=rec['rva'],store=state,fail_write=True);assert failed[R('record_wait53')]=='0' and failed[R('record_error53')]=='1'
# Private helper has exactly the two Int32 loop locals and bounded EH/branch targets.
b=read_method_body_from_bytes(p.get_data(rec['rva'],1000000));assert b.local_var_sig_tok.value==0x11000002 and len(b.exception_handlers)==1
valid={i.offset for i in b.instructions}|{b.header_size+b.code_size}
for eh in b.exception_handlers:assert all(b.header_size+at in valid for at in [eh.try_start,eh.try_end,eh.handler_start,eh.handler_end])
# No recorder when inactive; automated sends don't masquerade as demonstrations.
state=dict(BASE);state[PATH+'mine-record-mode']='555';state[K('ore_wait48')]='1'
_,state=run(AUTO,rv=send,store=state,top=page,extra=world,arg0_override41=request);assert R('record_frame53') not in state
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['java','-jar','toolchain/ecj.jar','-1.8','-proc:none','-nowarn','-d',d,'src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/MineReplay.java','tools/MineReplayTest.java'],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.MineReplayTest'],check=True)
print('Record53 native: record-only plan barrier, fresh prestate, wire target/tool, ACK identity, late ACK after off, duplicate ACK, caught file fault, automatic exclusion, valid helper metadata/EH passed')
