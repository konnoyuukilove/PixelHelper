# Replay the uploaded one-slot / alternating failed targets timing pattern.
from check_daily import *
import check_daily as d
import ctypes
N=1728000000
CODES=lambda a:[int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
F=[12460001000,12460002000,12460002934,12460004068,12460004596]
BAD=set(F[2:4]);BASE83=dnfile.dnPE(str(r/'build/original.dll'))
def replyrv(n):
 return next(m.row.Rva for t in BASE83.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
def exercise(limit=800,reorder=False):
 s=dict(BASE);occupied=1;now=N;seen=[];friendlists=[];dead=False
 friends=[{'PlayerBasicInfo':{'PlayerId':x,'Locked':0},'TreasureType':3 if x in BAD else 1,'Occupied':int(x==F[-1]),'MineWarFreeEnabled':0} for x in F]
 for k,v in dict(service_turn=2,phase=16,extra_phase=6,mine_slots=1,mine_due27=0,mine_retry_at=0).items():s[K(k)]=str(v)
 def ack(code,data):
  nonlocal s
  _,s=run(ON,rv=replyrv(code),store=s,now=now,reply=data)
 for step in range(limit):
  if s.get(K('pending'))=='mine_snatch':now=max(now,int(s[K('sent')])+16)
  if not s.get(K('pending')):now=max(now,int(s.get(K('mine_retry_at'),0)))
  if not s.get(K('pending')) and s.get(K('extra_phase'))=='0':
   # The uploaded phone services other lanes between recovery mine passes.
   now+=160;s[K('extra_phase')]='6'
  for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46','farm19_ready','forge_ready']:s[K(k)]=str(now)
  s[K('farm20_due')]=str(now+1000);s[K('service_turn')]='2';s[K('phase')]='16'
  target=int(s.get(K('mine_target'),42))
  cave={'PlayerId':target,'FriendList':friends,'ConsumeEnergy':10,'SnatcherBasicInfo':None,'CreatedTreasureInfo':{'TreasureType':3},'SnatchedTreasureDic':{i:{'TreasureType':1,'TreasureState':1,'LeftSec':N+99999,'PlayerId':F[-i]} for i in range(1,occupied+1)}}
  a,s=run(ON,store=s,now=now,inventory={1039:91},extra={'MineCaveData':cave});cs=CODES(a)
  if cs:
   assert len(cs)==1,(now,a)
   n=cs[0];slots=[{'TreasureType':1}]*occupied
   if n==37301:ack(37302,{'PlayerBasicInfo':{'PlayerId':42},'SnatchedTreasureList':slots})
   elif n==37303:
    if reorder and len(seen)==2 and len(friendlists)>1:friends[0],friends[1]=friends[1],friends[0]
    friendlists.append([x['PlayerBasicInfo']['PlayerId'] for x in friends]);ack(37304,{'FriendTreasureList':friends})
   elif n==37305:ack(37306,{'PlayerId':target,'CreatedTreasureInfo':{'TreasureType':3}})
   elif n==34118:ack(34119,{'PlayerId':target,'BattleType':9,'RivalBattleInfo':None})
   elif n==37307:
    sent=a[0][1]['PlayerId'];assert sent==target and occupied<3
    seen.append(sent)
    if sent not in BAD:
     occupied+=1;ack(37308,{'PlayerId':sent,'Success':1,'SnatchedTreasureList':[{'TreasureType':1}]*occupied})
     for f in friends:
      if f['PlayerBasicInfo']['PlayerId']==sent:f['Occupied']=1
   else:raise AssertionError((n,a))
  if occupied==3:return seen,s
  if len(seen)>=6:return seen,s
  now+=1
 raise AssertionError(('no progress',seen,s))
# Reproduce the actual old DLL; do not compare against a Python imitation.
oldraw=(r/'build/upgrade_fixtures/runtime_v83.bytes').read_bytes();lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
buf=ctypes.create_string_buffer(oldraw,len(oldraw));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(oldraw)//4,key)
old=dnfile.dnPE(data=buf.raw[:-4]);oldm=json.loads((r/'build/runtime_manifest_v83.json').read_text());saved=d.p,d.manifest,d.rows
try:
 d.p=old;d.manifest=oldm;d.rows={x['original_rva']:x for x in oldm['methods']};d.method.cache_clear()
 before,state=exercise();assert len(before)==6 and set(before)==BAD and state[K('mine_slots')]=='1',(before,state)
 print('83 reproduced: repeated timed-out bottom targets starve earlier friends:',before,flush=True)
finally:d.p,d.manifest,d.rows=saved;d.method.cache_clear()
for reorder in [False,True]:
 after,state=exercise(reorder=reorder)
 assert after[:2]==[F[3],F[2]] and len(after)==4 and set(after[2:])==set(F[:2]) and state[K('mine_slots')]=='3',(after,{k:v for k,v in state.items() if 'mine' in k and 'log' not in k})
 print('84 PASS: failed targets visited once per sweep, own-slot recheck retained, fills simulated 1->2->3 without opening UI:',after,'reorder=',reorder,flush=True)

# Seen identities belong to the current account, not another account's sweep.
target=12460004068
friend={'PlayerBasicInfo':{'PlayerId':target,'Locked':0},'TreasureType':3,'Occupied':0,'MineWarFreeEnabled':0}
for role,expect in [(42,False),(43,True)]:
 s=dict(BASE)
 for k,v in dict(phase=16,service_turn=2,extra_phase=8,mine_slots=1,mine_ready=N,mine_offset=0).items():s[K(k)]=str(v)
 s['egskip84_mine_pass']=str(N);s['egskip84_mine_seen_42 ; '+str(target)]=str(N)
 a,s=run(ON,store=s,now=N,role=role,extra={'MineCaveData':{'FriendList':[friend]}})
 assert (s.get(K('extra_phase'))=='9')==expect,(role,a,s.get(K('extra_phase')))
print('84 PASS: seen-target records isolated by player ID',flush=True)
