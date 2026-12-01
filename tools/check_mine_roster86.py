from check_daily import *
import check_daily as d
from copy import deepcopy
import ctypes
N=1728000000;TARGET=12460002934
OLD_IDS=[98,104,99,107,103,97];REAL=[27,16,81,26,38,73]
slots=[{'Id':v,'Pos':i+1,'Tier':30,'SkinId':0} for i,v in enumerate(OLD_IDS)]
heroes=[{'HeroId':v,'Tier':30,'CurSkin':100000+v*100+2,'Power':9000-i,'Attack':6000-i} for i,v in enumerate(REAL)]+[{'HeroId':v,'Tier':30,'CurSkin':0,'Power':99000-i,'Attack':99000-i} for i,v in enumerate(OLD_IDS)]
pets=[{'Id':x,'Pos':i+1,'Tier':0} for i,x in enumerate([9301,9306,9305,9304])]
def S():
 s=dict(BASE)
 for k,v in dict(service_turn=2,phase=16,extra_phase=9,mine_target=TARGET,mine_detail_ready=N,mine_slots=2).items():s[K(k)]=str(v)
 s['egskip86_power_ready']='0';s['egskip86_animals_ready']='0'
 return s
cave={'ConsumeEnergy':10,'PlayerId':TARGET,'SnatcherBasicInfo':None}
def tick(s,now=N):
 for k in ['quick_check','friend_check','afk_check','coin20_at','manor_check46']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+1000);s[K('service_turn')]='2'
 return run(ON,store=s,now=now,formation=slots,hero_list=heroes,animals=pets,extra={'MineCaveData':cave},inventory={1039:100},mine_preloaded86=False)
def codes(a):return [int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def post(rv,s,reply,now=N):
 original=d._baseline32();b=read_method_body_from_bytes(original.get_data(rv,100000));size=sum(5 if i.opcode.name=='ret' or i.opcode.name.endswith('.s') and i.opcode.name.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) else i.size for i in b.instructions)
 x=rows[rv]
 return run(ON,rv=rv,store=s,now=now,reply=reply,segment42=(size,x['code_size']-x['changed_start']),mine_preloaded86=False)
# Historical fixture uses pre-update tokens; execute only against its original baseline.
if len(p.net.mdtables.MethodDef.rows)==34886:
 # Reproduce the uploaded old DLL's exact bad full main formation, not a mock.
 raw=(r/'build/upgrade_fixtures/runtime_v85.bytes').read_bytes();lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
 buf=ctypes.create_string_buffer(raw,len(raw));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(raw)//4,key)
 oldp=dnfile.dnPE(data=buf.raw[:-4]);oldm=json.loads((r/'build/runtime_manifest_v85.json').read_text());saved=d.p,d.manifest,d.rows
 try:
  d.p=oldp;d.manifest=oldm;d.rows={x['original_rva']:x for x in oldm['methods']};d.method.cache_clear()
  s=S();s.update({'egskip78_mine_team_ready78':str(N),'egskip78_mine_team_target78':str(TARGET)})
  a,s=tick(s);m=next(v for n,v in a if n.endswith('37307'));assert [x['Id'] for x in m['TeamList']]==OLD_IDS
  print('85 reproduced: full cached main team reuses already-in-battle IDs',OLD_IDS,flush=True)
 finally:d.p,d.manifest,d.rows=saved;d.method.cache_clear()

# Cold state refreshes native power and pets before rival query/energy mutation.
s=S();a,s=tick(s);assert codes(a)==[31010] and s[K('pending')]=='mine_power86',a
assert not int(s.get(K('mine_sent_at'),0)) and not s.get('egskip_mine24_retry_'+str(TARGET)),s
_,s=post(0x626cc,s,{'HeroPowerList':[]});assert s['egskip86_power_ready']==str(N) and s[K('pending')]==''
a,s=tick(s);assert codes(a)==[35901],a
_,s=post(0x57a58,s,{});assert s['egskip86_animals_ready']==str(N) and s[K('pending')]==''
a,s=tick(s);assert codes(a)==[34118],a
_,s=run(ON,rv=0x58400,store=s,now=N,reply={'PlayerId':TARGET,'BattleType':9,'RivalBattleInfo':None,'InBattleHeroIdList':OLD_IDS},mine_preloaded86=False)
assert s['egskip86_blocked_heroes']==','+','.join(map(str,OLD_IDS))+','
before=deepcopy((slots,heroes,pets));a,s=tick(s);assert codes(a)==[37307],a
m=a[0][1];assert [x['Id'] for x in m['TeamList']]==REAL and [x['SkinId'] for x in m['TeamList']]==[100000+x*100+2 for x in REAL],m
assert [{k:v for k,v in x.items() if k!='ctor'} for x in m['SpiritTeamList']]==pets
assert (slots,heroes,pets)==before and s[K('mine_slots')]=='2'
# Manual full reply while an old rival preparation waits cancels only mine work.
s=S();s[K('pending')]='mine_team78';s[K('mine_target')]='12460000203';s['egskip78_mine_team_ready78']=str(N)
_,s=post(0x667cc,s,{'PlayerId':TARGET,'Success':1,'SnatchedTreasureList':[{'TreasureType':1},{'TreasureType':3},{'TreasureType':3}]})
assert s[K('mine_slots')]=='3' and s[K('pending')]=='' and s[K('extra_phase')]=='6' and s['egskip78_mine_team_ready78']=='0'
s[K('extra_phase')]='9';a,s=tick(s,now=N+2);assert 37307 not in codes(a) and 34118 not in codes(a),a
# Three list entries with one empty entry are two occupied mines, never three.
s=S();s[K('pending')]='coin20_data';_,s=post(0x667cc,s,{'PlayerId':TARGET,'Success':1,'SnatchedTreasureList':[{'TreasureType':1},{'TreasureType':3},{'TreasureType':0}]})
assert s[K('mine_slots')]=='2' and s[K('pending')]=='coin20_data' and s[K('mine_retry_at')]==str(N+15)
# Correlation failures cannot populate blocked IDs or grant rival readiness.
s=S();s[K('pending')]='mine_team78';s.update({'egskip78_mine_team_owner78':str(N),'egskip78_mine_team_target78':str(TARGET)})
_,s=run(ON,rv=0x58400,store=s,now=N,reply={'PlayerId':TARGET+1,'BattleType':9,'InBattleHeroIdList':OLD_IDS},mine_preloaded86=False)
assert not s.get('egskip86_blocked_heroes')
print('86 PASS: cold power/pets->matching rival->exclude blocked heroes->fresh private native one-key team; manual3-slot reply cancels stale mine only; real occupation count; no fabricated slots, no shared formation writes.',flush=True)

