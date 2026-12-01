from check_daily import *
N=1728000000;D=N+3600
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE);s[K('service_turn')]='6';s[K('reset30')+' ; 42']=str(D)
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)));j=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(old for old,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[j-1].Rva)
def quote(left,single=300,ten=2700,sid=1001,tid=1001,typ=2,cd=86400,awards=None):return {'DiamondSummonLeftNum':left,'FreeSummonLeftSec':cd,'SingleSummonType':typ,'SingleSummonConsume':{'Id':sid,'Num':single},'TenSummonConsume':{'Id':tid,'Num':ten},'RewardShowList':awards or []}
def tick(s,*,now=N,diamonds=10000):
 for key in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(key)]=str(now)
 s[K('farm20_due')]=str(now+600);s[K('service_turn')]='6'
 return run(ON,store=s,now=now,diamonds=diamonds)
def reply(s,opcode,q,now=N):return run(ON,rv=rv(opcode),store=s,reply=q,now=now)[1]
# Native 20 -> 10 -> 0: two paid ten-pulls, one final verification, daily stop.
s=S();a,s=tick(s);assert codes(a)==[36101]
s=reply(s,36102,quote(20));assert s[K('pending')]=='' and s[K('reply_bg')]=='1'
for i,left in enumerate([10,0]):
 a,s=tick(s,now=N+i);assert codes(a)==[36103] and a[0][1]['SummonType']==1 and s[K('phantom_qty31')]=='10' and s[K('phantom_paid31')]=='1'
 s=reply(s,36104,quote(left,awards=[{'Id':900,'Num':10}]),now=N+i)
 if left==10:
  blocked,_=tick(dict(s),now=N);assert not blocked
a,s=tick(s);assert codes(a)==[36101]
s=reply(s,36102,quote(0));a,s=tick(s);assert not a and s[K('done30_phantom')+' ; 42']==str(D)
# Restart preserves completion; today's screenshot (zero left) never spends.
restarted=dict(BASE);restarted.update({k:v for k,v in s.items() if k.endswith(' ; 42')});a,restarted=tick(restarted,now=N+100);assert 36101 not in codes(a) and 36103 not in codes(a)
s=S(pending='phantom_data31',last_action='日常自动：查询幻灵每日钻石召唤次数');s=reply(s,36102,quote(0));a,s=tick(s);assert not a and s[K('done30_phantom')+' ; 42']==str(D)
# Odd remaining quota uses singles; a missing ten-pull balance also falls back.
for left,diamonds in [(7,10000),(20,500)]:
 ss=S(pending='phantom_data31',last_action='日常自动：查询幻灵每日钻石召唤次数');ss=reply(ss,36102,quote(left));a,ss=tick(ss,diamonds=diamonds)
 assert codes(a)==[36103] and a[0][1]['SummonType']==0 and ss[K('phantom_qty31')]=='1' and ss[K('phantom_paid31')]=='1'
# Tokens are never spent to force entry to the diamond route; insufficient gems
# are a waiting state, not a false daily completion or a zero-price send.
for q,diamonds in [(quote(20,sid=40099,tid=40099),10000),(quote(20),299),(quote(20,single=0,ten=0),10000)]:
 ss=S(pending='phantom_data31',last_action='日常自动：查询幻灵每日钻石召唤次数');ss=reply(ss,36102,q);a,ss=tick(ss,diamonds=diamonds)
 assert not a and K('done30_phantom')+' ; 42' not in ss and int(ss[K('retry30_phantom')])>N
 assert '未按召唤券报价执行' in ss[K('why_daily30')]
