from check_daily import *
N=1728000000
x,b,ins,_=method(0x5cab3)
# Verify the branch that actually runs, not merely the reply_bg bookkeeping.
original=[i for i in b.instructions if b.header_size+x['original_start']<=i.offset<b.header_size+x['changed_start']]
quiet=[i for i in b.instructions if i.offset>=b.header_size+x['changed_start']]
tokens=lambda xs:[getattr(i.operand,'value',0) for i in xs]
assert 0x06004faf in tokens(original) and 0x06004faf not in tokens(quiet)
assert 0x4003af3 in tokens(original) and 0x4003af3 in tokens(quiet)
s=dict(BASE);s[K('dispatch32_pending')]='dispatch_data';s[K('pending')]='god_fight'
_,s=run(ON,rv=0x5cab3,store=s);assert s[K('reply_bg')]=='1' and s[K('pending')]=='god_fight'
s=dict(BASE);_,s=run(ON,rv=0x44ce7,store=s);_,s=run(ON,rv=0x5cab3,store=s);assert s[K('reply_bg')]=='0'
_,s=run(0,rv=0x5cab3,store=dict(BASE));assert s[K('reply_bg')]=='0'
# A started mine scan wins over a previously selected unrelated daily batch,
# but the 90s lease expires and preserves the normal shared-RPC lock.
friend={'PlayerBasicInfo':{'PlayerId':9000000009,'Locked':0},'TreasureType':1,'Occupied':0,'MineWarFreeEnabled':0}
s=dict(BASE)
for k,v in dict(service_turn=0,extra_phase=8,mine_ready=N,mine_slots=0,mine_scan_until36=N+90,active30='god',lane30=0,focus_until30=N+180).items():s[K(k)]=str(v)
a,s=run(ON,store=s,extra={'MineCaveData':{'FriendList':[friend]}})
assert not a and s[K('extra_phase')]=='9' and s[K('mine_target')]=='9000000009'
assert '9000000009' in s[K('log_req')] and '矿洞筛选' not in s[K('why_mine28')]
s=dict(BASE);s.update({K('service_turn'):'2',K('extra_phase'):'9',K('mine_detail_ready'):str(N),K('mine_target'):'9000000009'})
a,s=run(ON,store=s,extra={'MineCaveData':{'SnatcherBasicInfo':None,'ConsumeEnergy':10}},inventory={1039:9})
assert not a and '精力不足' in s[K('why_mine28')] and s[K('mine_scan_until36')]=='0'
print('V35 background dispatch: real quiet branch removes OpenDispatchWindow while retaining DataInfo; manual/off native opening and unrelated RPC retained. Started mine scan priority, Int64 per-friend audit and precise energy-stop record passed. Live mine availability remains unverified.')
