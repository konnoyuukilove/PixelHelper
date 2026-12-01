from check_automation import *
BOX='egskip_box_pending_v11';SUMMON='egskip_summon_pending_v11'
# MainScene and its owning main window are different objects; production now compares the frame.
assert run(0x8f0fc,512,page='box')[1]==[('box',10)]
assert run(0x8f0fc,512,page='box',foreign=True)[1]==[]
assert run(0x8f0fc,512,page='box',guide=True)[1]==[('box',10)]
assert run(0x8f0fc,512,page='box',store={BOX:'1'})[1]==[]
assert run(0x8f0fc,512,page='box',store={BOX:'1'},epochs={513:False,1025:True})[1]==[('box',10)]
for now in range(8,12):
 assert run(0x8f0fc,512,page='box',now=now)[1]==[('box',10)]
 assert run(0x14c0c0,1024,page='summon',now=now)[1]==[('summon',10)]
assert run(0x14c0c0,1024,page='summon',busy=True)[1]==[]
assert run(0x14c0c0,1024,page='summon',store={SUMMON:'1'})[1]==[]
# Original native request entry marks one request; only its completed result releases it.
state={};run(0x93627,512,store=state);assert state[BOX]=='1' # no reentrant opening while finalizing
state={};run(0x91b88,512,store=state);assert state[BOX]=='1'
assert run(0x90f88,512,store=state,start='post')[1]==[]
a=run(0x93627,512,store=state,start='post')[1];assert state[BOX]=='' and a==[('later',0x060064f4,1)]
assert run(0x90f88,512,store=state,start='post')[1]==[('box',10)]
state={};run(0x14c5e1,1024,store=state);assert state[SUMMON]=='1'
assert run(0x14c150,1024,page='summon',store=state,start='post')[1]==[]
a=run(0x14b082,1024,page='other',opt=2,store=state,start='post')[1];assert state[SUMMON]=='' and a==[('later',0x06007717,1)]
assert run(0x14c150,1024,page='summon',store=state,start='post')[1]==[('summon',10)]
state={SUMMON:'1'};assert run(0x14b082,1024,page='other',opt=1,store=state,start='post')[1]==[] and state[SUMMON]=='1'
assert run(0x14b082,1024,page='other',opt=2,caller=False,start='post')[1]==[]
assert run(0x90f88,0,start='post')[1]==[]
assert run(0x14c150,0,page='summon',start='post')[1]==[]
# Arena result variants preserve native initialization and schedule Close; native disposal remains.
for rva in [0x11d8cc,0x13a340]:
 x,b,ins,after=method(rva);changed=[i for i in ins.values() if i.offset>=b.header_size+x['changed_start']]
 assert any(i.opcode.name=='ldftn' and i.operand.value==0x0a0000ba for i in changed)
# No ordinary or main shortcut: original Battle completion remains available unchanged.
for rva in [0x934f0,0x14b042,0x11ddad,0x13ae74]:
 index=next(j for j,m in enumerate(original.net.mdtables.MethodDef.rows) if m.Rva==rva);new=p.net.mdtables.MethodDef.rows[index]
 a=read_method_body_from_bytes(original.get_data(rva,16000));b=read_method_body_from_bytes(p.get_data(new.Rva,16000));assert a.raw_bytes==b.raw_bytes
print('Fast-loop IL passed: correct owning-window check, busy/epoch guards, native request markers, result-only unlock, next-frame continuation, owned items only, no caller reopening, arena UI elision and native disposal/request-event preservation.')

assert run(0x8f0fc,512,page='box',owner=True)[1]==[('box',10)]
state={SUMMON:'1'};assert run(0x14ba06,1024,page='other',store=state,start='post')[1]==[('later',0x06007717,1)] and state[SUMMON]==''
