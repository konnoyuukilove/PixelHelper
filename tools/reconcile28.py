# Reconcile server snapshots instead of list length or local daily counters.
def join28(*parts):return parts[0]+b''.join(p+op(0x28,0x0a0001cf) for p in parts[1:])
def str28(code,name='UInt32'):
 token=0x01000001+next(j for j,t in enumerate(p.net.mdtables.TypeRef.rows) if str(t.TypeName)==name)
 return code+op(0x8c,token)+op(0x6f,0x0a0000ec)
def getter28(base,method):
 sig=p.net.mdtables.MethodDef.rows[(method&0xffffff)-1].Signature.value;assert sig[:2]==b'\x20\x00',hex(method)
 names={2:'Boolean',8:'Int32',9:'UInt32',10:'Int64',11:'UInt64'}
 return str28(base+op(0x6f,method),names[sig[2]])
def details28(a,key,value,append=False):
 a.add(s14(key)+value+op(0x28,0x06004ec1))
 if append:
  cap_log23(a);a.add(s14('log_req'));get14(a,'log_req');a.add(join28(str28(now14(),'Int32'),s14('diag28_sep'),s14(key)+op(0x28,0x06004ec0),s14('newline'))+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))
def count_mines28(a,opcode):
 base=b'\x04'+op(0x6f,0x06002f6b if opcode==37302 else 0x06002fdf);refs=gl16(0x06002f6b)
 save14(a,'mine_slots',b'\x16');a.add(base);a.jump(0x39,'mine_count_done28')
 for index in range(3):
  q='mine_count_next28_'+str(index);a.add(base+op(0x6f,refs[0])+i16(index));a.jump(0x3e,q)
  item=base+i16(index)+op(0x6f,refs[1]);a.add(item);a.jump(0x39,q);a.add(item+op(0x6f,0x06002f5a));a.jump(0x39,q);inc14(a,'mine_slots');a.mark(q)
 details28(a,'why_mine28',join28(s14('mine_probe28'),str28(i16(opcode),'Int32'),s14('diag28_mine_slots'),read17('mine_slots')+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec),s14('diag28_sep'),str28(base+op(0x6f,refs[0]),'Int32')),True)
 a.mark('mine_count_done28')
def god_audit28(a):
 details28(a,'why_god28',join28(s14('god_probe28'),str28(X18+op(0x7b,0x4004024)),s14('diag28_sep'),str28(X18+op(0x7b,0x400402f)),s14('diag28_sep'),str28(i16(40066)+op(0x28,0x06004e35),'UInt64'),s14('diag28_sep'),str28(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1),'Boolean')))
def activity_audit28(a,row):
 details28(a,'why_activity28',join28(s14('activity_probe28'),getter28(row,0x0600147e),s14('diag28_sep'),row+op(0x6f,0x06001480),s14('diag28_sep'),row+op(0x6f,0x06001488),s14('diag28_sep'),getter28(row,0x060014ae),s14('diag28_sep'),getter28(row,0x060014a4)),True)
def way_audit28(rv):
 if rv!=handler14('36902'):return b''
 a=IL();exists(a,262144);a.jump(0x39,'done');details28(a,'why_way28',s14('way_probe28'))
 for getter,fields,limit in [(0x06002dfd,None,5),(0x06002dff,[0x06002df0,0x06002df2,0x06002df4,0x06002df8],3)]:
  base=b'\x04'+op(0x6f,getter);refs=gl16(getter);q='way28_'+str(getter);a.add(base);a.jump(0x39,q+'done')
  for index in range(limit):
   nxt=q+str(index);a.add(base+op(0x6f,refs[0])+i16(index));a.jump(0x3e,nxt)
   it=base+i16(index)+op(0x6f,refs[1])
   if fields:
    a.add(it);a.jump(0x39,nxt);values=[getter28(it,m) for m in fields]
   else:values=[str28(it)]
   for val in values:details28(a,'why_way28',join28(s14('why_way28')+op(0x28,0x06004ec0),s14('diag28_sep'),val))
   a.mark(nxt)
  a.mark(q+'done')
 details28(a,'why_way28',s14('why_way28')+op(0x28,0x06004ec0),True);a.mark('done');return a.finish()