# Native data remains intact; owned/late pet replies cannot open AnimalWindow.
o=d._baseline32();x,b,_,_=method(0x57a58)
changed=b.raw_bytes[b.header_size+x['changed_start']:]
assert bytes([0x7d])+int(0x4003999).to_bytes(4,'little') in changed
assert bytes([0x28])+int(0x2b0000ec).to_bytes(4,'little') not in changed
native=read_method_body_from_bytes(o.get_data(0x57a58,100000));raw_native=native.raw_bytes[native.header_size:native.header_size+native.code_size]
assert b.raw_bytes[b.header_size+x['original_start']:b.header_size+x['changed_start']]==raw_native
s=S();s[K('pending')]='coin20_data';s['egskip86_animals_owner']=str(N)
_,s=run(ON,rv=0x57a58,store=s,now=N,mine_preloaded86=False);assert s[K('reply_bg')]=='1' and s[K('pending')]=='coin20_data'
_,s=run(ON,rv=0x18a6a,store=s,now=N,mine_preloaded86=False);assert s['egskip86_animals_owner']=='0'
_,s=run(ON,rv=0x57a58,store=s,now=N,mine_preloaded86=False);assert s[K('reply_bg')]=='0'
print('86 PASS: pet data updates retained, owned/late opens suppressed, manual navigation remains native; preparation is not recorded as an energy spend.',flush=True)

# Opening pets manually while its helper refresh waits must restore native UI ownership.
s=S();s[K('pending')]='mine_animals86';s['egskip86_animals_owner']=str(N)
_,s=run(ON,rv=0x18a6a,store=s,now=N,mine_preloaded86=False);assert s[K('pending')]=='' and s['egskip86_animals_owner']=='0'
_,s=run(ON,rv=0x57a58,store=s,now=N,mine_preloaded86=False);assert s[K('reply_bg')]=='0'
_,s=post(0x57a58,s,{});assert s['egskip86_animals_ready']==str(N)
print('86 PASS: manual pet navigation takes ownership; real manual data refresh also warms the cache.',flush=True)
# Expired data is refreshed instead of guessing, and fully blocked parties spend no energy.
for power,animal,expected in [(N-61,N,31010),(N,N-601,35901)]:
 s=S();s['egskip86_power_ready']=str(power);s['egskip86_animals_ready']=str(animal)
 a,s=tick(s);assert codes(a)==[expected],(expected,a)
s=S();s.update({'egskip86_power_ready':str(N),'egskip86_animals_ready':str(N),'egskip78_mine_team_ready78':str(N),'egskip78_mine_team_target78':str(TARGET),'egskip86_blocked_heroes':','+','.join(map(str,OLD_IDS+REAL))+','})
a,s=tick(s);assert 37307 not in codes(a) and s[K('mine_slots')]=='2' and s[K('mine_retry_at')]==str(N+60)
# Delimited ID1 cannot accidentally exclude hero11.
s=S();s.update({'egskip86_power_ready':str(N),'egskip86_animals_ready':str(N),'egskip78_mine_team_ready78':str(N),'egskip78_mine_team_target78':str(TARGET),'egskip86_blocked_heroes':',1,'})
a,s=run(ON,store=s,now=N,formation=[{'Id':98,'Pos':1,'Tier':30,'SkinId':0}],hero_list=[{'HeroId':1,'Tier':30,'CurSkin':0,'Power':999,'Attack':999},{'HeroId':11,'Tier':30,'CurSkin':100,'Power':10,'Attack':10}],extra={'MineCaveData':cave},inventory={1039:100},mine_preloaded86=False)
m=next(v for n,v in a if n.endswith('37307'));assert [x['Id'] for x in m['TeamList']]==[11]
print('86 PASS: native data expiry refresh, all-blocked no spend, exact hero-ID boundaries.',flush=True)
