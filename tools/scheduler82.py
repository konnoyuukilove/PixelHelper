# Exhaust finite native batches. Mutations have ownership and fresh-state checks.
EXTRA16_ACK[32014]='task_box82';FAMILY47['task_box82']=('task_data',4);MUT30['task_box82']='tasks'

def claim_key82(kind,ident):return join28(s14('claim_due82'),s14(kind),s14('diag28_sep'),str28(ident))
def claim_guard82(a,kind,ident,skip):
 q='claim82_'+str(len(a.code));key=claim_key82(kind,ident)
 a.add(key+op(0x28,0x06004ec0)+b'\x25'+op(0x28,0x0a000290));a.jump(0x3a,q+'_empty')
 a.add(op(0x28,0x0a00017f)+now14());a.jump(0x3d,skip);a.jump(0x38,q+'_ready')
 a.mark(q+'_empty');a.add(b'\x26');a.mark(q+'_ready');a.add(key+str28(now14()+i16(60)+b'\x58','Int32')+op(0x28,0x06004ec1))
def task_boxes82(a):
 it=loop16(a,T16+op(0x7b,0x4003fe8),fl16(0x4003fe8),'taskbox82','taskbox82_done')
 a.add(it);a.jump(0x39,'taskbox82_next');a.add(it+op(0x6f,0x06000b50)+b'\x17');a.jump(0x40,'taskbox82_next')
 ident=b'\x06\x17\x58' # Native BoxId-1 indexing in32014.
 claim_guard82(a,'task_box82',ident,'taskbox82_next');req16(a,'task_box82',msg16(0x06000bac,(0x06000bab,ident)),2,ident)
 a.mark('taskbox82_next');next16(a,'taskbox82');a.mark('taskbox82_done')
_tasks_end82=tasks_end30
def tasks_end30(a):
 _tasks_end82(a);q='task_wait82_'+str(len(a.code));num14(a,'waiting30_tasks');a.jump(0x39,q);save14(a,'retry30_tasks',now14()+i16(60)+b'\x58');a.mark(q)
_complete82=complete30
def complete30(a,feature):
 if feature=='friend':wait30(a,'friend',300) # Friends can send again in the day.
 else:_complete82(a,feature)

def forge_signature82(a):
 cfg=op(0x72,tok_at(0x4ecc4,0xc))+SM19+op(0x7b,0x4003fba)+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+b'\x17'+op(0x28,0x2b000202)
 a.add(s14('forge_current82')+str28(SM19+op(0x7b,0x4003fba))+op(0x28,0x06004ec1));a.add(b'\x16\x0a');q='forge_sig82_'+str(len(a.code));a.mark(q)
 a.add(b'\x06'+cfg+op(0x7b,0x04000129)+b'\x8e\x69');a.jump(0x3c,q+'_done')
 a.add(s14('forge_current82'));get14(a,'forge_current82');a.add(s14('diag28_sep')+op(0x28,0x0a0001cf)+str28(cfg+op(0x7b,0x04000129)+b'\x06\x95'+op(0x28,0x06004e35),'Int64')+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))
 a.add(b'\x06\x17\x58\x0a');a.jump(0x38,q);a.mark(q+'_done')
_req19_82=req19
def req19(a,kind,action,nextphase):
 if kind=='forge':
  forge_signature82(a);q='forge_guard82_'+str(len(a.code));get14(a,'forge_sig82');get14(a,'forge_current82');a.add(op(0x28,0x0a000085));a.jump(0x39,q)
  elapsed14(a,'forge_at82',60,q+'_wait');a.jump(0x38,q);a.mark(q+'_wait');stage19(a,6);serial_finish_family47(a,'forge_data');a.jump(0x38,'extra_done')
  a.mark(q);a.add(s14('forge_sig82'));get14(a,'forge_current82');a.add(op(0x28,0x06004ec1));save14(a,'forge_at82',now14())
 _req19_82(a,kind,action,nextphase)
