# Scoped request recovery; never resubmit an unconfirmed mutation merely on timeout.
SUM102={'summon_count','summon_attempt','summon_day','summon_uncertain102','summon_before_type102','summon_before_ticket102'}
BUD102={'budget_day102','budget_used102','budget_calls102'}
_durable102=durable30
def durable30(key):return key in SUM102|BUD102 or _durable102(key)
_get102=get14
def get14(a,key):
 if key not in SUM102:return _get102(a,key)
 q='migrate102_'+str(len(a.code));a.add(pref_path30(s14(key))+s14('empty')+op(0x28,PREF_GET30)+b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q)
 a.add(b'\x26');_get_memory30(a,key);a.mark(q)

def diag102(a,label,*values):
 parts=[s14(label)]
 for value in values:parts.extend([s14('treasure_sep'),value])
 details28(a,'why_daily30',join28(*parts),True)

_checked102=checked_end30
def checked_end30(a,feature):
 if feature not in ['tasks','pass']:return _checked102(a,feature)
 q='idle102_'+feature+'_'+str(len(a.code))
 num14(a,'waiting30_'+feature);a.jump(0x3a,q+'_ready')
 save14(a,'retry30_'+feature,now14()+i16(300)+b'\x58');release30(a,feature)
 diag102(a,'rewards_idle102',s14('label30_'+feature));a.jump(0x38,q+'_done')
 a.mark(q+'_ready');wait30(a,feature,60);diag102(a,'rewards_ready102',s14('label30_'+feature));a.mark(q+'_done')

_retry102=retry_cadence29
def retry_cadence29(a):
 _retry102(a)
 q='pass_timeout102_'+str(len(a.code));eq14(a,'last_action','pass_open_status',q);a.jump(0x38,q+'_done');a.mark(q)
 for index,typ in enumerate([0,101,103,104]):
  nxt=q+'_'+str(index);num14(a,'expect_group');a.add(i16(typ));a.jump(0x40,nxt)
  inc14(a,'pass_fail102_'+str(index));save14(a,'pass_delay102',i16(60))
  for failures,delay in [(2,300),(3,900),(4,1800)]:
   skip=nxt+'_delay_'+str(failures);num14(a,'pass_fail102_'+str(index));a.add(i16(failures));a.jump(0x3f,skip);save14(a,'pass_delay102',i16(delay));a.mark(skip)
  save14(a,'pass_due102_'+str(index),now14()+read17('pass_delay102')+b'\x58')
  diag102(a,'pass_timeout102',str28(i16(typ),'Int32'),str28(read17('pass_delay102'),'Int32'))
  a.mark(nxt)
 save14(a,'waiting30_pass',b'\x17');inc14(a,'category');phase16(a,6)
 save14(a,'retry30_pass',b'\x16');save14(a,'cool58_pass_open',b'\x16');a.mark(q+'_done')

_ack16_102=ack16
def ack16(kind):
 if kind!='pass_open':return _ack16_102(kind)
 a=IL();q='pass_ack102';eq14(a,'pending',kind,q);a.jump(0x38,q+'_done');a.mark(q)
 diag102(a,'pass_ack102',str28(b'\x04'+op(0x6f,0x06002d68)),str28(read17('expect_group'),'Int32'))
 for index,typ in enumerate([0,101,103,104]):
  nxt=q+'_'+str(index);a.add(b'\x04'+op(0x6f,0x06002d68)+i16(typ));a.jump(0x40,nxt)
  num14(a,'expect_group');a.add(i16(typ));a.jump(0x40,nxt)
  save14(a,'pass_fail102_'+str(index),b'\x16');save14(a,'pass_due102_'+str(index),b'\x16');a.mark(nxt)
 a.mark(q+'_done');return a.finish()+_ack16_102(kind)

_observe18_102=observe18
def observe18(opcode):
 c=_observe18_102(opcode)
 if opcode!=33502:return c
 a=IL();q='summon_verify102';num14(a,'summon_uncertain102');a.jump(0x39,q+'_done')
 a.add(b'\x04'+op(0x6f,0x0600105f));num14(a,'summon_before_type102');a.jump(0x40,q+'_confirmed')
 a.add(i16(40011)+op(0x28,0x06004e35)+b'\x69');num14(a,'summon_before_ticket102');a.jump(0x3f,q+'_confirmed')
 diag102(a,'summon_uncertain_text102');a.jump(0x38,q+'_done')
 a.mark(q+'_confirmed');num14(a,'summon_count');num14(a,'summon_attempt');a.jump(0x3c,q+'_clear')
 inc14(a,'summon_count');a.mark(q+'_clear');save14(a,'summon_uncertain102',b'\x16');diag102(a,'summon_confirmed102')
 a.mark(q+'_done');return c+a.finish()

