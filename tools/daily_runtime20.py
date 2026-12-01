# Continuous mature-time work, native bulk farm operations and independent audit output.
ACK20={38485:'farm_change',38486:'farm_change',34802:'coin20_data',34804:'coin20_claim'}
ACK20_RVAS={handler14(str(k)) for k in ACK20}
CO20=inst16('ExchangeCoinData');LC20=gl16(0x06005dd9)
def initialize20(a):
 num14(a,'init20');a.jump(0x3a,'init20_done');save14(a,'init20',b'\x17');save14(a,'phase',b'\x16');save14(a,'category',b'\x16');save14(a,'pass_index',b'\x16');save14(a,'farm20_at',b'\x16');save14(a,'farm20_due',b'\x16');save14(a,'farm20_due_id',b'\x16');save14(a,'coin20_at',b'\x16');save14(a,'coin20_phase',b'\x16');a.mark('init20_done')
def record20(a,key,label):
 key='log_req';cap_log23(a);a.add(s14(key));get14(a,key);a.add(now14()+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+s14(label)+op(0x28,0x0a0001cf));get14(a,'last_action');a.add(op(0x28,0x0a0001cf)+s14('newline')+op(0x28,0x0a0001cf)+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))
def flush20():
 a=IL();trace_work52(a)
 num14(a,'log_count');a.add(i16(5000));a.jump(0x3f,'append');a.add(s14('log_path')+op(0x28,0x0a0000e1));a.jump(0x39,'truncate');a.add(s14('log_path')+s14('log_prev')+b'\x17'+op(0x28,copy20_token));a.mark('truncate');a.add(s14('log_path')+s14('empty')+op(0x28,write_token));save14(a,'log_count',b'\x16');a.mark('append')
 for key in ['log_ack','log_req','log_error']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x3a,key+'_done');a.add(s14('log_path'));get14(a,key);a.add(op(0x28,append20_token));set14(a,key,'empty');save14(a,'log_pending',b'\x16');inc14(a,'log_count');a.mark(key+'_done')
 a.mark('done');return a.finish()
def observe20(rv):
 a=IL();num14(a,'reply_candidate');a.jump(0x39,'done')
 if rv==handler14('38402'):
  save14(a,'farm20_at',now14());save14(a,'farm20_due',b'\x16');save14(a,'farm20_due_id',b'\x16')
 if rv in {handler14(str(v)) for v in [38404,38485,38486]}:
  save14(a,'farm20_at',b'\x16');save14(a,'farm20_due',b'\x16');save14(a,'farm20_due_id',b'\x16');save14(a,'farm_ready',b'\x16')
 a.mark('done');return a.finish()
def ack20(kind):
 a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 if kind=='coin20_claim':a.add(b'\x04'+op(0x6f,0x0600223a));num14(a,'expect_id');a.jump(0x40,'done');save14(a,'coin20_phase',b'\x16');save14(a,'coin20_at',b'\x16')
 elif kind=='coin20_data':
  save14(a,'coin20_phase',b'\x17');save14(a,'coin20_at',now14());save14(a,'coin_due26',b'\x16');a.add(b'\x04'+op(0x6f,0x0600222a)+b'\x69\x16');a.jump(0x3e,'coin_due_done26');save14(a,'coin_due26',now14()+b'\x04'+op(0x6f,0x0600222a)+b'\x69\x58');a.mark('coin_due_done26')
 set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()
def farm20(a):
 manual_busy18(a,['FarmCropWindow','FarmFertilizerWindow'],'farm20_done')
 num14(a,'farm20_due');a.add(now14());a.jump(0x43,'farm20_due');a.jump(0x38,'farm20_done')
 a.mark('farm20_due');num14(a,'farm20_due_id');a.jump(0x39,'farm20_snapshot');save14(a,'farm20_due',b'\x16');req16(a,'farm_change',msg16(0x0600354d,(0x0600354c,read17('farm20_due_id'))),0)
 a.mark('farm20_snapshot');num14(a,'farm20_at');a.jump(0x39,'farm20_query');elapsed14(a,'farm20_at',30,'farm20_scan');a.jump(0x38,'farm20_query')
 a.mark('farm20_scan');farm=F17+op(0x7b,0x4003b63);a.add(farm);a.jump(0x39,'farm20_idle');a.add(farm+op(0x6f,0x06005de6));a.jump(0x39,'farm20_idle');base=farm+op(0x7b,0x4003b59)
 # Whole-field native operations; each successful update is followed by a fresh snapshot.
 for state,ctor,label in [(4,0x06003596,'pick20'),(6,0x06003599,'harvest20')]:
  it=loop16(a,base,LF17,label,label+'_done');a.add(it);a.jump(0x39,label+'_next');a.add(it+op(0x6f,0x0600351f)+i16(state));a.jump(0x40,label+'_next');fert_clear_ready67(a,base,state);req16(a,'farm_change',send14(ctor),0);a.mark(label+'_next');next16(a,label);a.mark(label+'_done')
 it=loop16(a,base,LF17,'idle20','timer20');a.add(it);a.jump(0x39,'idle20_next');a.add(it+op(0x6f,0x0600351f)+b'\x17');a.jump(0x40,'idle20_next');fert_clear_ready67(a,base,1);seed=loop16(a,FC17+op(0x6f,0x06004fe6),LSEED17,'sow20','timer20',1);a.add(seed);a.jump(0x39,'sow20_next');sid=seed+op(0x6f,0x060003e4);a.add(sid+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,'sow20_next');req16(a,'farm_change',msg16(0x0600358e,(0x0600358d,sid)),0);a.mark('sow20_next');next16(a,'sow20',1);a.mark('idle20_next');next16(a,'idle20')
 a.mark('timer20');save14(a,'farm20_due',now14()+i16(600)+b'\x58');save14(a,'farm20_due_id',b'\x16');it=loop16(a,base,LF17,'timers20','farm20_done');a.add(it);a.jump(0x39,'timers20_next');a.add(it+op(0x6f,0x06003523)+b'\x69');a.jump(0x39,'timers20_next');due=now14()+it+op(0x6f,0x06003523)+b'\x69\x58';a.add(due);num14(a,'farm20_due');a.jump(0x3c,'timers20_next');save14(a,'farm20_due',due);save14(a,'farm20_due_id',it+op(0x6f,0x0600351d));a.mark('timers20_next');next16(a,'timers20')
 a.mark('farm20_idle');save14(a,'farm20_due',now14()+i16(600)+b'\x58');a.jump(0x38,'farm20_done');a.mark('farm20_query');req16(a,'farm_data',send14(0x06003502),0);a.mark('farm20_done')
