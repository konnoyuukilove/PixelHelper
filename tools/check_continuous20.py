from check_daily import *
NOW=1728000000
FIELD=0x4003b59
def st(**v):
 s=dict(BASE);s[K('farm20_due')]='0';s[K('farm20_at')]=str(NOW)
 for k,n in v.items():s[K(k)]=str(n)
 return s
def farm(plots):return {'FarmData':{0x4003b63:{'IsMyFarm':True,FIELD:plots}},'FarmController':{'Seeds':[{'Id':8}]}}
def plot(id,state,left=0):return {'FarmlandId':id,'FarmlandState':state,'LeftSec':left}
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
top={'type':0x0200107b} # Looking at the farm must not pause collection.
for state,expected in [(4,38413),(6,38414),(1,38411)]:
 a,s=run(ON,store=st(),extra=farm([plot(j,state) for j in range(1,7)]),inventory={8:6},top=top)
 assert codes(a)==[expected],(state,a)
# Six occupied fields are scheduled by the earliest returned maturity time.
s=st();a,s=run(ON,store=s,extra=farm([plot(1,2,5),plot(2,3,20)]+[plot(j,2,60) for j in range(3,7)]));assert s[K('farm20_due')]==str(NOW+5) and s[K('farm20_due_id')]=='1'
s[K('phase')]='16';s[K('service_turn')]='4';s[K('afk_check')]=str(NOW+5)
a,s=run(ON,store=s,extra=farm([plot(1,2,5)]),now=NOW+4);assert codes(a)==[]
a,s=run(ON,store=s,extra=farm([plot(1,2,5)]),now=NOW+5);assert codes(a)==[38403] and a[0][1]['FarmlandId']==1
# Update replies rearm a fresh snapshot instead of ending the farm service.
_,s=run(ON,rv=0x5d2cc if 0x5d2cc in rows else next(x['original_rva'] for x in manifest['methods'] if x['original_rva']==0x5d2cc),store=s)
assert s[K('farm20_at')]=='0' and s[K('pending')]==''
a,s=run(ON,store=s);assert codes(a)==[38401]
# A new snapshot leads to a bulk collect, a bulk plant, then another timed cycle.
for cycle in range(2):
 s[K('pending')]='farm_data';_,s=run(ON,rv=0x5d1a0,store=s)
 a,s=run(ON,store=s,extra=farm([plot(j,6) for j in range(1,7)]),inventory={8:6});assert codes(a)==[38414]
 _,s=run(ON,rv=0x5d2cc,store=s)
 s[K('pending')]='farm_data';_,s=run(ON,rv=0x5d1a0,store=s)
 a,s=run(ON,store=s,extra=farm([plot(j,1) for j in range(1,7)]),inventory={8:6});assert codes(a)==[38411]
 _,s=run(ON,rv=0x5de1d,store=s);assert s[K('pending')]=='' and s[K('farm20_at')]=='0'
# Completed passport tasks have state ZERO; state ONE means go/progress.
info={'PassId':101,'Lv':9,'IsSenior':False,'RewardList':[],'TaskGroupList':[{'Type':2,'TaskList':[{'TaskId':1,'TaskState':1},{'TaskId':2,'TaskState':0},{'TaskId':3,'TaskState':0}]}]}
s=dict(BASE);s[K('phase')]='7';s[K('pass_index')]='0';ex={'PassportData':{0x4003f08:[{'PassId':101}],0x4003f09:info}}
a,_=run(ON,store=s,extra=ex);assert codes(a)==[36812] and a[0][1]['TaskId']==2
# Viewing the pass screen claims its current completed tasks without loading another category.
a,_=run(ON,store=dict(BASE),extra=ex,top={'type':0x0200110a} if False else {'type':0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='PassWindow')});assert codes(a)==[36812]
# Gold scans are recurring, and include authorized diamond-cost offers.
s=dict(BASE);s[K('coin20_at')]='0';a,s=run(ON,store=s);assert codes(a)==[34801]
_,s=run(ON,rv=0x5cfa0,store=s)
ex={'ExchangeCoinData':{'list':[{'id':1,'left':0,'price':0,'type':1},{'id':2,'left':5,'price':20,'type':0},{'id':3,'left':4,'price':0,'type':1}]}}
a,s=run(ON|8388608,store=s,extra=ex);assert codes(a)==[34803] and a[0][1][0x06002232]==2
_,s=run(ON,rv=0x5d028,store=s,reply={'id':2});assert s[K('coin20_phase')]=='0' and s[K('coin20_at')]=='0'
a,s=run(ON,store=s);assert codes(a)==[34801]
# Audit records remain optional: append errors never block a send or native timer continuation.
s=dict(BASE);a,s=run(ON,store=s,quick=1,price=0,full_prefix=True);assert [x[0] for x in a]==['quick_paid']
path='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/actions.log'
assert '|请求|' in s[path] and '快速挂机' in s[path]
s=dict(BASE);a,s=run(ON,store=s,quick=1,price=0,full_prefix=True,fail_write=True);assert [x[0] for x in a]==['quick_paid']
print('V20 continuous production IL: bulk six-field collect/plant while viewing, maturity wake-up, two full rearmed harvest/plant cycles, state-zero passport claims and live-screen claims, recurring free gold, timestamped audit and I/O fault isolation passed.')
