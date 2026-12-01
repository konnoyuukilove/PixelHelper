from check_daily import *
vmrun=run
def run(*args,**kwargs):
 if kwargs.get("rv",0x8f0fc)==0x8f0fc and kwargs.get("store") is not None:kwargs["store"][K("service_turn")]='4'
 return vmrun(*args,**kwargs)
N=1728000000
codes=lambda a:[int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def state(phase=12,**values):
 s=dict(BASE);s[K('phase')]=str(phase)
 for k,v in values.items():s[K(k)]=str(v)
 return s
entries=[{'ActyEntryId':17},{'ActyEntryId':23}]
# Discover each login-advertised entry; don't open any user controller.
s=state();a,s=run(ON,store=s,extra={'ActivityData':{0x400387c:entries}})
assert codes(a)==[34202] and a[0][1]['ActyEntryId']==17 and s[K('entry_index')]=='1'
assert s['egskip_activity25_list_17']=='1' and s[K('activity_sending25')]=='0'
_,s=run(ON,rv=0x53568,store=s,reply={'ActyEntryId':17});assert s[K('phase')]=='13' and s[K('reply_bg')]=='1'
# Skip irrelevant and null activities, then query the actual ID of the sea activity.
acts=[None,{'PrefabName':'other','TitleText':'other','ActyId':5},{'PrefabName':'ActivityVoyageWindow','TitleText':'秘海寻宝','ActyId':101},{'PrefabName':'ChainPackWindow','TitleText':'限定礼包','ActyId':102}]
a,s=run(ON,store=s,extra={'ActivityData':{'ActyEntryId':17,0x4003892:acts}})
assert codes(a)==[34204] and a[0][1]['ActyId']==101 and s[K('module_index')]=='3'
_,s=run(ON,rv=0x53dac,store=s,reply={'ActyId':101,'ActyLeftSec':100,'CurNum':0,'CurBoxNum':0,'MaxBoxNum':3})
assert s[K('phase')]=='14' and s[K('reply_bg')]=='1' and s[K('known_sea')]=='101'
# Exhausted sea moves to the next module, rather than refetching the entry or buying a paid pack.
a,s=run(ON,store=s,extra={'ActivityData':{'ActyEntryId':17,0x4003892:acts,'ActyId':101,'ActyLeftSec':N+100,'CurNum':0,'CurBoxNum':0,'MaxBoxNum':3}})
assert codes(a)==[34204] and a[0][1]['ActyId']==102
_,s=run(ON,rv=0x5b510,store=s,reply={'ActyId':102});assert s[K('phase')]=='17' and s[K('reply_bg')]=='1'
# No free pack: move to entry 23 once, and use its own identifier.
a,s=run(ON,store=s,extra={'ActivityData':{'ActyEntryId':17,0x4003892:acts,0x400387c:entries}})
assert codes(a)==[34202] and a[0][1]['ActyEntryId']==23
# Late replies are silent independently of current pending kind or timeout.
for rv,kind,getter,ident in [(0x53568,'list','ActyEntryId',17),(0x53dac,'detail','ActyId',101),(0x5b510,'detail','ActyId',102)]:
 s=state();s[K('pending')]='coin20_data';s['egskip_activity25_'+kind+'_'+str(ident)]='1'
 _,s=run(ON,rv=rv,store=s,reply={getter:ident});assert s[K('reply_bg')]=='1' and s[K('pending')]=='coin20_data'
 # A native manual request setter clears only the matching owner, preserving manual navigation.
 setter=0xe3cc if kind=='list' else 0xe683
 _,s=run(ON,rv=setter,store=s,arg1=ident)
 _,s=run(ON,rv=rv,store=s,reply={getter:ident});assert s[K('reply_bg')]=='0'
# Explicit manual request supersedes a pending automatic request to that same ID too.
s=state();s.update({K('pending'):'chain_data',K('expect_id'):'102','egskip_activity25_detail_102':'1'})
_,s=run(ON,rv=0xe683,store=s,arg1=102);_,s=run(ON,rv=0x5b510,store=s,reply={'ActyId':102});assert s[K('reply_bg')]=='0'
# Auto setter does not clear ownership; disabling automation never prevents native manual setters.
s=state(activity_sending25=1);s['egskip_activity25_detail_102']='1'
_,s=run(ON,rv=0xe683,store=s,arg1=102);assert s['egskip_activity25_detail_102']=='1'
s[K('activity_sending25')]='0';_,s=run(0,rv=0xe683,store=s,arg1=102);assert s['egskip_activity25_detail_102']==''
# Failed detail advances past that module after normal timeout, with unrelated deadlines intact.
s=state(13,module_index=3,recover=13);s[K('pending')]='chain_data';s[K('sent')]=str(N-15)
_,s=run(ON,store=s);assert s[K('phase')]=='13' and s[K('module_index')]=='3' and s[K('pending')]==''
# Completed scan waits 120s; a manual activity window prevents any automatic discovery.
a,s=run(ON,store=state(),extra={'ActivityData':{0x400387c:[]}});assert not a and s[K('activity_due25')]==str(N+120)
a,s=run(ON,store=state(activity_due25=N+1),extra={'ActivityData':{0x400387c:entries}});assert not a
activity_type=next(0x02000001+j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='ActivityWindow')
a,_=run(ON,store=state(),extra={'ActivityData':{0x400387c:entries}},top={'type':activity_type});assert not a
# Check the real changed handler code, not only a simulated flag.
for rv,forbidden in [(0x53568,{0x2b000011,0x2b000222}),(0x53dac,{0x06004ef9,0x2b000226}),(0x5b510,{0x06004f7d})]:
 x,b,ins,_=method(rv);tail=[i for i in b.instructions if b.header_size+x['changed_start']<=i.offset]
 assert not any(i.opcode.name in ['call','callvirt'] and getattr(i.operand,'value',0) in forbidden for i in tail)
print('V25 production IL: complete entry/module discovery, actual IDs, exhausted rewards progress, late silent replies, manual/auto setters, pending ownership, timeout continuation, 120s idle recheck and manual-window yield passed; exact native navigation calls removed from changed handlers.')

# Chain-task activities now have a separate native reward handler; redirects still yield.
a,s=run(ON,store=state(13,activity_entry25=17),extra={'ActivityData':{'ActyEntryId':17,0x4003892:[{'PrefabName':'ActivityChainTaskWindow','TitleText':'赏金任务','ActyId':301}]}});assert codes(a)==[34204] and s[K('pending')]=='act_chain27'
a,_=run(ON,store=state(13,activity_entry25=17),extra={'ActivityData':{'ActyEntryId':17,0x4003892:[{'PrefabName':'ChainPackWindow','TitleText':'限定礼包','ActyId':302,'ClickJumpType':1}]}});assert not a
# Manual request for one ID does not release unrelated automatic owners.
s=state();s.update({'egskip_activity25_detail_101':'1','egskip_activity25_detail_102':'1'})
_,s=run(ON,rv=0xe683,store=s,arg1=101);assert s['egskip_activity25_detail_101']=='' and s['egskip_activity25_detail_102']=='1'
print('V25 narrow chain-pack selection excludes chain-task and redirected activity pages; manual ownership remains isolated per identifier.')
