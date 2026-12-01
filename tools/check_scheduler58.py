from check_daily import *
N=1728000000
D=N+3600
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s,now=N,extra=None,top=None,**kw):
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+600)
 return run(ON,store=s,now=now,extra=extra,top=top,**kw)
# Reproduce the delivered version's empty-active recurrent owner surviving timeout.
s=S(pending='farm_data',sent=N-16,serial_family47='farm_data',serial_lane47=1,serial_started47=N-16,worker_phase=1,manor_check46=N,phase=2)
a,s=tick(s);assert not a and s[K('pending')]=='' and s[K('serial_family47')]=='',s
assert s[K('cool58_farm_data')]==str(N+60)
s[K('service_turn')]='4';a,s=tick(s,now=N+1);assert a and s[K('pending')]=='task_data',a
# Cooldown must survive further visits and not prevent a different family.
s=S(cool58_farm_data=N+60,service_turn=1,worker_phase=0,phase=2,manor_check46=N)
a,s=tick(s,now=N+10);assert all('38401' not in n for n,_ in a) and s[K('cool58_farm_data')]==str(N+60)
# A growing cat contract is not a barrier in front of both daily shops.
s=S(service_turn=1,worker_phase=2,cat_due27=N+7200,manor_check46=N)
a,s=tick(s);assert not a and s[K('worker_phase')]=='4',a
s[K('service_turn')]='1';a,s=tick(s,now=N+1);assert a and a[0][0].endswith('36401') and s[K('town_expect')]=='4',a
# Already scanned growing plots wait; a due harvest remains independently scheduled.
s=S(service_turn=1,worker_phase=0,farm_next58=N+300,cat_due27=N+100,manor_check46=N)
a,s=tick(s);assert all('38401' not in n for n,_ in a) and s[K('worker_phase')]=='4',a
# Without a trustworthy server reset clock, don't pretend daily completion;
# do suppress repeated empty month queries for one hour.
s=S(service_turn=4,phase=1,seen30_month=N,seen_reset30_month=0,manor_check46=N)
a,s=tick(s,extra={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}})
assert K('done30_month')+' ; 42' not in s and s[K('retry30_month')]==str(N+3600)
s=S(service_turn=4,phase=0,cycle_at=0,manor_check46=N+100,retry30_month=N+3600);a,s=tick(s,now=N+100);assert all(n!='C2M_GetMonthSignUpDataRequest_34701' for n,_ in a) and s[K('phase')]=='2',a
# Confirmed completion remains persisted until the real server-day endpoint.
s=S(service_turn=4,phase=1,seen30_month=N,seen_reset30_month=D,manor_check46=N);s[K('reset30')+' ; 42']=str(D)
a,s=tick(s,extra={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}});assert s[K('done30_month')+' ; 42']==str(D)
# Exercise the generated full prefix, but skip the native AFK timer body.
scene={'type':0x02000fa5};s=S(fast_only=1,manor_check46=N)
a,s=run(ON,store=s,top=scene,full_prefix=True,now=N)
pumps=[d for n,d in a if n=='deferred_pump34'];assert len(pumps)==1 and pumps[0]['delay']==250 and s[K('fast_only')]=='0',a
# Mining-only wakeups are 50ms; feature OFF leaves no recurring helper timer.
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
page={'type':VIEW,0x4004662:True};s=S(fast_only=1)
a,s=run(2097152,store=s,top=page,scene58=scene,full_prefix=True,now=N)
pumps=[d for n,d in a if n=='deferred_pump34'];assert len(pumps)==1 and pumps[0]['delay']==50,a
s=S(fast_only=1);a,s=run(0,store=s,top=scene,full_prefix=True,now=N);assert not any(n=='deferred_pump34' for n,_ in a)
print('Scheduler58: timeout owner release and fixed family backoff, cat-wait shop continuation, growing farm cooldown, unconfirmed clock hourly backoff, persisted daily completion, isolated 50/250ms fast-only pump and opt-out passed')
