from check_daily import *
import check_daily as d
N=1728000000;D=N+3600
codes=lambda a:[int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def rv(n):return next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
def quote(balance,rewards=False):return {'DiamondSummonLeftNum':7,'FreeSummonLeftSec':86400,'SingleSummonType':2,'SingleSummonConsume':{'Id':40099 if balance else 1001,'Num':1 if balance else 300},'TenSummonConsume':{'Id':40099 if balance>=10 else 1001,'Num':10 if balance>=10 else 2700},'RewardShowList':[{'Id':900,'Num':1}] if rewards else []}
s=dict(BASE);s[K('reset30')+' ; 42']=str(D);s[K('pending')]='phantom_data31';balance=21;spent=[]
_,s=run(ON,rv=rv(36102),store=s,now=N,reply=quote(balance))
for step in range(12):
 now=N+step
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+1000);s[K('service_turn')]='6'
 a,s=run(ON,store=s,now=now,inventory={40099:balance},diamonds=10000);cs=codes(a)
 if cs==[36101]:_,s=run(ON,rv=rv(36102),store=s,now=now,reply=quote(balance))
 elif cs==[36103]:
  if int(s[K('phantom_paid31')])==1:
   assert balance==0;break
  assert int(s[K('phantom_paid31')])==2
  qty=int(s[K('phantom_qty31')]);balance-=qty;spent.append(qty)
  _,s=run(ON,rv=rv(36104),store=s,now=now,reply=quote(balance,True),inventory={40099:balance})
 else:raise AssertionError((cs,balance,s))
assert balance==0 and spent==[10,10,1] and s[K('phantom_left31')]=='7',(balance,spent)
# An ambiguous token ACK cannot issue immediate repeated draws.
ss=dict(BASE);ss[K('pending')]='phantom_draw31';ss[K('phantom_paid31')]='2';ss['egskip82_phantom_token_id82']='40099';ss['egskip82_phantom_token_before82']='10'
_,ss=run(ON,rv=rv(36104),store=ss,now=N,reply=quote(10,False),inventory={40099:10})
assert ss['egskip82_phantom_token_due82 ; 42']==str(N+60)
print('82 tokens PASS: owned21 -> ten/ten/single -> daily diamond route; token pulls preserve diamond quota; empty rewards back off, fresh quote between pulls')