_req14_82=request14
def request14(a,kind,action):
 if kind=='friend':
  q='friend_guard82_'+str(len(a.code));elapsed14(a,'friend_at82',2,q+'_wait');save14(a,'friend_at82',now14());a.jump(0x38,q)
  a.mark(q+'_wait');wait30(a,'friend',60);serial_finish_family47(a,'friend_data');a.jump(0x38,'end');a.mark(q)
 _req14_82(a,kind,action)

def friend_receives82(a,base):
 a.add(b'\x16\x0a');a.mark('friend_receive_loop82');a.add(base+op(0x6f,FRIEND_COUNT)+b'\x06');a.jump(0x3e,'friend_receive_done82')
 it=base+b'\x06'+op(0x6f,FRIEND_ITEM);a.add(it);a.jump(0x39,'friend_receive_next82');a.add(it+op(0x6f,0x06002456)+b'\x18');a.jump(0x40,'friend_receive_next82')
 ident=it+op(0x6f,0x06002446);claim_guard82(a,'friend_receive82',ident,'friend_receive_next82');save64_19(a,'friend_target82',ident);request14(a,'friend_receive82',msg16(0x06002529,(0x06002528,ident)))
 a.mark('friend_receive_next82');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,'friend_receive_loop82');a.mark('friend_receive_done82')
DAILY14_ACKS[handler14('35535')]='friend_receive82';FAMILY47['friend_receive82']=('friend_data',-1)
_ack14_82=ack14
def ack14(kind):
 if kind!='friend_receive82':return _ack14_82(kind)
 a=IL();eq14(a,'pending',kind,'match82');a.jump(0x38,'end82');a.mark('match82');a.add(b'\x04'+op(0x6f,0x0600252a)+read64_19('friend_target82'));a.jump(0x40,'end82')
 save14(a,'friend_check',b'\x16');set14(a,'pending','empty');note14(a,'ready');a.mark('end82');return a.finish()
PROGRESS82={handler14(str(n)) for n in [32015,35533]}
def progress82(rv):
 a=IL()
 if rv==handler14('32015'):
  for getter in [0x06000bbf,0x06000bc1,0x06000bc3]:a.add(b'\x04'+op(0x6f,getter));a.jump(0x3a,'wake82')
  a.jump(0x38,'end82');a.mark('wake82');save14(a,'done30_tasks',b'\x16');save14(a,'retry30_tasks',b'\x16')
 elif rv in [handler14('35533'),handler14('35535')]:
  get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'end82');save14(a,'done30_friend',b'\x16');save14(a,'retry30_friend',b'\x16');save14(a,'friend_check',b'\x16')
 a.mark('end82');return a.finish()
for rv82 in PROGRESS82:
 if not any(x[0]==rv82 for x in methods):methods.append((rv82,0,code(rv82),0))

# Consume finite owned summon materials, then use the existing quoted daily
# diamond allowance. Never treat token pulls as diamond-quota progress.
_durable82=durable30
def durable30(key):return key in ['phantom_token_due82','migration82'] or _durable82(key)
_snapshot82=phantom_snapshot31
def phantom_snapshot31(a,opcode):
 _snapshot82(a,opcode);q='token_quote82_'+str(len(a.code))
 for label in ['single','ten']:
  n=q+label;num14(a,'phantom_'+label+'_id31');a.add(i16(1001));a.jump(0x3b,n);num14(a,'phantom_'+label+'_id31');a.add(b'\x16');a.jump(0x3e,n)
  save14(a,'phantom_token_due82',b'\x16');a.mark(n)
