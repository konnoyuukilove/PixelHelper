from check_daily import *
import check_daily as d
from copy import deepcopy
import ctypes
N=1728000000

def S(**changes):
 s=dict(BASE)
 for k,v in dict(manor_check46=N,**changes).items():s[K(k)]=str(v)
 return s

def codes(a):return [int(n.rsplit('_',1)[-1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]

def cat_stall():return S(service_turn=1,worker_phase=4,serial_family47='cat_data',serial_lane47=1,serial_started47=N,cat_due27=N+3600,farm_next58=N+3600)
# Reproduce the actual delivered 0.79 with its complete original metadata.
old=(r/'build/upgrade_fixtures/runtime_v79.bytes').read_bytes();lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
buf=ctypes.create_string_buffer(old,len(old));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(old)//4,key)
saved=d.p,d.manifest,d.rows
try:
 d.p=dnfile.dnPE(data=buf.raw[:-4]);d.manifest=json.loads((r/'build/runtime_manifest_v79.json').read_text());d.rows={x['original_rva']:x for x in d.manifest['methods']};d.method.cache_clear()
 for dt in [0,1,60,102,179]:
  a,s=run(ON,store=cat_stall(),now=N+dt);assert not a and s[K('serial_family47')]=='cat_data'
finally:
 d.p,d.manifest,d.rows=saved;d.method.cache_clear()
# Current build releases immediately, sends the next eligible town query once.
a,s=run(ON,store=cat_stall());assert codes(a)==[36401],(a,s)
assert s[K('serial_family47')]=='town_data' and s[K('pending')]=='town_data'
assert not run(ON,store=s)[0]
# Forge finishes at extra phase6. Its old family cannot block the mine query.
s=S(service_turn=2,extra_phase=6,serial_family47='forge_data',serial_lane47=2,serial_started47=N)
a,s=run(ON,store=s);assert codes(a)==[37301],a
assert s[K('pending')]=='mine_self' and s[K('serial_family47')]=='mine_self'
# Never release a real primary/dispatch/park pending slot during phase repair.
for wait in ['pending','dispatch32_pending','park27_pending']:
 s=cat_stall();s[K(wait)]='unrelated';s[K('sent')]=str(N);s[K('dispatch32_sent')]=str(N);s[K('park27_sent')]=str(N)
 a,out=run(ON,store=s);assert not a and out[K(wait)]=='unrelated'
 assert out[K('serial_family47')]=='cat_data'
# Stale reward snapshots cause one claim, a fresh query, then back off while
# retaining real reward accounting. No clearing recording/settings/ledgers.
s=S(service_turn=1,worker_phase=3,cat_ready=N)
cat={'CatSpriteData':{0x4003a36:2,0x4003a38:5,0x4003a3c:10}}
a,s=run(ON,store=s,extra=cat);assert codes(a)==[39004]
# Feed a matching ACK using resolved original protocol address.
def rv(n):return next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n) for m in t.MethodList if str(m.row.Name)=='Run')
_,s=run(ON,rv=rv(39005),store=s)
s[K('service_turn')]='1';s[K('worker_phase')]='3';s[K('cat_ready')]=str(N+1)
a,s=run(ON,store=s,extra=cat,now=N+1);assert 39004 not in codes(a)
assert s[K('cat_due27')]==str(N+61) and s[K('serial_family47')]==''
# Non-finished server state releases the per-catch guard for the next catch.
_,s=run(ON,rv=rv(39002),store=s,reply={'State':0},now=N+2)
assert s['egskip80_cat_claim_sig']==''
# Missing guild cache now obtains a native background snapshot, then signs in.
s=S(service_turn=5);s['egskip80_guild_base_due']='0'
a,s=run(ON,store=s);assert codes(a)==[35701],a
assert s[K('pending')]=='guild_base80'
_,s=run(ON,rv=rv(35702),store=s,reply={'PlayerGuild':{'ShowSignIn':1}})
assert s[K('reply_bg')]=='1' and s[K('pending')]=='' and s[K('service_turn')]=='5'
a,s=run(ON,store=s,extra={'GuildData':{'PlayerGuild':{'ShowSignIn':1}}});assert codes(a)==[35733],a
_,s=run(ON,rv=rv(35734),store=s)
s[K('service_turn')]='5'
a,s=run(ON,store=s,extra={'GuildData':{'PlayerGuild':{'ShowSignIn':0}}});assert codes(a)==[35763],a
# Unjoined cache remains waiting; no repeated basic query before its deadline.
s=S(service_turn=5);s['egskip80_guild_base_due']='0';_,s=run(ON,store=s);_,s=run(ON,rv=rv(35702),store=s,reply={'PlayerGuild':None})
s[K('service_turn')]='5';assert not run(ON,store=s,now=N+1)[0]
# UI methods removed only from owned body; native manual path remains intact.
x,b,_,_=method(rv(35702));calls=lambda lo,hi:[getattr(i.operand,'value',0) for i in b.instructions if lo<=i.offset<hi and i.opcode.name in ('call','callvirt')]
original=calls(b.header_size+x['original_start'],b.header_size+x['changed_start']);quiet=calls(b.header_size+x['changed_start'],10**9)
assert 0x2b0002bb in original and 0x2b0002bc in original
assert 0x2b0002bb not in quiet and 0x2b0002bc not in quiet and 0x06005f15 in quiet
print('Handoff80 PASS: shipped79 179-second stall reproduced; immediate cat->town/forge->mine handoff; pending isolation; stale cat reward backoff; background guild initialization->sign->bargain and UI ownership')
