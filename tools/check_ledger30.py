from check_daily import *
N=1728000000
D=N+3600
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE);s[K('reset30')+' ; 42']=str(D)
 for k,v in kw.items():
  s[K(k)]=str(v)
  if k.startswith('seen30_'):s[K('seen_reset30_'+k[7:])]=str(D)
 return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)));j=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(old for old,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[j-1].Rva)
def tick(s,*,now=N,extra=None,inventory=None,seconds=0,paid_coins=False):
 for k in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+600)
 return run(ON|(8388608 if paid_coins else 0),store=s,now=now,extra=extra,inventory=inventory,seconds=seconds)
form={'BattleHeroList':[{'Id':1}],'LeaderSkillId':2,'SpiritTeamList':[]}
def god(c=0,formation=form):return {'XWarData':{0x4004024:1,0x4004026:1,0x400402f:c,0x4004033:formation}}
# Three server-confirmed challenges are consecutive: no repeated 38101 queries,
# no unrelated daily requests, and native roster is preserved.
s=S(service_turn=0,adventure_phase=10,summon_day=BASE[K('day')])
a,s=tick(s,extra=god(),inventory={40066:3});assert codes(a)==[38101]
_,s=run(ON,rv=rv(38102),store=s)
assert s[K('active30')]=='god'
for before,left in [(0,3),(1,2),(2,1)]:
 a,s=tick(s,extra=god(before),inventory={40066:left});assert codes(a)==[38109],(before,a)
 assert any(v==form['BattleHeroList'] for v in a[0][1].values()),a
 _,s=run(ON,rv=rv(38110),store=s,reply={'ChallengedTimes':before+1})
 assert s[K('pending')]=='' and s[K('adventure_phase')]=='11'
