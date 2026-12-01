# Release a finished family's lease BEFORE a different family can reach the
# serial guard's early return. Do not clear any in-flight RPC or daily ledger.
CURSOR80={'cat_data':('worker_phase',2,3),'town_data':('worker_phase',4,7),
 'farm19_data':('extra_phase',0,1),'farm_gifts':('extra_phase',2,3),'forge_data':('extra_phase',4,5),'mine_self':('extra_phase',6,10),
 'daily_data':('adventure_phase',0,7),'world_data':('adventure_phase',8,9),'god_data':('adventure_phase',10,11),
 'brave_data':('adventure_phase',12,13),'summon_data':('adventure_phase',14,15),'fertilizer_data':('adventure_phase',16,17),
 'tower_data':('adventure_phase',18,19),'mine_ad_data26':('adventure_phase',20,23)}
_wake80=wake30
def wake30(a):
 q='handoff80_'+str(len(a.code))
 for key in ['pending','dispatch32_pending','park27_pending']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_done')
 get14(a,'serial_family47');a.add(op(0x28,0x0a000290));a.jump(0x3a,q+'_done')
 for rep,(key,lo,hi) in CURSOR80.items():
  n=q+'_'+rep;eq14(a,'serial_family47',rep,n);a.jump(0x38,n+'_next');a.mark(n)
  num14(a,key);a.add(i16(lo));a.jump(0x3f,q+'_release')
  num14(a,key);a.add(i16(hi));a.jump(0x3d,q+'_release');a.jump(0x38,q+'_done');a.mark(n+'_next')
 a.jump(0x38,q+'_done');a.mark(q+'_release');serial_release47(a);a.mark(q+'_done');_wake80(a)

# One reward attempt per unchanged fresh cat state within 60 seconds. A real
# non-finished query invalidates the guard, allowing the next catch normally.
def cat_signature80():
 return join28(str28(CAT17+op(0x7b,0x4003a36),'Int32'),s14('diag28_sep'),str28(CAT17+op(0x7b,0x4003a38),'Int32'),s14('diag28_sep'),str28(CAT17+op(0x7b,0x4003a3c),'Int32'))
_request17_80=request17
def request17(a,kind,action,nextphase):
 if kind=='cat_reward':
  serial_guard47(a,kind)
  q='cat_claim80_'+str(len(a.code));get14(a,'cat_claim_sig80');a.add(cat_signature80()+op(0x28,0x0a000085));a.jump(0x39,q)
  elapsed14(a,'cat_claim_at80',60,q+'_wait');a.jump(0x38,q)
  a.mark(q+'_wait');save14(a,'cat_due27',now14()+i16(60)+b'\x58');stage17(a,4);serial_finish_family47(a,'cat_data');details28(a,'why_daily30',s14('cat_wait80'),True);a.jump(0x38,'worker_done')
  a.mark(q);a.add(s14('cat_claim_sig80')+cat_signature80()+op(0x28,0x06004ec1));save14(a,'cat_claim_at80',now14())
 _request17_80(a,kind,action,nextphase)
_observe17_80=observe17
def observe17(opcode):
 c=_observe17_80(opcode)
 if opcode!=39002:return c
 a=IL();a.add(b'\x04'+op(0x6f,0x06003b33)+b'\x18');a.jump(0x3b,'cat_same80');set14(a,'cat_claim_sig80','empty');save14(a,'cat_claim_at80',b'\x16');a.mark('cat_same80');return c+a.finish()

# A guild snapshot is not guaranteed to have been initialized by login. Query
# it in the background instead of silently skipping every guild operation.
ACK27[35702]='guild_base80';ACK27_RVAS.add(handler14('35702'));group47('guild_data27',5,'guild_base80')
QUIET27['guild_base80']='guild_base_owner80'
guild_manual80=p.net.mdtables.MethodDef.rows[0x25ec-1].Rva;MANUAL27[guild_manual80]='guild_base_owner80'
if not any(x[0]==guild_manual80 for x in methods):methods.append((guild_manual80,0,code(guild_manual80),0))
_guild80=guild27
def guild27(a):
 q='guild_base80_'+str(len(a.code));serial_allowed47(a,'guild_data27',q+'_done')
 a.add(G17+op(0x6f,0x06005f14));a.jump(0x39,q+'_empty')
 num14(a,'guild_base_due80');a.jump(0x3a,q+'_due');save14(a,'guild_base_due80',now14()+i16(300)+b'\x58');a.jump(0x38,q+'_native')
 a.mark(q+'_empty');a.mark(q+'_due');a.add(now14());num14(a,'guild_base_due80');a.jump(0x3f,q+'_native')
 save14(a,'guild_base_due80',now14()+i16(300)+b'\x58');req16(a,'guild_base80',send14(0x060025ec),0)
 a.mark(q+'_native');_guild80(a);a.mark(q+'_done')
_ack80=ack27
def ack27(rv):
 if rv!=handler14('35702'):return _ack80(rv)
 a=IL();eq14(a,'pending','guild_base80','match80');a.jump(0x38,'done80');a.mark('match80');save14(a,'service_turn',i16(5));save14(a,'guild_base_due80',now14()+i16(300)+b'\x58');a.mark('done80');return a.finish()+_ack80(rv)
_quiet_reply80=quiet_reply27
def quiet_reply27(rv):
 c=_quiet_reply80(rv)
 if rv!=handler14('35702'):return c
 a=IL();num14(a,'guild_base_owner80');a.jump(0x39,'done80');a.add(now14());num14(a,'guild_base_owner80');a.add(b'\x59'+i16(300));a.jump(0x3c,'done80');save14(a,'reply_bg',b'\x17');a.mark('done80');return c+a.finish()

# A real manual overview query takes ownership of its own response. Cancel only
# the assistant's read-only overview request, never a sign/buy/bargain mutation.
_manual80=manual27
def manual27(rv):
 c=_manual80(rv)
 if rv!=guild_manual80:return c
 a=IL();num14(a,'auto27');a.jump(0x3a,'done80')
 save14(a,'guild_base_due80',now14()+i16(60)+b'\x58')
 eq14(a,'pending','guild_base80','cancel80');a.jump(0x38,'done80');a.mark('cancel80')
 set14(a,'pending','empty');save14(a,'recover',b'\x16');serial_finish_family47(a,'guild_data27');a.mark('done80');return c+a.finish()

# A newly available final row/quota push invalidates a previous idle deadline.
# Use the native updated snapshot; retain any in-flight mutation until ACK.
_dispatch_after80=dispatch_after32
def dispatch_after32(rv):
 c=_dispatch_after80(rv)
 if rv not in DISPATCH32_EVENTS or DISPATCH32_EVENTS[rv] not in [35810,35815]:return c
 a=IL();exists(a,262144);a.jump(0x39,'done80')
 get14(a,'dispatch32_pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'done80')
 save14(a,'dispatch_due30',b'\x16');save14(a,'dispatch_at',now14());save14(a,'dispatch32_enabled',b'\x17')
 for key in ['pending','park27_pending']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,'done80')
 get14(a,'serial_family47');a.add(op(0x28,0x0a000290));a.jump(0x3a,'route80');eq14(a,'serial_family47','dispatch_data','route80');a.jump(0x38,'done80')
 a.mark('route80');save14(a,'service_turn',i16(3));a.mark('done80');return c+a.finish()
