from check_daily import *
N=1728000000;D=N+3600
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)));j=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(old for old,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[j-1].Rva)
# Cold dispatch has no page or DataInfo; another lane's in-flight request survives.
s=S(dispatch_due30=0,pending='god_fight',sent=N,last_action='god in progress',service_turn=0)
a,s=run(ON,store=s);assert not codes(a) and s[K('pending')]=='god_fight'
s[K('pending')]='';s[K('service_turn')]='3';a,s=run(ON,store=s);assert codes(a)==[35802],a
assert s[K('pending')]=='' and s[K('dispatch32_pending')]=='dispatch_data'
_,s=run(ON,store=s,rv=rv(35803),post_dispatch32=True)
assert s[K('dispatch32_enabled')]=='1' and s[K('pending')]==''
tasks=[{'Id':7,'TaskId':7,'Status':2,'LeftSec':0,'reward':40011}]
world={'DispatchData':{0x4003af3:{'TavernTaskList':tasks,'LeftTaskNum':2}},'DispatchTasksMainConfig':{7:{0x040002df:[40011,1],0x040002db:[1],'heroes':[1],'condition':True}}}
a,s=run(ON,store=s,extra=world);assert codes(a)==[35813],a
# Deferred pump is a separate public type/method; original tokens remain owned.
h=manifest['helpers'][0];t=p.net.mdtables.TypeDef.rows[-1];md=p.net.mdtables.MethodDef.rows[(h['token']&0xffffff)-1]
assert str(t.TypeName)=='DeferredDailyPump' and t.Flags.tdPublic and md.Flags.mdStatic and md.Flags.mdPublic
assert t.MethodList[0].row_index==(h['token']&0xffffff) and md.Rva==h['rva']
b=read_method_body_from_bytes(p.get_data(h['rva'],1000000));valid={i.offset for i in b.instructions}|{b.header_size+b.code_size}
assert len(b.exception_handlers)==1
for e in b.exception_handlers:assert all(b.header_size+at in valid for at in [e.try_start,e.try_end,e.handler_start,e.handler_end])
scene={'type':0x02000fa5};s=S(dispatch32_pending='dispatch_data',pending='god_fight',sent=N)
a,s=run(ON,store=s,rv=rv(35803),post_dispatch32=True,top=scene)
assert len(a)==1 and a[0][0]=='deferred_pump34' and a[0][1]['fn']==h['token'] and a[0][1]['delay']==1,a
a2,s2=run(ON,store=dict(s),rv=rv(35803),post_dispatch32=True,top=scene);assert not a2 and s2[K('pump_pending34')]=='1'
a,s=run(ON,store=s,rv=h['rva'],top=scene);assert a==[('dispatch32_pump',{})] and s[K('fast_only')]=='0' and s[K('pump_pending34')]=='0'
a,s=run(ON,store=s,rv=h['rva'],top=scene,fail_pump34=True);assert not a and s[K('fast_only')]=='0'
# A themed foreground activity pauses background catalog traffic and quarantines
# an echoed-ID helper read before the native singleton is overwritten.
s=S(pending='activity_list',expect_id=6590,phase=12,extra_phase=12,service_turn=2)
s['egskip_activity25_list_6590']='1'
top={'type':123,'name':'ActivityWindow_hightea'}
a,s=run(ON,store=s,rv=rv(34203),reply={'ActyId':6590,'ActyEntryId':6590},top=top)
assert s[K('pending')]=='' and s[K('phase')]=='12',s.get(K('pending'))
s=S(pending='coin20_data',expect_id=1);s['egskip_activity25_list_6590']='1'
_,s=run(ON,store=s,rv=rv(34203),reply={'ActyId':6590,'ActyEntryId':6590},top=top);assert s[K('pending')]=='coin20_data'
s=S(pending='act_data27',expect_id=6591,park27_pending='chain_data');_,s=run(ON,rv=0xe683,store=s,arg1=6591)
assert s[K('pending')]=='' and s[K('park27_pending')]=='' and s[K('activity_manual_until34')]==str(N+120)
# A selected friend is reserved while main combat finishes, then queried fresh.
friends=[{'PlayerBasicInfo':{'PlayerId':9000000009,'Locked':0},'TreasureType':1,'Occupied':0,'MineWarFreeEnabled':0}]
world={'MineCaveData':{'FriendList':friends}}
s=S(service_turn=2,extra_phase=8,mine_ready=N,mine_slots=0,main_flight=N-1)
a,s=run(ON,store=s,extra=world);assert not codes(a) and s[K('extra_phase')]=='9' and s[K('mine_hold34')]==str(N+45),a
# The new-main wrapper may not starve this pending mine action, even without bit32.
a,_=run(ON,store=dict(s),rv=0x4b520);assert not a
# Keep independent recurring deadlines current to isolate the reserved mine lane.
for k in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(k)]=str(N+31)
s[K('farm20_due')]=str(N+600);s[K('worker_at')]=str(N+31)
a,s=run(ON,store=s,extra=world,now=N+31);assert codes(a)==[37305] and a[0][1]['PlayerId']==9000000009,a
# The reservation is bounded; an abandoned selection releases by 45s.
s=S(service_turn=2,extra_phase=9,mine_hold34=N+45,main_flight=N+40,worker_at=N+46)
for k in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(k)]=str(N+46)
s[K('farm20_due')]=str(N+600)
_,s=run(ON,store=s,now=N+46);assert s[K('mine_hold34')]=='0' and s[K('extra_phase')]=='8'
print('V33 stability: cold dispatch without page/DataInfo; deferred public callback coalescing and exception cleanup; themed activity read isolation/manual lease; mine reservation, fresh post-combat detail and bounded release passed. Simulated generated IL only.')