# Only after consuming the original quota do we look for the entitlement bonus.
a,s=tick(s,extra=god(3),inventory={40066:0});assert codes(a)==[36901]
_,s=run(ON,rv=rv(36902),store=s,reply={'ItemIdList':[],'WayItemList':[{'Type':2,'BuyTime':0,'MaxBuyTime':1,'Param2':0}]})
a,s=tick(s,extra=dict(god(3),ResNotEnoughData={'Way':{'Type':2,'BuyTime':0,'MaxBuyTime':1,'Param2':0}}));assert codes(a)==[36903]
_,s=run(ON,rv=rv(36904),store=s,reply={'WayItemInfo':{'Type':2,'BuyTime':1,'MaxBuyTime':1}})
a,s=tick(s,extra=god(3),inventory={40066:1});assert codes(a)==[38101]
_,s=run(ON,rv=rv(38102),store=s)
a,s=tick(s,extra=god(3),inventory={40066:1});assert codes(a)==[38109]
_,s=run(ON,rv=rv(38110),store=s,reply={'ChallengedTimes':4})
a,s=tick(s,extra=god(4));assert codes(a)==[36901]
_,s=run(ON,rv=rv(36902),store=s,reply={'ItemIdList':[],'WayItemList':[{'Type':2,'BuyTime':1,'MaxBuyTime':1,'Param2':0}]})
a,s=tick(s,extra=dict(god(4),ResNotEnoughData={'Way':{'Type':2,'BuyTime':1,'MaxBuyTime':1,'Param2':0}}));assert not a
assert s[K('done30_god')+' ; 42']==str(D) and s[K('active30')]==''
assert '每日完成' in s[K('log_req')]
# Process restart: preserve only native durable preference values, discard all
# transient StoreComponent flags/snapshots, and still skip the completed God.
restarted=dict(BASE);restarted.update({k:v for k,v in s.items() if k.endswith(' ; 42')});restarted[K('service_turn')]='0';restarted[K('adventure_phase')]='10'
a,restarted=tick(restarted,now=N+120,extra=god(4));assert 38101 not in codes(a) and 38109 not in codes(a)
# At the actual server day boundary, fetch the real reset clock first.
restarted[K('service_turn')]='0';restarted[K('adventure_phase')]='10'
a,restarted=tick(restarted,now=D,extra=god());assert [x[0] for x in a]==['quick_data']
_,restarted=run(ON,rv=0x64be0,store=restarted,now=D,reply={'reset':86400})
restarted[K('service_turn')]='0';restarted[K('adventure_phase')]='10'
a,restarted=tick(restarted,now=D,extra=god(),inventory={40066:3});assert codes(a)==[38101]
# Timeout and missing formation are waiting states, not daily completion.
s=S(service_turn=0,adventure_phase=10,summon_day=BASE[K('day')]);a,s=tick(s,extra=god());assert codes(a)==[38101]
_,s=run(ON,store=s,now=N+16);assert s[K('pending')]=='' and K('done30_god')+' ; 42' not in s
s=S(service_turn=0,adventure_phase=11,god_ready=N,seen30_god=N,summon_day=BASE[K('day')]);a,s=tick(s,extra=god(0,None),inventory={40066:3});assert not a and K('done30_god')+' ; 42' not in s and int(s[K('retry30_god')])>N
# Claim acknowledgement with no inventory credit yet is not proof the bonus
# challenge was spent. Keep the daily batch open locally, without re-querying.
ss=S(service_turn=0,adventure_phase=11,god_ready=N,seen30_god=N,god_bonus30=N,god_bonus_before30=3,god_bonus_reset30=D,summon_day=BASE[K('day')])
a,ss=tick(ss,extra=god(3));assert not a and K('done30_god')+' ; 42' not in ss
ss[K('service_turn')]='0'
a,ss=tick(ss,now=N+6,extra=dict(god(3),ResNotEnoughData={'Way':{'Type':2,'BuyTime':1,'MaxBuyTime':1,'Param2':0}}));assert not a and K('done30_god')+' ; 42' not in ss
# A fresh but previous-day cache cannot establish today's terminal state.
ss=S(service_turn=4,phase=1,seen30_month=N,seen_reset30_month=D-86400)
_,ss=tick(ss,extra={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}});assert K('done30_month')+' ; 42' not in ss
# Durable records are keyed by native role ID, so another role starts its own day.
ss=S(service_turn=0,adventure_phase=10,summon_day=BASE[K('day')]);ss[K('done30_god')+' ; 42']=str(D);ss[K('reset30')+' ; 43']=str(D)
a,ss=run(ON,store=ss,role=43,extra=god(),inventory={40066:3});assert codes(a)==[38101]
# Query ACK alone never completes a daily reward. Exhausted confirmed month does.
s=S(service_turn=4,phase=0,cycle_at=0);a,s=tick(s);assert codes(a)==[35101]
_,s=run(ON,rv=rv(35102),store=s);assert K('done30_month')+' ; 42' not in s
m={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}}
a,s=tick(s,extra=m);assert s[K('done30_month')+' ; 42']==str(D)
s[K('phase')]='0';s[K('cycle_at')]='0';s[K('service_turn')]='4';a,s=tick(s,extra=m);assert 35101 not in codes(a)
# Pending mission progress cannot be labelled completed merely because nothing
# is currently claimable; completed rows do permit a real daily terminal state.
for task_state,done in [(0,False),(2,True)]:
 ss=S(service_turn=4,phase=3,seen30_tasks=N)
 _,ss=tick(ss,extra={'TaskData':{0x4003fe2:[{'state':task_state,'id':1}],0x4003fe4:[],0x4003fe9:[]}})
 assert (K('done30_tasks')+' ; 42' in ss)==done
# Daily mine-ad quotas are distinct from continuing mine occupancy.
for phase,item,feature in [(21,1026,'mine_tools'),(23,1039,'mine_energy')]:
 ss=S(service_turn=0,adventure_phase=phase,mine_ad_ready26=N,mine_ad_seen26=item,mine_ad_item26=item,summon_day=BASE[K('day')]);ss[K('seen30_'+feature)]=str(N);ss[K('seen_reset30_'+feature)]=str(D)
 _,ss=tick(ss,extra={'ResNotEnoughData':{'Way':{'Type':2,'BuyTime':3,'MaxBuyTime':3,'Param2':0}}})
 assert ss[K('done30_'+feature)+' ; 42']==str(D)
