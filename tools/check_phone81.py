from check_daily import *
import check_daily as d
import ctypes,hashlib
from copy import deepcopy
N=1794911601;B='egskip68_';TARGET=12460004068
phone=dict(line.split('=',1) for line in (r/'tools/fixtures81/phone-state.txt').read_text().splitlines() if '=' in line)
assert phone['pending']=='ad_query68' and phone['serial_owner67']=='access_all68' and phone['mine_slots']=='0'
oldraw=(r/'build/upgrade_fixtures/runtime_v80.bytes').read_bytes()
assert hashlib.sha256(oldraw).hexdigest()=='98642890c1878f2b2530bf0dceff4971c26eb157f7a3e16aa870844f8aa92dc6'
lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
buf=ctypes.create_string_buffer(oldraw,len(oldraw));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(oldraw)//4,key)
old=dnfile.dnPE(data=buf.raw[:-4]);oldm=json.loads((r/'build/runtime_manifest_v80.json').read_text())
def use(image,m):d.p=image;d.manifest=m;d.rows={x['original_rva']:x for x in m['methods']};d.method.cache_clear()
def S(**kw):
 s=dict(BASE)
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(k)]=str(N)
 s[K('farm20_due')]=str(N+1000);s[K('reset30')+' ; 42']=str(N+3600);s['egskip80_guild_base_due']=str(N+1000)
 for k,v in kw.items():s[K(k)]=str(v)
 return s
rvquery=0x6b724
codes=lambda a:[int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def mine_null():
 s=S(pending='mine_team78',serial_family47='mine_self',serial_lane47=2,serial_started47=N,extra_phase=9,mine_target=TARGET,mine_slots=0)
 s.update({'egskip78_mine_team_owner78':str(N),'egskip78_mine_team_target78':str(TARGET)})
 return run(ON,rv=0x58400,store=s,now=N,reply={'PlayerId':TARGET,'BattleType':9,'RivalBattleInfo':None})
def burst():
 s=S(service_turn=7,phase=16)
 cfg={i:{0x04000247:1002+i,0x04000248:[1]} for i in range(15)};seen=[]
 for step in range(150):
  now=N+step//10;s[K('service_turn')]='7';s[K('manor_check46')]=str(now)
  for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
  s[K('farm20_due')]=str(now+1000)
  ex={'CommonADExchangeConfig':{k:{0x04000273:v[0x04000247]} for k,v in cfg.items()},'ResourceTipsListConfig':cfg,'ResNotEnoughData':{'Way':None,0x4003f9d:int(s.get(B+'ad_item68',1002))}}
  a,s=run(ON,store=s,now=now,extra=ex)
  if 36901 in codes(a):
   seen.append((now,int(s[B+'ad_item68'])))
   _,s=run(ON,rv=rvquery,store=s,now=now,reply={'ItemIdList':[],'WayItemList':[]})
 return seen,s
saved=d.p,d.manifest,d.rows
try:
 use(old,oldm)
 a,s=mine_null();assert s[K('pending')]=='' and s[K('extra_phase')]=='0' and s[K('mine_retry_at')]==str(N+60)
 before,_=burst();assert len(before)==15,(len(before),before)
 print('Phone80 reproduced: null rival aborts mine; 15 empty-resource queries within',before[-1][0]-N,'seconds',flush=True)
finally:
 d.p,d.manifest,d.rows=saved;d.method.cache_clear()
a,s=mine_null();assert s[K('pending')]=='' and s[K('extra_phase')]=='9' and s['egskip78_mine_team_ready78']==str(N)
# Matching null rival progresses to the real native occupation request.
s[K('service_turn')]='2';s[K('mine_detail_ready')]=str(N)
a,s=run(ON,store=s,now=N,inventory={1039:100},extra={'MineCaveData':{'PlayerId':TARGET,'ConsumeEnergy':10,'SnatcherBasicInfo':None}})
assert codes(a)==[37307] and s[K('mine_slots')]=='0' and s[K('pending')]=='mine_snatch',a
# Wrong target/type remains unacknowledged; cannot spend energy.
for target,typ in [(TARGET+1,9),(TARGET,6)]:
 ss=S(pending='mine_team78');ss.update({'egskip78_mine_team_owner78':str(N),'egskip78_mine_team_target78':str(TARGET)})
 _,ss=run(ON,rv=0x58400,store=ss,now=N,reply={'PlayerId':target,'BattleType':typ,'RivalBattleInfo':None})
 assert ss[K('pending')]=='mine_team78' and not int(ss.get('egskip78_mine_team_ready78',0))
after,s=burst();assert 1<=len(after)<=3,(len(after),after)
assert all(b[0]-a[0]>=5 for a,b in zip(after,after[1:]));assert len({i for _,i in after})==len(after)
# Empty availability is cached to actual reset; restarting does not probe it.
assert s[B+'resource_due_1002 ; 42']==str(N+3600)
for now in [N+60,N+1800,N+3599]:
 ss=S(service_turn=7,phase=16);ss[B+'resource_due_1002 ; 42']=str(N+3600)
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:ss[K(k)]=str(now)
 ss[K('farm20_due')]=str(now+1000)
 a,_=run(ON,store=ss,now=now,extra={'CommonADExchangeConfig':{0:{0x04000273:1002}},'ResourceTipsListConfig':{0:{0x04000247:1002,0x04000248:[1]}}})
 assert 36901 not in codes(a)
# Exhausted, unknown/no-route and cooldown are distinct; daily missing special
# routes wait for reset without fabricating a claim or completion counter.
for item,phase in [(1026,21),(1039,23)]:
 ss=S(service_turn=0,adventure_phase=phase,mine_ad_ready26=N,mine_ad_item26=item,mine_ad_seen26=item,summon_day=BASE[K('day')])
 a,ss=run(ON,store=ss,now=N,extra={'ResNotEnoughData':{'Way':None}})
 key='egskip81_ad_no_way_'+str(item)+' ; 42';assert ss[key]==str(N+3600),(a,ss.get(key))
 # Simulate process restart: retain only durable state, re-enter that query.
 ss=S(service_turn=0,adventure_phase=phase-1,summon_day=BASE[K('day')]);ss[key]=str(N+3600)
 a,_=run(ON,store=ss,now=N,extra={'ResNotEnoughData':{'Way':None}});assert 36901 not in codes(a)
# Empty native obtain-way lists do not generate speculative queries.
ss=S(service_turn=7);a,_=run(ON,store=ss,now=N,extra={'ResourceTipsListConfig':{0:{0x04000247:1002,0x04000248:[]}}});assert 36901 not in codes(a)
# Cache is one real typed local; no original local-signature identities changed.
x,b,_,_=method(0x8f0fc);tok=manifest.get('repairs83',{}).get('ad_array',manifest['collection69']['toarray_token'])
assert sum(i.opcode.name=='call' and getattr(i.operand,'value',0)==tok for i in b.instructions)==1
orig=d._baseline32();assert len(p.net.mdtables.StandAloneSig.rows)==len(orig.net.mdtables.StandAloneSig.rows)+1
for a,b in zip(p.net.mdtables.StandAloneSig.rows,orig.net.mdtables.StandAloneSig.rows):assert a.Signature.value==b.Signature.value
print('Phone81 PASS: exact uploaded80 bug reproduced; null empty mine sends37307; wrong-target/type guarded; queries bounded',after,'; daily/reset/restart cache and one config materialization',flush=True)
#89: exhausted trial waits for its own real quota-recovery clock, independently of the global reset.
D=N+7200
def timed81(s,now):
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+1000);s[K('reset30')+' ; 42']=str(D if now<D else D+86400);return s
for typ in [1,2,3,4]:
 ss=S(service_turn=0,adventure_phase=(typ-1)*2+1,summon_day=BASE[K('day')]);timed81(ss,N)
 data={'DailyTrialData':{0x4003aee:{'TrialType':typ,'LeftSweepNum':0,'LeftAdNum':0,'NextRecoverLeftSec':1800,'AdId':99}}}
 a,ss=run(ON,store=ss,now=N,extra=data)
 daykey=K('trial_due47_'+str(typ))+' ; 42';assert ss[daykey]==str(N+1801),(typ,ss.get(daykey))
 for now in [N+100,N+1800,N+1802]:
  again=S(service_turn=0,adventure_phase=(typ-1)*2,summon_day=BASE[K('day')]);again[daykey]=str(N+1801);timed81(again,now)
  a,_=run(ON,store=again,now=now);assert (37003 in codes(a))==(now>N+1801),(typ,now,a)
