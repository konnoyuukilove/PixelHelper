from check_daily import *
from copy import deepcopy
from struct import pack
N=1728000000;TARGET=12460004596;BG='egskip78_'
team=[{'Id':11,'Pos':1,'Tier':2,'SkinId':3},{'Id':12,'Pos':2,'Tier':1,'SkinId':0}]
cave={'ConsumeEnergy':10,'SnatcherBasicInfo':None,'PlayerId':TARGET}
def state():
 s=dict(BASE)
 for k,v in dict(service_turn=2,extra_phase=9,mine_detail_ready=N,mine_target=TARGET,mine_slots=1).items():s[K(k)]=str(v)
 return s
def tick(s,at=N,formation=None):
 return run(ON,store=s,now=at,formation=deepcopy(team if formation is None else formation),extra={'MineCaveData':cave},inventory={1039:100})
def response(s,target=TARGET,battle=9,info=None,at=N):
 return run(ON,store=s,now=at,rv=0x58400,reply={'PlayerId':target,'BattleType':battle,'RivalBattleInfo':{'Power':1} if info is None else info})
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,m in a if n.rsplit('_',1)[-1].isdigit()]
s=state();saved=deepcopy(team);a,s=tick(s)
assert codes(a)==[34118] and a[0][1]['PlayerId']==TARGET and s[K('pending')]=='mine_team78'
assert s[BG+'mine_team_target78']==str(TARGET) and team==saved
a,s=tick(s);assert not a,'no second request while rival query is pending'
a,ss=response(dict(s),target=TARGET+1);assert not a and ss[K('pending')]=='mine_team78' and int(ss.get(BG+'mine_team_ready78',0))==0
a,s=response(s);assert not codes(a) and s[K('pending')]=='' and s[BG+'mine_team_ready78']==str(N)
a,s=tick(s);assert codes(a)==[37307],a
msg=a[0][1];assert msg['PlayerId']==TARGET and msg['OccupierId']==0 and [{k:v for k,v in row.items() if k!='ctor'} for row in msg['TeamList']]==team,msg
assert s[K('pending')]=='mine_snatch' and s[K('mine_slots')]=='1' and s['egskip_mine43_ui']=='0'
assert not tick(dict(s))[0],'no duplicate energy request while occupation is pending'
_,s=run(ON,rv=0x667cc,store=s,reply={'PlayerId':TARGET,'Success':1,'SnatchedTreasureList':[{'TreasureType':1}]*2})
assert s[K('mine_slots')]=='2' and s[K('pending')]==''
# Empty team does not create a fake occupation or send an energy request.
ss=state();_,ss=tick(ss);_,ss=response(ss);a,ss=tick(ss,formation=[])
assert 37307 not in codes(a) and ss[K('mine_retry_at')]==str(N+60) and ss[K('mine_slots')]=='1'
# Manual rival selection cancels helper ownership and releases only its query.
ss=state();_,ss=tick(ss)
_,ss=run(ON,rv=0x3ee28,store=ss,arg0_override41=TARGET,arg1=9)
assert ss[BG+'mine_team_owner78']=='0' and ss[K('pending')]==''
ss=state();ss[K('pending')]='coin20_data';ss[BG+'mine_team_owner78']=str(N)
_,ss=run(ON,rv=0x3ee28,store=ss,arg0_override41=TARGET,arg1=9)
assert ss[K('pending')]=='coin20_data'
# Query timeout never spends energy, and late automatic replies never open UI.
ss=state();_,ss=tick(ss);_,ss=tick(ss,at=N+16)
assert ss[K('pending')]!='mine_snatch' and ss[K('mine_slots')]=='1'
assert not response(ss,at=N+17)[0]
# Actual 34119 prefix contains no UI open or ArenaData writes. Native body
# remains for manual requests; automatic reply returns before reaching it.
x,b,_,_=method(0x58400);prefix=[i for i in b.instructions if i.offset<b.header_size+x['before']]
assert not any(i.opcode.name=='stfld' for i in prefix)
assert not any(getattr(i.operand,'value',0)==0x06004e47 for i in prefix)
assert any(i.opcode.name=='ret' for i in prefix)
x,b,_,_=method(0x8f0fc);raw=b.raw_bytes[b.header_size:b.header_size+x['before']]
assert b'\x20'+pack('<i',37308)+b'\x28'+pack('<I',0x06004f01) not in raw
assert b'\x28'+pack('<I',0x06004f00) in raw # background sends without foreground wait registration
print('BackgroundMine78 PASS: native34118 -> owned34119 without UI/ArenaData writes -> native37307/37308; copied formation, serial ACK, occupation confirmation, manual cancellation, empty-team and timeout guards')
