from check_ore48 import *
import subprocess
# A matching reply allows snapshot publication and a new route in the same
# server second. The old one-second cooldown no longer blocks the next action.
a,s=planned([cell(1),cell(2)],1026);assert reqs(a)
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':1,'Index':0},now=N)
a,s=tick(s,[cell(1,0),cell(2)],now=N);nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n1\n2\n1026\n'
a,s=tick(s,[cell(1,0),cell(2)],now=N);assert len(reqs(a))==1 and reqs(a)[0][1]['GridId']==2
# True timeout never replays a spend. Wrong late replies cannot unlatch it;
# the exact matching reply can recover without toggling the feature.
a,s=planned([cell(1),cell(2)],1026);a,s=tick(s,[cell(1),cell(2)],now=N+15)
assert s[K('ore_halt48')]=='1' and '超时' in s[PATH+'mine-alert.txt'] and not reqs(a)
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':2,'Index':1},now=N+16)
a,s=tick(s,[cell(1),cell(2)],now=N+16);assert s[K('ore_halt48')]=='1' and not reqs(a)
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':1,'Index':0},now=N+17)
a,s=tick(s,[cell(1,0),cell(2)],now=N+17);assert s[K('ore_halt48')]=='0' and s[PATH+'mine-alert.txt']=='' and not reqs(a)
nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n1\n2\n1026\n';a,s=tick(s,[cell(1,0),cell(2)],now=N+17);assert len(reqs(a))==1
# A user-requested manual action is observed and drained before resuming; a
# timeout latch does not force an OFF/ON cycle after that action succeeds.
s=S(ore_halt48=1,ore_grid48=1,ore_index48=0,ore_epoch48=1)
_,s=run(AUTO,rv=sv,store=s,arg0_override41={'type':REQVIEW,'GridId':8,'Index':7},now=N)
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':8,'Index':7},now=N)
a,s=tick(s,[cell(1)],now=N);assert s[K('ore_halt48')]=='0' and s[K('ore_wait48')]=='0'
subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',str(r/'build/mining55-test'),str(r/'src/com/yuuki/egskip/MinePlanner.java'),str(r/'tools/MinePlannerTest.java'),str(r/'tools/MiningCategoriesTest.java')],check=True)
for name in ['MinePlannerTest','MiningCategoriesTest']:subprocess.run(['java','-cp',str(r/'build/mining55-test'),'com.yuuki.egskip.'+name],check=True)
print('0.50 production IL: no fixed post-ACK second; one request at a time; timeout alert, wrong late reply rejection, matching late reply/manual-success recovery and fresh nonce required before continuation passed. UI is compiled, not device-verified.')