def decisions28():
 a=IL();exists(a,262144);a.jump(0x39,'done');elapsed14(a,'diag28_at',5,'done')
 parts=[s14('diag28_time'),str28(now14(),'Int32'),s14('newline')]
 for label,key in [('trial_state89','trial_state89'),('red_count83','red_count83'),('red_cfg83','red_cfg83'),('pending','pending'),('sent','sent'),('park_sent','park27_sent'),('mine_retry','mine_retry_at'),('mine_due','mine_due27'),('park','park27_pending'),('phase','phase'),('adventure','adventure_phase'),('worker','extra_phase'),('mine_slots','mine_slots'),('mine_ui43','mine_ui43'),('mine_offset','mine_offset'),('god','why_god28'),('mine','why_mine28'),('rpc42','rpc_state42'),('rpc_detail42','rpc_info42'),('activity','why_activity28'),('way','why_way28'),('daily','why_daily30'),('batch','active30'),('manor_phase','worker_phase'),('service_turn','service_turn'),('farm','why_farm46'),('shop','why_shop45'),('last_error','last_error46'),('dispatch_pending','dispatch32_pending'),('dispatch_sent','dispatch32_sent'),('serial_owner67','serial_family47'),('serial_since67','serial_started47'),('busy67','scheduler_busy52'),('fast67','fast_only'),('empty_checks67','sweep67'),('farm_due67','farm20_due'),('farm_scan67','farm_next58'),('cat_due67','cat_due27'),('dispatch_due67','dispatch_due30'),('adventure_due67','adventure_at'),('cycle_due67','cycle_at'),('guild_base_due80','guild_base_due80'),('guild_due80','guild_due27'),('ad_item81','ad_item68'),('ad_phase81','ad_phase68'),('ad_due81','ad_gap81'),('last_send67','last_send67'),('last_ack67','last_ack67')]+[('trial'+str(i)+'_due67','trial_due47_'+str(i)) for i in range(1,5)]:parts += [s14('diag28_'+label),s14(key)+op(0x28,0x06004ec0),s14('newline')]
 a.add(s14('diag28_path')+join28(*parts)+op(0x28,write_token));save14(a,'diag28_at',now14());a.mark('done');return a.finish()
def mine_manual28(a,done):
 manual_busy18(a,['MineCaveSocialWindow','MineCaveOccupyWindow','MineCaveSocialDetailWindow','EmbattleWindow','JJCEmbattleWindow'],done)
 q='mine_manual28_'+str(len(a.code));a.add(op(0x28,0x06004edd)+op(0x75,type18('MineCaveWindow')));a.jump(0x39,q)
 a.add(MC19+op(0x6f,0x060060f2)+op(0x28,0x0a0003f1)+op(0x7b,0x4003f46));a.jump(0x3b,q)
 num14(a,'mine_owner28');a.jump(0x39,done);a.add(now14());num14(a,'mine_owner28');a.add(b'\x59'+i16(300));a.jump(0x3c,done);a.mark(q)
# Manual navigation to a friend's home clears automatic home reconciliation ownership.
QUIET27.update({'mine_self':'mine_owner28','mine_snatch':'mine_owner28'})
rv=p.net.mdtables.MethodDef.rows[0x2f52-1].Rva;MANUAL27[rv]='mine_owner28'
if not any(x[0]==rv for x in methods):methods.append((rv,0,code(rv),0))

# v28: response identity is optional in the native resource-way protocol.
# A nonempty echoed identity list must match; an absent echo is accepted only
# for the one currently outstanding route lookup (never parked concurrently).
def route_match29(a,target,reject,accept):
 ids=b'\x04'+op(0x6f,0x06002dfd);refs=gl16(0x06002dfd)
 a.add(ids);a.jump(0x39,accept);a.add(ids+op(0x6f,refs[0]));a.jump(0x39,accept)
 a.add(ids+target+op(0x6f,0x0a00063f));a.jump(0x39,reject);a.jump(0x38,accept)
# interval, next state, state key. Only daily services are slowed. Time-driven
# coins/farm/mines/dispatch/dungeons/daily adventure keep their own deadlines.
CADENCE29={
 'month_data':(1800,2,'phase'),'task_data':(120,4,'phase'),
 'shop_data':(1800,6,'phase'),
 'common_list':(600,10,'phase'),'arena_data':(600,12,'phase'),
 'world_data':(1800,10,'adventure_phase'),'god_data':(1800,12,'adventure_phase'),
 'summon_data':(1800,16,'adventure_phase'),
 'tower_data':(1800,20,'adventure_phase'),
}
REARM29={
 'month':['month_data'],'task_daily':['task_data'],'task_week':['task_data'],'task_main':['task_data'],
 'shop_diamond':['shop_data'],'shop_gift':['shop_data'],'shop_special':['shop_data'],'shop_supply':['shop_data'],
 'pass_task':['pass_open'],'pass_reward':['pass_open'],'common_reward':['common_list'],'arena_reward':['arena_data'],
 'world_fight':['world_data'],'world_sweep':['world_data'],
 'god_fight':['god_data'],'god_rank':['god_data'],'access_claim':['god_data'],
 'summon_daily':['summon_data'],'tower_ad_claim26':['tower_data'],
}
def cadence29(a,kind):
 if kind not in CADENCE29:return
 seconds,n,key=CADENCE29[kind];q='cadence29_'+str(len(a.code));a.add(now14());num14(a,'poll29_'+kind);a.add(b'\x59'+i16(seconds));a.jump(0x3c,q)
 save14(a,key,i16(n));a.jump(0x38,'end');a.mark(q);save14(a,'poll29_'+kind,now14())
def rearm29(a):
 for kind,queries in REARM29.items():
  q='rearm29_'+str(len(a.code));eq14(a,'last_action',kind+'_status',q);a.jump(0x38,q+'_done');a.mark(q)
  for query in queries:save14(a,'poll29_'+query,b'\x16')
  a.mark(q+'_done')

def retry_cadence29(a):
 # A timeout is not a completed daily task: retry after one minute.
 for kind,(seconds,_,__) in CADENCE29.items():
  q='retry29_'+str(len(a.code));eq14(a,'last_action',kind+'_status',q);a.jump(0x38,q+'_done');a.mark(q);save14(a,'poll29_'+kind,now14()+i16(seconds-60)+b'\x59');a.mark(q+'_done')
