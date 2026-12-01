from check_ore48 import *
from copy import deepcopy
FEED=PATH+'mine-execution62.txt'
# Verify the real native implementation: unlock hides the mask/removes timer,
# but does NOT clear _timerIdLock. A nonzero handle is normal after unlocking.
for rva in [0x12f218,0x12fdc0]:
 b=read_method_body_from_bytes(orig.get_data(rva,1000))
 assert not any(i.opcode.name=='stfld' and i.operand.value==0x400465e for i in b.instructions)
assert any(i.opcode.name=='callvirt' and i.operand.value==0x0a000050 for i in read_method_body_from_bytes(orig.get_data(0x12f218,1000)).instructions)
# Old boolean guard would block all three tools forever after this stale handle.
for tool,label in [(1026,'镐子'),(1028,'地钻'),(1029,'炸药')]:
 pp=deepcopy(page);pp[0x400465e]=123456789;pp['mask62']={'active':False}
 grids=[cell(17),cell(18)]
 def step(ss,**kw):return run(AUTO,store=ss,top=pp,now=kw.get('now',N),inventory={1026:20,1028:20,1029:20},extra={'MineData':{'GridList':grids,'Depth':100}})
 a,ss=step(S());assert not reqs(a) and PATH+'mine-snapshot.txt' in ss
 ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n0\n17\n'+str(tool)+'\n'
 a,ss=step(ss);assert len(reqs(a))==1 and reqs(a)[0][1]['ToolId']==tool,(a,ss.get(FEED))
 assert label+'操作已发送' in ss[FEED]
 # One in flight, exact ACK required, late/stale replies cannot resend.
 a,ss=step(ss,now=N+1);assert not reqs(a) and '等待对应回包' in ss[FEED]
 _,ss=run(AUTO,rv=0x65d34,store=ss,reply={'GridId':17,'Index':0})
 grids[0]['GroundType']=0
 a,ss=step(ss,now=N+2);assert not reqs(a) and ss[K('ore_wait48')]=='0'
 ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n1\n18\n1026\n'
 a,ss=step(ss,now=N+3);assert len(reqs(a))==1 and reqs(a)[0][1]['GridId']==18
# Genuine native blockers still prohibit spending, while observations stay available.
for change,word in [({'mask62':{'active':True}},'遮罩'),({0x4004662:True},'动画'),({0x400465a:0},'按压'),({'mask62':None},'初始化')]:
 pp=deepcopy(page);pp.update(change);pp[0x400465e]=444
 a,ss=tick(grids=[cell(1)],top=pp);assert not reqs(a) and PATH+'mine-snapshot.txt' in ss and word in ss[FEED],ss.get(FEED)
 ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n0\n1\n1026\n'
 a,ss=tick(ss,[cell(1)],top=pp);assert not reqs(a)
# A foreign task lease no longer prevents observing the mine, and still prevents sending.
a,ss=tick(S(pending='farm_data',sent=N,serial_family47='farm_data'),[cell(1)])
assert not reqs(a) and PATH+'mine-snapshot.txt' in ss and '日常任务' in ss[FEED]
# Empty list view is a genuine initialization wait, not a request to reinstall.
pp=deepcopy(page);pp[0x400464d]=None
a,ss=tick(grids=[cell(1)],top=pp);assert not reqs(a) and '初始化' in ss[FEED]
# During in-flight inventory deduction no intermediate snapshot/nonce is published.
a,ss=tick(S(ore_wait48=1,ore_ack48=0,ore_sent48=N,ore_nonce49='stable'),[cell(1)],now=N+1)
assert not reqs(a) and PATH+'mine-snapshot.txt' not in ss and ss[K('ore_nonce49')]=='stable'
print('MineLock62: real native stale timer reproduction; pick/drill/bomb send + ACK + continuation; real mask/animation/touch/init guards; observe during foreign lease; no in-flight nonce changes passed')

# Paused mode rejects even an old valid plan at the native boundary.
a,ss=tick(grids=[cell(1)]);ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n0\n1\n1026\n';ss[PATH+'mine-paused62']=''
a,ss=tick(ss,[cell(1)]);assert not reqs(a) and '暂停' in ss[FEED]
