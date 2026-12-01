from check_daily import *
N=1728000000
D=N+86400
def S(phase=5,**kw):
 s=dict(BASE);s.update({K('service_turn'):'1',K('worker_at'):'0',K('worker_phase'):str(phase),K('town_ready'):str(N),K('town_type'):'4',K('reset30')+' ; 42':str(D)})
 for k,v in kw.items():s[K(k)]=str(v)
 return s
base={'Unlocked':1,'LeftBuyNum':1,'MaxBuyNum':1,'BuyId':88,'ItemInfo':{'Id':902},'Consume':{'Id':1002,'Num':20},'RefreshLeftSec':0}
def tick(s,item=None,now=N,refresh=0,inv=100,typ=4):
 for k in ['quick_check','friend_check','afk_check','farm20_at','coin20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+600)
 ex={'GuildData':{'ShopType':typ,'ShopItemList':[] if item is None else [item],'RefreshLeftSec':refresh}}
 return run(ON,store=s,now=now,extra=ex,inventory={1002:inv})
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
# Old all-day completion cannot silence the new refresh-aware shop scheduler.
s=S(4);s['egskip_daily30_done30_town4 ; 42']=str(D)
a,s=tick(s);assert codes(a)==[36401]
# Fresh empty/sold-out stock is checked again at the earliest native deadline.
for refresh,item,expected in [(N+100,None,N+100),(N+1000,None,N+1000),(0,None,N+3600),(N+200,dict(base,LeftBuyNum=0,RefreshLeftSec=N+25),N+25)]:
 a,s=tick(S(),item,refresh=refresh)
 assert not a and int(s[K('done30_town4')+' ; 42'])==expected,(a,s)
 s[K('worker_phase')]='4';s[K('service_turn')]='1';s[K('worker_at')]='0';a,_=tick(dict(s),item,now=expected-1,refresh=refresh);assert 36401 not in codes(a)
 s[K('worker_phase')]='4';s[K('service_turn')]='1';s[K('worker_at')]='0';a,s=tick(s,item,now=expected,refresh=refresh);assert 36401 in codes(a),(refresh,expected,a,{k:v for k,v in s.items() if any(x in k for x in ["town","pending","active30","worker","service_turn","retry30","quick_check"])})
# Missing, aged or wrong-shop snapshots are never completion evidence.
for changes,typ in [({'town_ready':0},4),({'town_ready':N-61},4),({'town_type':5},4),({},5)]:
 a,s=tick(S(**changes),typ=typ)
 assert not a and K('done30_town4')+' ; 42' in s and s[K('done30_town4')+' ; 42']=='0'
 assert s[K('worker_phase')]=='4' and int(s[K('retry30_town4')])==N+5
# Cost checks retain the authorized scope and show why a gold purchase waits.
a,s=tick(S(),base,inv=19);assert not a and int(s[K('retry30_town4')])==N+60
assert '余额不足' in s[K('log_req')] and '88' in s[K('log_req')]
a,s=tick(S(),base,inv=20);assert codes(a)==[36403] and a[0][1]['BuyNum']==1
assert '购买商品' in s[K('log_req')]
for item in [dict(base,Unlocked=0),dict(base,LeftBuyNum=0),dict(base,Consume={'Id':1001,'Num':1})]:
 assert 36403 not in codes(tick(S(),item)[0])
# The exact pictured page must never launch resource/animation callbacks on the
# auto path: these callbacks can outlive a closed page. Its native disposal and
# server handlers are retained by the patcher.
x,b,ins,_=method(0x162654);changed=[i for i in b.instructions if i.offset>=b.header_size+x['changed_start']]
refs=[i.operand.value for i in changed if i.opcode.name in ['call','callvirt','ldftn']]
assert 0x0600793c not in refs and 0x06004eee in refs and 0x0a0000ba in refs
assert not any(v in refs for v in [0x06004f00,0x06004f02,0x0600793e,0x0600793f])
gate=[i for i in b.instructions if b.header_size+x['before']<=i.offset<b.header_size+x['original_start']]
paths=[p.net.user_strings.get(i.operand.value&0xffffff).value for i in gate if i.opcode.name=='ldstr']
assert any(z.endswith('feature64') for z in paths) and not any(z.endswith('feature262144') for z in paths)
assert 0x162702 not in rows # native OnDispose restores background music
print('v43: pictured result closes on native deferred timer with no orphan animation; toggle gates and original disposal retained; old shop ledger migration, native shop/row refresh deadlines, stale/type mismatch, balance diagnostics, permitted currencies and purchase quantity passed. Local IL checks only.')