_request18_102=request18
def request18(a,kind,action,n,id=b'\x16'):
 if kind=='summon_daily':
  q='summon_guard102_'+str(len(a.code));num14(a,'summon_uncertain102');a.jump(0x39,q)
  advance18(a,16);wait30(a,'summon',60);serial_finish_family47(a,'summon_data');diag102(a,'summon_uncertain_text102');a.jump(0x38,'adv_done');a.mark(q)
 _request18_102(a,kind,action,n,id)

def budget_day102(a):
 q='budget_day102_'+str(len(a.code));num14(a,'budget_day102');num14(a,'day');a.jump(0x3b,q)
 save14(a,'budget_day102',read17('day'));save14(a,'budget_used102',b'\x16');save14(a,'budget_calls102',b'\x16');a.mark(q)

def dispatch_price102(kind):
 cfg=b'\x17'+op(0x8c,0x0100014a)+op(0x28,0x2b00049c)
 if kind=='dispatch_refresh':return cfg+op(0x7b,0x040002ea)
 task=DINFO23+op(0x6f,0x060027fe)+b'\x06'+op(0x6f,LDT23[1])
 return task+op(0x6f,0x060027ed)+b'\x76\x6b'+cfg+op(0x7b,0x040002e8)+b'\x6b\x5b'+cfg+op(0x7b,0x040002e9)+b'\x6b\x58\x6c'+op(0x28,0x0a0006d8)+b'\x69'

_req16_102=req16
def req16(a,kind,action,recover,id=b'\x16',group=b'\x16',subtype=b'\x16'):
 serial_guard47(a,kind)
 if kind=='pass_open':
  q='pass_guard102_'+str(len(a.code))
  for index in range(4):
   nxt=q+'_'+str(index);num14(a,'category');a.add(i16(index));a.jump(0x40,nxt)
   a.add(now14());num14(a,'pass_due102_'+str(index));a.jump(0x3c,nxt)
   save14(a,'waiting30_pass',b'\x17');inc14(a,'category');phase16(a,6);a.jump(0x38,'end');a.mark(nxt)
  diag102(a,'pass_send102',str28(group,'Int32'))
 if kind in ['dispatch_refresh','dispatch_speed']:
  budget_day102(a);save14(a,'dispatch_price102',dispatch_price102(kind))
  q='budget_guard102_'+str(len(a.code));save14(a,'budget_limit102',b'\x16')
  a.add(s14('dispatch_budget_path102')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_allow')
  save14(a,'budget_limit102',s14('dispatch_budget_path102')+op(0x28,0x0a0000d9)+op(0x28,0x0a00017f))
  num14(a,'budget_limit102');a.add(b'\x16');a.jump(0x3e,q+'_allow')
  num14(a,'dispatch_price102');num14(a,'budget_limit102');num14(a,'budget_used102');a.add(b'\x59');a.jump(0x3e,q+'_allow')
  elapsed14(a,'budget_log102',60,q+'_skip');save14(a,'budget_log102',now14());diag102(a,'budget_stop102',str28(read17('budget_used102'),'Int32'),str28(read17('budget_limit102'),'Int32'))
  a.mark(q+'_skip');a.jump(0x38,'dispatch23_task1_next' if kind=='dispatch_speed' else 'dispatch23_done');a.mark(q+'_allow')
 _req16_102(a,kind,action,recover,id,group,subtype)

_request30_102=request30
def request30(a,kind):
 _request30_102(a,kind)
 if kind=='summon_daily':
  inc14(a,'summon_attempt');save14(a,'summon_uncertain102',b'\x17')
  save14(a,'summon_before_type102',U18+op(0x6f,0x060062ff));save14(a,'summon_before_ticket102',i16(40011)+op(0x28,0x06004e35)+b'\x69')
 if kind in ['dispatch_refresh','dispatch_speed']:
  save14(a,'budget_used102',read17('budget_used102')+read17('dispatch_price102')+b'\x58');inc14(a,'budget_calls102')
  diag102(a,'budget_cost102',str28(read17('dispatch_price102'),'Int32'),str28(read17('budget_used102'),'Int32'),str28(read17('budget_calls102'),'Int32'))