# Guild bought+signed is terminal today, but a moving unbought price is not.
ss=S(service_turn=5,guild_schema55=1,guild_ready27=N,guild_due27=0);timed81(ss,N)
guild={'GuildData':{'PlayerGuild':{'ShowSignIn':0}},'GuildBargainData':{'Bargained':1,'Bought':1,'CurDay':20261117,'BargainRefreshLeftSec':D}}
a,ss=run(ON,store=ss,now=N,extra=guild);closed='egskip81_guild_closed_0 ; 42';assert ss[closed]==str(D)
for now in [N+3601,D+1]:
 again=S(service_turn=5);again[closed]=str(D);timed81(again,now)
 a,_=run(ON,store=again,now=now);assert (35701 in codes(a))==(now>D),(now,a)
# Native summon refresh duration is authoritative and durable across restart.
ss=S(pending='ad_summon_query68',service_turn=7);timed81(ss,N)
_,ss=run(ON,rv=0x6c5f8,store=ss,now=N,reply={'SingleSummonType':2,'RefreshLeftSec':7200})
summonkey=B+'ad_summon_due68 ; 42';assert ss[summonkey]==str(D),ss
for now in [N+3601,D+1]:
 again=S(service_turn=7,phase=16);again[B+'ad_phase68']='3';again[summonkey]=str(D);timed81(again,now)
 a,_=run(ON,store=again,now=now,extra={'ResourceTipsListConfig':{}});assert (33501 in codes(a))==(now>D),(now,a)
# Matching ad-mail receipt is the only event that closes its daily retry.
mail={'MailId':99,'state':0,'ad':1,'items':[{'Id':1002,'Num':100}]}
ss=S(service_turn=7,phase=16);ss[B+'ad_phase68']='2';timed81(ss,N)
a,ss=run(ON,store=ss,now=N,mail=[mail]);assert 31702 in codes(a)
mailrv=next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_31703' for m in t.MethodList if str(m.row.Name)=='Run')
_,wrong=run(ON,rv=mailrv,store=dict(ss),now=N,reply={'MailId':100});assert wrong[B+'mail_due_99 ; 42']!=str(D)
_,ss=run(ON,rv=mailrv,store=ss,now=N,reply={'MailId':99});assert ss[B+'mail_due_99 ; 42']==str(D)
again=S(service_turn=7,phase=16);again[B+'ad_phase68']='2';again[B+'mail_due_99 ; 42']=str(D);timed81(again,N+3601)
a,_=run(ON,store=again,now=N+3601,mail=[mail]);assert 31702 not in codes(a)
print('Daily89 PASS: trial own-recovery waits survive restart; guild/mail/quote day policies remain intact; wrong mail receipt cannot close day',flush=True)