# Coins still honor same-day deadlines and authorized paid offers after all
# unrelated daily completions have been persisted.
ss=S(service_turn=4,coin20_phase=1,coin20_at=N);ss[K('done30_god')+' ; 42']=str(D)
a,ss=tick(ss,paid_coins=True,extra={'ExchangeCoinData':{'list':[{'id':2,'left':1,'price':20,'type':0}]}},inventory={1001:100});assert codes(a)==[34803]
# A known farm maturation deadline is honored; distant crops no longer trigger
# queries just because the old thirty-second fallback elapsed.
ss=S(service_turn=4,farm20_due=N+600,farm20_at=N-40);a,ss=run(ON,store=ss);assert 38401 not in codes(a)
print('V30 production IL: 3 consecutive confirmed God challenges, free-entitlement extra then recheck/exhaust; persistent per-account daily completion survives lost transient state; real server day reopens after refresh; query/timeout/blocked/incomplete are not completion; daily month/tasks/mine-ad ledgers; same-day paid coins and deadline-aware farm continue. Local verification, not live account verification.')
# Daily terminal records also guard cached processing phases, not just queries.
# A stale/manual cache must not turn a completed daily feature into another send.
for feature,service,key,phase,forbidden in [
 ('month',4,'phase',0,35101),('month',4,'phase',1,35103),
 ('shop',4,'phase',4,31805),('shop',4,'phase',5,31815),
 ('tasks',4,'phase',2,32001),('tasks',4,'phase',3,32003),
 ('pass',4,'phase',6,36802),('pass',4,'phase',7,36812),
 ('common',4,'phase',8,38101),('common',4,'phase',9,38709),
 ('arena',4,'phase',10,38001),('arena',4,'phase',11,38009),
 ('world',0,'adventure_phase',8,33701),('world',0,'adventure_phase',9,33703),
 ('god',0,'adventure_phase',10,38101),('god',0,'adventure_phase',11,38109),
 ('summon',0,'adventure_phase',14,33501),('summon',0,'adventure_phase',15,33503),
 ('tower',0,'adventure_phase',18,33201),('tower',0,'adventure_phase',19,31610),
 ('mine_tools',0,'adventure_phase',20,36901),('mine_tools',0,'adventure_phase',21,36903),
 ('mine_energy',0,'adventure_phase',22,36901),('mine_energy',0,'adventure_phase',23,36903),
 ('fertilizer_ads',0,'adventure_phase',16,38446),('fertilizer_ads',0,'adventure_phase',17,31610),
 ('farm_gifts',2,'extra_phase',2,38477),('farm_gifts',2,'extra_phase',3,38479),
 ('town4',1,'worker_phase',4,36401),('town4',1,'worker_phase',5,36403),
 ('town5',1,'worker_phase',6,36401),('town5',1,'worker_phase',7,36403),
 ('catalog',4,'phase',12,34202)]:
 ss=S(service_turn=service,cycle_at=0,summon_day=BASE[K('day')]);ss[K(key)]=str(phase);ss[K('done30_'+feature)+' ; 42']=str(D)
 a,ss=tick(ss,extra=god(),inventory={40066:3});assert forbidden not in codes(a),(feature,phase,a)
ss=S();ss[K('done30_quick')+' ; 42']=str(D)
a,ss=run(ON,store=ss,quick=1,ad=1);assert not a
print('V30 terminal guards: all daily query/processing entries and stale quick-AFK cache stop for a completed account-day; time-driven modules retain their separate schedules.')

# A resource-claim ACK without any native quota progression is not grant proof.
ss=S(pending='access_claim',last_action='日常自动：领取诸神广告凭证',access_buy30=0)
_,ss=run(ON,rv=rv(36904),store=ss,reply={'WayItemInfo':{'Type':2,'BuyTime':0,'MaxBuyTime':1}})
assert ss[K('pending')]=='' and ss[K('god_bonus30')]=='0' and int(ss[K('retry30_god')])>N
assert K('done30_god')+' ; 42' not in ss
print('V30 non-progressing bonus ACK is deferred/retried, never interpreted as a grant or daily completion.')

# Knowing the next coin reset must suppress the fallback network poll, while
# a newly affordable cached tier remains actionable before that same-day reset.
ss=S(service_turn=4,coin20_phase=0,coin20_at=N,coin_due26=N+3600)
for k in ['quick_check','friend_check','afk_check','farm20_at']:ss[K(k)]=str(N+301)
ss[K('farm20_due')]=str(N+900)
a,ss=run(ON,store=ss,now=N+301,extra={'ExchangeCoinData':{'list':[{'id':2,'left':0,'price':20,'type':0}]}});assert 34801 not in codes(a)
ss[K('service_turn')]='4';ss[K('phase')]='16'
a,ss=run(ON|8388608,store=ss,now=N+302,extra={'ExchangeCoinData':{'list':[{'id':2,'left':1,'price':20,'type':0}]}},inventory={1001:100});assert codes(a)==[34803]
_,ss=run(ON,rv=rv(34804),store=ss,now=N+302,reply={'id':2})
ss[K('service_turn')]='4';a,ss=run(ON,store=ss,now=N+302);assert codes(a)==[34801]
print('V30 known coin reset suppresses redundant fallback queries; authorized cached tiers react to available diamonds, and a real mutation still forces fresh reconciliation.')