_phantom82=phantom31
def phantom31(a):
 q='token82_'+str(len(a.code));a.add(now14());num14(a,'retry30_phantom_free');a.jump(0x3f,q+'_old');manual_busy18(a,['AnimalSummonWindow'],q+'_done')
 a.add(now14());num14(a,'phantom_token_due82');a.jump(0x3f,q+'_old');num14(a,'phantom_phase31');a.jump(0x39,q+'_query');fresh17(a,'phantom_ready31',180,q+'_query')
 for quantity,label in [(10,'ten'),(1,'single')]:
  n=q+'_'+label;num14(a,'phantom_'+label+'_id31');a.add(i16(1001));a.jump(0x3b,n);num14(a,'phantom_'+label+'_id31');a.add(b'\x16');a.jump(0x3e,n)
  num14(a,'phantom_'+label+'_price31');a.add(b'\x16');a.jump(0x3e,n);num14(a,'phantom_'+label+'_id31');a.add(op(0x28,0x06004e35));num14(a,'phantom_'+label+'_price31');a.add(b'\x6a');a.jump(0x44,n)
  elapsed14(a,'phantom_last_draw31',1,q+'_done');save14(a,'phantom_token_id82',read17('phantom_'+label+'_id31'));save14(a,'phantom_token_before82',read17('phantom_'+label+'_id31')+op(0x28,0x06004e35)+b'\x69')
  save14(a,'phantom_token_due82',now14()+i16(60)+b'\x58');phantom_send31(a,quantity,2);a.mark(n)
 num14(a,'reset30');a.add(now14());a.jump(0x3e,q+'_short_wait');save14(a,'phantom_token_due82',read17('reset30'));a.jump(0x38,q+'_old')
 a.mark(q+'_short_wait');save14(a,'phantom_token_due82',now14()+i16(300)+b'\x58');a.jump(0x38,q+'_old')
 a.mark(q+'_query');save14(a,'phantom_phase31',b'\x17');req16(a,'phantom_data31',send14(0x060028f1),0)
 a.mark(q+'_old');_phantom82(a);a.mark(q+'_done')
_phantom_ack82=phantom_ack31
def phantom_ack31(rv):
 if rv!=handler14('36104'):return _phantom_ack82(rv)
 a=IL();eq14(a,'pending','phantom_draw31','match82');a.jump(0x38,'old82');a.mark('match82');num14(a,'phantom_paid31');a.add(b'\x18');a.jump(0x40,'old82')
 phantom_snapshot31(a,36104);save14(a,'phantom_phase31',b'\x16');save14(a,'service_turn',i16(6))
 # Snapshot can reveal token quote, but ambiguous/missing rewards must back off.
 save14(a,'phantom_token_due82',now14()+i16(60)+b'\x58')
 a.add(b'\x04'+op(0x6f,0x0600291b));a.jump(0x39,'token_done82');a.add(b'\x04'+op(0x6f,0x0600291b)+op(0x6f,gl16(0x0600291b)[0]));a.jump(0x39,'token_done82')
 num14(a,'phantom_token_id82');a.add(op(0x28,0x06004e35)+b'\x69');num14(a,'phantom_token_before82');a.jump(0x43,'token_done82');save14(a,'phantom_token_due82',b'\x16')
 a.mark('token_done82');set14(a,'pending','empty');note14(a,'ready');a.jump(0x38,'done82');a.mark('old82');a.add(_phantom_ack82(rv));a.mark('done82');return a.finish()

# Existing0.81 completion flags can hide the very rewards repaired in82.
# Invalidate only affected families once per role. Ad ledgers/routes/settings stay.
_wake82=wake30
def wake30(a):
 q='migrate82_'+str(len(a.code));num14(a,'migration82');a.add(b'\x17');a.jump(0x3b,q+'_done')
 for key in ['pending','dispatch32_pending','park27_pending']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_done')
 for key in ['done30_tasks','retry30_tasks','done30_friend','retry30_friend','done30_catalog','retry30_catalog','friend_check','cycle_at','activity_due25','mine_due27','mine_retry_at']:
  save14(a,key,b'\x16')
 save14(a,'migration82',b'\x17');a.mark(q+'_done');_wake82(a)