# A genuinely free single may clear the native free quote blocking a paid
# single. It must not count as a paid draw, and must not create a free loop.
ss=S(pending='phantom_data31',last_action='日常自动：查询幻灵每日钻石召唤次数');ss=reply(ss,36102,quote(7,typ=0,cd=0))
a,ss=tick(ss);assert codes(a)==[36103] and ss[K('phantom_paid31')]=='0'
ss=reply(ss,36104,quote(7,typ=2,awards=[{'Id':900,'Num':1}]))
a,ss=tick(ss);assert codes(a)==[36101]
ss=reply(ss,36102,quote(7));a,ss=tick(ss,now=N+1);assert codes(a)==[36103] and ss[K('phantom_paid31')]=='1'
# No progression, wrong pending kinds and timeouts cannot count as completion.
ss=S(pending='phantom_draw31',phantom_before31=20,phantom_qty31=10,phantom_paid31=1)
ss=reply(ss,36104,quote(20,awards=[{'Id':900,'Num':1}]))
assert ss[K('pending')]=='' and ss[K('phantom_phase31')]=='0' and int(ss[K('retry30_phantom')])==N+60 and K('done30_phantom')+' ; 42' not in ss
ss=S(pending='coin20_data');ss=reply(ss,36104,quote(0));assert ss[K('pending')]=='coin20_data' and K('done30_phantom')+' ; 42' not in ss
ss=S();a,ss=tick(ss);_,ss=run(ON,store=ss,now=N+16);assert ss[K('pending')]=='' and K('done30_phantom')+' ; 42' not in ss
# Invalid quota cannot issue a purchase. Manual native queries cancel helper
# ownership, preserve the day as unfinished, and do not close manual windows.
ss=S(pending='phantom_data31');ss=reply(ss,36102,quote(-1));a,ss=tick(ss);assert not a
ss=S(pending='phantom_data31',phantom_owner31=N);_,ss=run(ON,rv=0x19085,store=ss);assert ss[K('pending')]=='' and ss[K('phantom_owner31')]=='0'
# A bounded late automatic response stays quiet without releasing another RPC.
ss=S(pending='coin20_data',phantom_owner31=N);ss=reply(ss,36104,quote(0));assert ss[K('reply_bg')]=='1' and ss[K('pending')]=='coin20_data'
# Current-day and quota guards do not reuse yesterday's daily completion.
s[K('phantom_phase31')]='0';a,s=tick(s,now=D);assert [x[0] for x in a]==['quick_data']
_,s=run(ON,rv=0x64be0,store=s,now=D,reply={'reset':86400});a,s=tick(s,now=D);assert codes(a)==[36101]
# Inspect actual generated quiet bodies: all native quota/reward writes remain,
# while 36104's popup event is replaced by the existing 36102 data refresh event.
row=rows[rv(36104)];b=read_method_body_from_bytes(p.get_data(row['new_rva'],1000000));ins=[i for i in b.instructions if i.offset>=b.header_size+row['changed_start']]
assert any(i.opcode.name=='stfld' and getattr(i.operand,'value',0)==0x40039a3 for i in ins)
assert any(i.opcode.name=='ldc.i4' and i.operand==36102 for i in ins)
assert not any(i.opcode.name=='ldc.i4' and i.operand==36104 for i in ins)
print('V31 production IL: 20->10->0 diamond ten-pulls and verification; remaining singles, affordability, token/zero-price rejection, free preparation without paid-count credit, non-progress/timeout isolation, same-day persistent stop/new-day rearm, manual ownership, bounded quiet late replies and retained native data writes passed. Local verification only.')
# V33: paid completion from a prior build never suppresses today's free single.
for paid_left in [0,20]:
 ss=S(pending='phantom_data31');ss[K('done30_phantom')+' ; 42']=str(D)
 ss=reply(ss,36102,quote(paid_left,typ=0,cd=0));a,ss=tick(ss)
 assert codes(a)==[36103] and a[0][1]['SummonType']==0 and ss[K('phantom_paid31')]=='0'
 assert K('done30_phantom_free')+' ; 42' not in ss
 ss=reply(ss,36104,quote(paid_left,typ=2,cd=86400,awards=[{'Id':900,'Num':1}]))
 assert ss[K('done30_phantom_free')+' ; 42']==str(D)
 a,ss=tick(ss,now=N+1);assert not codes(a)
# A zero-quota empty reward is not proof of receiving the free single.
ss=S(pending='phantom_draw31',phantom_before31=0,phantom_qty31=1,phantom_paid31=0)
ss=reply(ss,36104,quote(0,typ=0,cd=0));assert K('done30_phantom_free')+' ; 42' not in ss
assert not codes(tick(ss,now=N+1)[0])
# Missing response does not burn local free entitlement. Reconcile after backoff.
ss=S(pending='phantom_data31');ss=reply(ss,36102,quote(0,typ=0,cd=0));a,ss=tick(ss);assert codes(a)==[36103]
_,ss=run(ON,store=ss,now=N+16);assert K('done30_phantom_free')+' ; 42' not in ss
print('V33 phantom: free single independently survives zero paid quota and migrated paid completion; request alone never marks free used; nonempty real ACK commits until reset; empty/missing ACK remains retryable without rapid polling.')

for quota in [1,7,21,35]:
 ss=S();a,ss=tick(ss,diamonds=100000);assert codes(a)==[36101]
 ss=reply(ss,36102,quote(quota));left=quota;spent=0
 for second in range(1,50):
  a,ss=tick(ss,now=N+second,diamonds=100000)
  if codes(a)==[36101]:ss=reply(ss,36102,quote(left),now=N+second)
  elif codes(a)==[36103]:
   quantity=int(ss[K('phantom_qty31')]);assert 0<quantity<=left
   blocked,_=tick(dict(ss),now=N+second,diamonds=100000);assert not blocked
   left-=quantity;spent+=quantity
   ss=reply(ss,36104,quote(left,awards=[{'Id':900,'Num':quantity}]),now=N+second)
  elif not a and ss.get(K('done30_phantom')+' ; 42')==str(D):break
  else:raise AssertionError((quota,left,a))
 assert left==0 and spent==quota and ss[K('done30_phantom')+' ; 42']==str(D)
print('V78 phantom: 1/7/21/35 quota fully exhausted, matching ACK serialized, daily completion retained')
