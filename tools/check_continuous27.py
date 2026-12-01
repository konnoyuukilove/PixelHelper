from check_daily import *
N=1728000000
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE)
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def rv(protocol):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(protocol)))
 token=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(v for v,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[token-1].Rva)
# All three positions use the native mature-claim message. Unexpired positions
# and somebody else's currently displayed mine must never produce a claim.
for position in [1,2,3]:
 s=S(service_turn=2,extra_phase=7,mine_ready=N,mine_slots=3)
 treasure={'TreasureType':2,'PlayerId':9000000001,'TreasureState':1,'LeftSec':N}
 model={'PlayerId':42,'SnatchedTreasureDic':{position:treasure}}
 a,s=run(ON,store=s,extra={'MineCaveData':model});assert codes(a)==[37311],a
 assert a[0][1]['TreasurePos']==position and a[0][1]['TreasurePlayerId']==9000000001
 assert s[K('extra_phase')]=='6' and s[K('expect_id')]=='2'
 _,s=run(ON,rv=rv(37312),store=s,reply={'TreasureType':3});assert s[K('pending')]=='mine_collect27'
 _,s=run(ON,rv=rv(37312),store=s,reply={'TreasureType':2});assert s[K('pending')]=='' and s[K('mine_ready')]=='0'
 for owner,end,expected in [(42,N+1,[]),(43,N,[])]:
  model['PlayerId']=owner;treasure['LeftSec']=end
  a,_=run(ON,store=S(service_turn=2,extra_phase=7,mine_ready=N,mine_slots=3),extra={'MineCaveData':model});assert codes(a)==expected
# Serial requests retain correlation and wait for their own reply before another query.
s=S(pending='mine_snatch',sent=N,mine_target=9000000001,expect_id=77,expect_group=88,last_action='抢矿',service_turn=4)
a,s=run(ON,store=s,now=N+1);assert not a and not s.get(K('park27_pending')) and s[K('pending')]=='mine_snatch'
s[K('quick_check')]='0';a,s=run(ON,store=s,now=N+1);assert not a
_,s=run(ON,rv=rv(37308),store=s,now=N+2,reply={'PlayerId':9000000001,'Success':1,'SnatchedTreasureList':[{'TreasureType':1}]})
assert not s.get(K('park27_pending')) and s[K('pending')]==''
a,s=run(ON,store=s,now=N+2);assert a[0][0]=='quick_data'
# A wrong target cannot release parked ownership.
s=S(park27_pending='mine_snatch',park27_sent=N,park27_expect_id=77,park27_last_action='抢矿',pending='quick_data',sent=N+1,mine_target=9000000001)
_,s=run(ON,rv=rv(37308),store=s,now=N+2,reply={'PlayerId':9000000002,'Success':1,'SnatchedTreasureList':[]})
assert s[K('park27_pending')]=='mine_snatch' and s[K('pending')]=='quick_data'
s[K('sent')]=str(N+14);_,s=run(ON,store=s,now=N+15);assert s[K('park27_pending')]=='' and s[K('pending')]=='quick_data' and s[K('extra_phase')]=='6'
# Guild signs only when the native guild snapshot says eligible.
a,s=run(ON,store=S(service_turn=5),extra={'GuildData':{'PlayerGuild':{'ShowSignIn':1}}});assert codes(a)==[35733]
_,s=run(ON,rv=rv(35734),store=s);assert s[K('pending')]==''
a,s=run(ON,store=S(service_turn=5),extra={'GuildData':{'PlayerGuild':{'ShowSignIn':0}}});assert codes(a)==[35763]
_,s=run(ON,rv=rv(35764),store=s,reply={'Bargained':False,'BargainRefreshLeftSec':3600});assert s[K('service_turn')]=='5'
a,s=run(ON,store=s,extra={'GuildData':{'PlayerGuild':{'ShowSignIn':0}},'GuildBargainData':{'Bargained':False,'CurDay':20261108}});assert codes(a)==[35765] and a[0][1]['CurDay']==20261108
_,s=run(ON,rv=rv(35766),store=s);assert s[K('pending')]==''
s=S(pending='guild_data27');_,s=run(ON,rv=rv(35764),store=s,reply={'Bargained':True,'Bought':False,'BargainRefreshLeftSec':3600});assert s[K('guild_due27')]=='0'
s[K('service_turn')]='5';a,_=run(ON,store=s,extra={'GuildData':{'PlayerGuild':{'ShowSignIn':0}}});assert codes(a)==[35763] # own bargain does not end price monitoring
# Late auto replies remain quiet; a real manual constructor releases ownership.
for response,ctor,owner in [(39002,0x22a7d,'cat_owner27'),(38102,0x1eb5a,'god_owner27')]:
 if response==38102:
  # Resolve the exact current original ctor address via the maintained wrapper map.
  ctor=next(v for v,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[0x33a6-1].Rva)
 s=S(pending='quick_data',**{owner:N})
 _,s=run(ON,rv=rv(response),store=s);assert s[K('pending')]=='quick_data' and s[K('reply_bg')]=='1'
 _,s=run(ON,rv=ctor,store=s);assert s[K(owner)]=='0'
 _,s=run(ON,rv=rv(response),store=s);assert s[K('reply_bg')]=='0'
# Confirmation is deferred until native initialization and its finite lock finish.
x,b,ins,_=method(0x11cc5c);changed=[i for i in ins.values() if i.offset>=b.header_size+x['changed_start']]
assert any(i.opcode.name=='ldftn' and getattr(i.operand,'value',0)==0x06006e29 for i in changed)
assert not any(i.opcode.name=='call' and getattr(i.operand,'value',0) in [0x06007263,0x06006df5] for i in changed)
print('V27 production IL: three mature cave positions, future/foreign mine guards, reply type matching; nonblocking parked RPC with full context restore, wrong-target/timeout isolation; native guild sign/bargain and server refresh; late quiet/manual release; correct arena confirmation passed. Not a device test.')
