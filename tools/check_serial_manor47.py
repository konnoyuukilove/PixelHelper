from check_daily import *
N=1728000000
D=N+3600
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE);s[K('reset30')+' ; 42']=str(D);s.update({K(k):str(v) for k,v in kw.items()});return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n));return next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in t.MethodList if str(m.row.Name)=='Run'))
def tick(s,now=N,extra=None,inv=None):
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+600)
 return run(ON,store=s,now=now,extra=extra,inventory=inv)
farm={0x4003b63:{'IsMyFarm':True,0x4003b59:[]},0x4003b71:[],0x4003b75:{0x04000569:900,0x0400056a:901}}
plots=[{'FarmlandId':i,'FarmlandState':3,'LeftSec':2000} for i in range(1,7)];farm[0x4003b63][0x4003b59]=plots
s=S(service_turn=1,worker_phase=0)
a,s=tick(s,extra={'FarmData':farm});assert codes(a)==[38401] and s[K('serial_family47')]=='farm_data'
s[K('dispatch_due30')]='0'
a,s=tick(s,now=N+1,extra={'FarmData':farm});assert not a and s[K('pending')]=='farm_data' and not s.get(K('dispatch32_pending'))
# Force a slow scheduler turn after a real reply. It re-queries instead of
# silently dropping the entire fertilizer batch when the snapshot ages.
_,s=run(ON,rv=rv(38402),store=s,now=N+1)
a,s=tick(s,now=N+14,extra={'FarmData':farm});assert codes(a)==[38401] and s[K('worker_phase')]=='1'
# Six plots, each followed by its acknowledgement and a fresh farm query.
for index in range(6):
 _,s=run(ON,rv=rv(38402),store=s,now=N+15)
 a,s=tick(s,now=N+15,extra={'FarmData':farm},inv={900:100,901:100})
 assert codes(a)==[38406] and a[0][1]['FarmlandId']==index+1 and a[0][1]['FertilizerId']==900 and a[0][1]['FertilizerNum']==1,(index,a)
 assert s[K('serial_family47')]=='farm_data'
 # No dispatch, shopping, summons or a second fertilizer while waiting.
 a,s=tick(s,now=N+16,extra={'FarmData':farm},inv={900:100,901:100});assert not a
 plots[index]['LeftSec']=0
 _,s=run(ON,rv=rv(38404),store=s,now=N+16)
 a,s=tick(s,now=N+16,extra={'FarmData':farm},inv={900:100,901:100})
 assert codes(a)==[38401],(index,a)
_,s=run(ON,rv=rv(38402),store=s,now=N+17)
a,s=tick(s,now=N+17,extra={'FarmData':farm},inv={900:100,901:100});assert 38406 not in codes(a)
assert '庄园施肥' in s[K('log_req')]
# A sticky quota batch owns its next action even when other work becomes due.
form={'BattleHeroList':[{'Id':1}],'LeaderSkillId':2,'SpiritTeamList':[]}
god={'XWarData':{0x4004024:1,0x4004026:1,0x400402f:0,0x4004033:form}}
s=S(serial_family47='god_data',serial_lane47=0,serial_started47=N,service_turn=1,adventure_phase=11,god_ready=N,manor_check46=N-90,dispatch_due30=0)
a,s=tick(s,extra=god,inv={40066:3});assert codes(a)==[38109] and not s.get(K('dispatch32_pending'))
a,s=tick(s,now=N+1,extra=god,inv={40066:3});assert not a and s[K('pending')]=='god_fight'
# An active request is never parked to send an unrelated query.
s=S(pending='mine_snatch',sent=N,mine_target=9000000001)
a,s=tick(s,now=N+1);assert not a and s[K('pending')]=='mine_snatch' and not s.get(K('park27_pending'))
# Farm shop query -> matching data -> purchase -> matching acknowledgement ->
# fresh stock query. It cannot advance the shop phase before a response.
item={'Unlocked':1,'LeftBuyNum':1,'MaxBuyNum':1,'BuyId':88,'Consume':{'Id':1002,'Num':10},'ItemInfo':{'Id':902},'RefreshLeftSec':0}
g={'GuildData':{'ShopType':4,'ShopItemList':[item],'RefreshLeftSec':0}}
s=S(service_turn=1,worker_phase=4)
a,s=tick(s,extra=g,inv={1002:10});assert codes(a)==[36401]
_,s=run(ON,rv=rv(36402),store=s,reply={'ShopType':4})
a,s=tick(s,extra=g,inv={1002:10});assert codes(a)==[36403] and a[0][1]['BuyId']==88
assert s[K('serial_family47')]=='town_data'
a,s=tick(s,now=N+1,extra=g,inv={1002:10});assert not a
_,s=run(ON,rv=rv(36404),store=s,reply={'ShopType':4,'BuyId':88})
a,s=tick(s,now=N+1,extra=g,inv={1002:0});assert codes(a)==[36401]
# Without a confirmed server reset, fallback checks stop at the exact persisted per-type endpoint, without pushing
# that endpoint forward every time the regular loop visits a completed trial.
s=S(service_turn=0,adventure_phase=1)
data={'DailyTrialData':{0x4003aee:{'TrialType':1,'LeftSweepNum':0,'LeftAdNum':0,'AdId':99}}}
a,s=tick(s,extra=data);assert 37003 not in codes(a) and s[K('trial_due47_1')]==str(N+3600)
s[K('service_turn')]='0';s[K('adventure_phase')]='0';a,s=tick(s,now=N+60,extra=data)
assert 37003 not in codes(a) and s[K('trial_due47_1')]==str(N+3600)
# Declared exception locals preserve original int slots and persist messages.
x,b,ins,_=method(0x8f0fc);assert p.net.mdtables.StandAloneSig.rows[(b.local_var_sig_tok.value&0xffffff)-1].Signature.value==bytes.fromhex('070408080e1d1c')
assert any(i.opcode.name=='ldstr' and p.net.user_strings.get(i.operand.value&0xffffff).value=='egskip_daily44_last_error' for i in ins.values())
print('v44 serial IL: six acknowledged fertilizer actions with fresh snapshots, expired-snapshot recovery, pending request exclusion, no parked overlap, uninterrupted quota batch, shop query/buy/requery chain, fixed unknown-clock fallback deadline and server-day coverage in Phone81 and safe persistent exception locals passed. No live-device execution.')
