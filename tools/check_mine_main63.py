from check_mine_lock62 import *
from check_quiet21 import guard
# Both the final request entry and proactive retry timer must yield to all mine dialogs.
for name in ['MineWindow','MinePetCatchWindow','MineScienceWindow','MineScienceUpgradeWindow','MineSweeperWindow','MineTaskWindow','MineAvoidWindow']:
 typ=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)
 for mask in [0,32,32|ON|AUTO,32|AUTO]:
  assert guard(0x4b520,mask=mask,top={'type':typ})[0]==('blocked' if mask else 'native'),(name,mask)
for mask in [0,32,32|AUTO]:assert guard(0x4b520,mask=mask,state={K('ore_wait48'):'1'})[0]=='blocked'
assert guard(0x4b520,mask=32|AUTO)[0]=='native'
# Execute the complete production timer prefix: its proactive main poll also yields.
for mask in [32,32|AUTO]:
 actions,_=run(mask,top=page,full_prefix=True,extra={'MineData':{'GridList':[cell(31)],'Depth':100}},inventory={1026:20});assert not actions,actions
# Main-only state is not a mining lock. Even a recent/unacknowledged timestamp cannot block this page.
a,ss=tick(grids=[cell(31)]);nonce=ss[K('ore_nonce49')];ss[PATH+'mine-plan.txt']=nonce+'\n0\n31\n1026\n';ss[K('main_flight')]=str(N)
a,ss=tick(ss,[cell(31)]);assert len(reqs(a))==1 and '等待主线' not in ss[FEED]
receipt=ss['egskip63_receipt_value'];a,ss=tick(ss,[cell(31)],now=N+1);assert not reqs(a) and ss[PATH+'mine-receipt63.txt']==receipt;assert receipt.splitlines()==[nonce,'SENT','0','31','1026'],receipt
_,ss=run(AUTO,rv=0x65d34,store=ss,reply={'GridId':32,'Index':0});assert ss[PATH+'mine-receipt63.txt']==receipt
_,ss=run(AUTO,rv=0x65d34,store=ss,reply={'GridId':31,'Index':0});a,ss=tick(ss,[cell(31)],now=N+2);assert ss[PATH+'mine-receipt63.txt'].splitlines()==[nonce,'ACK','0','31','1026']
# A manual operation clears the automatic receipt identity; it cannot acknowledge an old replay plan.
sv=orig.net.mdtables.MethodDef.rows[0x4f00-1].Rva
s=S();s['egskip63_action_nonce']='old-auto';s[PATH+'mine-receipt63.txt']='old-receipt'
_,s=run(AUTO,rv=sv,store=s,top=page,extra={'MineData':{'GridList':[cell(31)],'Depth':100}},arg0_override41={'type':REQVIEW,'GridId':31,'Index':0,'ToolId':1026})
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':31,'Index':0});assert s[PATH+'mine-receipt63.txt']=='old-receipt'
print('MineMain63: final main entry + proactive retry yield; mine waits actual main ACK; automatic nonce/index/grid/tool SENT/ACK identity; wrong replies and manual actions cannot acknowledge replay plans passed')

# Receipt append/export failure is confined to the protected timer; native ACK stores its proof without file writes.
x,b,ins,_=method(0x65d34);prefix=[i for i in ins.values() if i.offset<b.header_size+x['original_start']]
assert not any(i.opcode.name in ['call','callvirt'] and i.operand.value>>24==10 and str(p.net.mdtables.MemberRef.rows[(i.operand.value&0xffffff)-1].Name)=='WriteAllText' for i in prefix)

# Timeout remains a real halt, but releases the helper's pending receipt so manual recovery can replan.
a,s=tick(grids=[cell(31)]);nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n0\n31\n1026\n';a,s=tick(s,[cell(31)])
a,s=tick(s,[cell(31)],now=N+15);assert not reqs(a) and s[K('ore_halt48')]=='1' and s['egskip63_receipt_value'].splitlines()[1]=='TIMEOUT'
a,s=tick(s,[cell(31)],now=N+16);assert not reqs(a) and s[PATH+'mine-receipt63.txt'].splitlines()[1]=='TIMEOUT'
