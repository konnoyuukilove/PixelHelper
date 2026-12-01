from check_daily import *
N=1794743557;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
page={'type':VIEW,0x4004650:0,0x400465e:0,0x4004662:False,0x400465a:-1,0x400464d:{'CurSnapNearestItemIndex':0}}
scene={'type':0x02000fa5};grid=[{'GridId':i,'GroundType':1,'ResType':0,'Unlocked':1} for i in [1,2]]
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s,mask=AUTO,top=page):return run(mask,store=s,top=top,scene58=scene,now=N,full_prefix=True,inventory={1026:10},extra={'MineData':{'GridList':grid,'Depth':100}})
def requests(a):return [x for x in a if x[0].rsplit('_',1)[-1].isdigit()]
def queues(a):return [x for x in a if x[0]=='deferred_pump34']
# Mining alone, no daily flag, seeds exactly one 50ms native-main-thread timer.
a,s=tick(S());assert len(queues(a))==1 and queues(a)[0][1]['delay']==50,a
_,same=tick(s);assert same[K('pump_pending34')]=='1'
h=manifest['helpers'][0]
a,s=run(AUTO,rv=h['rva'],store=s,top=page,scene58=scene,now=N)
assert a==[('dispatch32_pump',{})] and s[K('fast_only')]=='0' and s[K('pump_pending34')]=='0',a
# Model the callback's OnTimer invocation (the IL VM does not recurse calls).
s[K('fast_only')]='2';a,s=tick(s);assert not requests(a) and len(queues(a))==1,a
nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n1\n2\n1026\n';s[K('pump_pending34')]='0';s[K('fast_only')]='2'
a,s=tick(s);assert len(requests(a))==1 and requests(a)[0][1]['GridId']==2 and s[K('ore_wait48')]=='1',a
# Many fast callbacks cannot issue another paid action before ACK.
for _ in range(20):
 s[K('pump_pending34')]='0';s[K('fast_only')]='2';a,s=tick(s);assert not requests(a) and len(queues(a))==1,a
assert PATH+'feature32' not in s
# Wrong reply doesn't release the barrier; exact native ACK does.
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':99,'Index':1},now=N);assert s[K('ore_ack48')]=='0'
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':2,'Index':1},now=N);assert s[K('ore_ack48')]=='1'
s[K('fast_only')]='2';s[K('pump_pending34')]='0';a,s=tick(s);assert s[K('ore_wait48')]=='0' and not requests(a),a
# Switching off, leaving MineWindow, manual recording, explicit pause or timeout
# never seeds an ongoing fast loop. Ordinary daily continuations still work.
for opts in [dict(mask=0),dict(top=None)]:
 a,_=tick(S(),**opts);assert not queues(a),a
for path in ['mine-paused62','mine-record-mode']:
 st=S();st[PATH+path]='';a,_=tick(st);assert not queues(a),a
st=S(ore_halt48=1,ore_epoch48='True');a,_=tick(st);assert not queues(a),a
st=S(fast_only=2);st[PATH+'mine-paused62']='';a,st=tick(st);assert not requests(a) and not queues(a)
a,st=run(AUTO,rv=h['rva'],store=S(),top=page,scene58=scene,now=N,fail_pump34=True);assert not a and st[K('fast_only')]=='0' and st[K('pump_pending34')]=='0'
print('Speed74 PASS: mining-only 50ms coalesced queued continuation; dedicated mine core; 20 pending-ACK callbacks send no duplicates; exact ACK barrier; opt-out/navigation/record/pause/timeout stop; exception cleanup. Generated IL simulation, not phone timing.')
