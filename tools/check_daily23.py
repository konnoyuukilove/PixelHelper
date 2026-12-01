from check_daily import *
NOW=1728000000
def code(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
# Activity discovery and silent reply ownership are exercised by check_activity25.
# Gold costs include all affordable diamond tiers; never send unaffordable requests.
for price,balance,expect in [(0,0,True),(20,20,True),(50,49,False),(50,50,True)]:
 s=dict(BASE);s[K('coin20_phase')]='1';a,_=run(ON|8388608,store=s,diamonds=balance,extra={'ExchangeCoinData':{'list':[{'id':2,'left':4,'price':price,'type':0}]}});assert (34803 in code(a))==expect
# Daily dispatch executes while no dispatch window exists, keeps configured reserve, and claims completed tasks even at reserve.
def dispatch(tasks,count=14,diamonds=100,top=None,reserve=None):
 s=dict(BASE);s[K('service_turn')]='3';s[K('dispatch_at')]=str(NOW);s[K('dispatch_due30')]='0'
 def taskcfg(t):return {0x040002df:[t.get('reward',40011),1],0x040002db:[1],'heroes':[1], 'condition':t.get('condition',True)}
 extra={'DispatchData':{0x4003af3:{'TavernTaskList':tasks,'LeftTaskNum':count}},'DispatchTasksMainConfig':{t['TaskId']:taskcfg(t) for t in tasks}}
 return run(ON,store=s,diamonds=diamonds,extra=extra,top=top)
def task(id,status,reward=40011):return {'Id':id,'TaskId':id,'Status':status,'LeftSec':14400,'reward':reward}
assert code(dispatch([task(1,2)],count=3)[0])==[35813]
assert code(dispatch([task(1,0)],count=3)[0])==[]
assert code(dispatch([task(1,0)],count=4)[0])==[35804]
assert code(dispatch([task(1,1)],count=10)[0])==[35814]
assert code(dispatch([task(1,1)],count=9)[0])==[]
assert code(dispatch([task(1,0,1002)],count=4)[0])==[35808]
assert code(dispatch([task(1,0,1002)],count=4,diamonds=9)[0])==[]
t=task(1,0);t['condition']=False;assert code(dispatch([t],count=4)[0])==[]
print('Daily regression: all affordable gold tiers; background dispatch claim/reserve/scroll/send/speed/refresh/insufficient currency and invalid formation passed.')

# Late query responses remain silent, but an explicit native manual navigation can open its page.
for pending in ['', 'dispatch_data','coin20_data']:
 s=dict(BASE);s[K('pending')]=pending;_,s=run(ON,rv=0x5cab3,store=s);assert s[K('reply_bg')]=='1'
s=dict(BASE);s[K('dispatch_manual')]='1';_,s=run(ON,rv=0x5cab3,store=s);assert s[K('reply_bg')]=='0' and s[K('dispatch_manual')]=='0'
# Task mutations release only their own pending request and force fresh native data.
for rv,kind in [(0x5cad2,'dispatch_send'),(0x5cae6,'dispatch_refresh'),(0x5cb70,'dispatch_claim')]:
 s=dict(BASE);s[K('pending')]=kind;s[K('dispatch_at')]=str(NOW);s[K('dispatch_due30')]='0';_,s=run(ON,rv=rv,store=s);assert s[K('pending')]=='' and s[K('dispatch_at')]=='0'
print('V23 dispatch late/background UI ownership, explicit manual navigation and all operation acknowledgements/requery passed.')

# Tavern level/quota updates must never acknowledge acceleration.
s=dict(BASE);s[K('pending')]='dispatch_speed';_,s=run(ON,rv=0x5cbe8,store=s);assert s[K('pending')]=='dispatch_speed'