def coins20(a):
 num14(a,'coin_due26');a.jump(0x39,'coin_normal26');a.add(now14());num14(a,'coin_due26');a.jump(0x3c,'coins_query26');a.mark('coin_normal26')
 num14(a,'coin20_phase');a.jump(0x3a,'coins20_claim');num14(a,'coin20_at');a.jump(0x39,'coins_query26');num14(a,'coin_due26');a.jump(0x39,'coin_fallback30');a.add(now14());num14(a,'coin_due26');a.jump(0x3f,'coins20_claim');a.mark('coin_fallback30');elapsed14(a,'coin20_at',300,'coins20_done');a.mark('coins_query26');save14(a,'coin_due26',b'\x16');save14(a,'coin20_phase',b'\x16');save14(a,'coin20_at',now14());req16(a,'coin20_data',msg16(0x0600221a,(0x06002219,b'\x16')),0)
 a.mark('coins20_claim');it=loop16(a,CO20+op(0x6f,0x06005dd9),LC20,'coins20','coins20_finish');a.add(it);a.jump(0x39,'coins20_next');a.add(it+op(0x6f,0x06002223));a.jump(0x39,'coins20_next');a.add(it+op(0x6f,0x06002221));a.jump(0x39,'coins20_price_ok')
 exists(a,8388608);a.jump(0x39,'coins20_next')
 a.add(i16(1001)+op(0x28,0x06004e35)+it+op(0x6f,0x06002221)+b'\x6a');a.jump(0x44,'coins20_next')
 a.mark('coins20_price_ok')
 a.add(it+op(0x6f,0x0600221f)+b'\x17');a.jump(0x40,'coins20_send');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'coins20_next');a.mark('coins20_send');ident=it+op(0x6f,0x0600221b);req16(a,'coin20_claim',msg16(0x06002233,(0x06002232,ident)),0,ident);a.mark('coins20_next');next16(a,'coins20');a.mark('coins20_finish');save14(a,'coin20_phase',b'\x16');save14(a,'coin20_at',now14());a.mark('coins20_done')
def live_pass20(a):
 get14(a,'active30');a.add(op(0x28,0x0a000290));a.jump(0x3a,'live_no_batch30');eq14(a,'active30','pass','live_no_batch30');a.jump(0x38,'live20_done');a.mark('live_no_batch30');a.add(op(0x28,0x06004edd)+op(0x75,type18('PassWindow')));a.jump(0x39,'live20_done');info=info16();a.add(info);a.jump(0x39,'live20_done');ident=info+op(0x6f,0x06002d31)
 g=loop16(a,info+op(0x6f,0x06002d47),LGR16,'live20_groups','live20_rewards');a.add(g);a.jump(0x39,'live20_group_next');t=loop16(a,g+op(0x6f,0x06002d1d),LPT16,'live20_tasks','live20_group_next',1);a.add(t);a.jump(0x39,'live20_task_next');a.add(t+op(0x6f,0x06002d12));a.jump(0x3a,'live20_task_next');tid=t+op(0x6f,0x06002d10);gt=g+op(0x6f,0x06002d1b);req16(a,'pass_task',msg16(0x06002dc9,(0x06002dc4,ident),(0x06002dc6,tid),(0x06002dc8,gt)),7,tid,ident,gt);a.mark('live20_task_next');next16(a,'live20_tasks',1);a.mark('live20_group_next');next16(a,'live20_groups');a.mark('live20_rewards');reward16(a,False,'pass_reward',7,label='live20_reward');a.mark('live20_done')
