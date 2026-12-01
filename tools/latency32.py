# Response-driven dispatch lane. Native data writes always precede progress
# checks; empty command acknowledgements alone never authorize a second spend.
DISPATCH32_EVENTS={handler14(str(n)):n for n in [35801,35803,35805,35809,35810,35812,35815]}
DP32_KEYS={k:'dispatch32_'+k for k in CTX27}
DS32_KEYS={k:'dispatch32_saved_'+k for k in CTX27}
for rv in DISPATCH32_EVENTS:
 if not any(x[0]==rv for x in methods):methods.append((rv,0,code(rv),0))

def dispatch_native_guard32(a):
 q='dp32_native_guard_'+str(len(a.code));exists(a,262144);a.jump(0x39,q);get14(a,'dispatch32_pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'end');a.mark(q)

def dispatch_owned32(rv):
 if rv not in ACK23_RVAS:return b''
 kind=ACK23[next(k for k in ACK23 if handler14(str(k))==rv)]
 a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,DP32_KEYS['pending'],kind,'owned');a.jump(0x38,'done');a.mark('owned');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()

def dispatch_progress32(a):
 # Query/send/refresh/speed acknowledgements are paired with the independent
 # task and quota pushes in either arrival order.
 get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x3a,'dp32_work')
 eq14(a,'pending','dispatch_data','dp32_query_wait')
 eq14(a,'pending','dispatch_refresh','dp32_refresh_wait')
 eq14(a,'pending','dispatch_claim','dp32_claim_wait')
 num14(a,'dispatch32_ack');a.jump(0x39,'dp32_wait')
 task=DP23+read17('expect_id')+op(0x6f,0x06005db9)
 a.add(task);a.jump(0x39,'dp32_wait')
 eq14(a,'pending','dispatch_speed','dp32_speed_wait')
 a.add(task+op(0x6f,0x060027eb)+b'\x17');a.jump(0x3f,'dp32_wait')
 a.add(DINFO23+op(0x6f,0x060027fa));num14(a,'dispatch32_quota_before');a.jump(0x41,'dp32_wait');a.jump(0x38,'dp32_progress')
 a.mark('dp32_speed_wait');a.add(task+op(0x6f,0x060027eb)+b'\x18');a.jump(0x40,'dp32_wait');record20(a,'log_ack','log_ack_text');a.jump(0x38,'dp32_progress')
 a.mark('dp32_query_wait');num14(a,'dispatch32_ack');a.jump(0x39,'dp32_wait');a.jump(0x38,'dp32_progress')
 a.mark('dp32_refresh_wait');num14(a,'dispatch32_ack');a.jump(0x39,'dp32_wait');save14(a,'dispatch_at',b'\x16');a.jump(0x38,'dp32_release')
 a.mark('dp32_claim_wait');num14(a,'dispatch32_ack');a.jump(0x39,'dp32_wait');a.add(task);a.jump(0x3a,'dp32_wait')
 a.mark('dp32_progress');save14(a,'dispatch_at',now14())
 a.mark('dp32_release');save14(a,'dispatch_due30',b'\x16');note14(a,'ready');set14(a,'pending','empty');a.jump(0x38,'dp32_work')
 a.mark('dp32_wait')
 # Missing pushes after an acknowledgement require a fresh query, not replay
 # of the mutation. No acknowledgement: retain the full native 15s timeout.
 num14(a,'dispatch32_ack');a.jump(0x39,'dp32_timeout');elapsed14(a,'sent',2,'end');save14(a,'dispatch_at',b'\x16');save14(a,'dispatch_due30',b'\x16');set14(a,'pending','empty');a.jump(0x38,'dp32_work')
 a.mark('dp32_timeout');elapsed14(a,'sent',15,'end');set14(a,'stage','timeout');record20(a,'log_error','log_error_text');save14(a,'dispatch_at',b'\x16');save14(a,'dispatch_due30',now14()+i16(60)+b'\x58');set14(a,'pending','empty');a.jump(0x38,'end')
 a.mark('dp32_work');save14(a,'dispatch32_ack',b'\x16')

def dispatch_lane32(force=False):
 a=IL();exists(a,262144);a.jump(0x39,'done')
 if force:save14(a,'dispatch32_enabled',b'\x17')
 else:
  save14(a,'dispatch32_enabled',b'\x17')
 num14(a,'dispatch32_running');a.jump(0x3a,'done');save14(a,'dispatch32_running',b'\x17')
 for k in CTX27:copy27(a,k,DS32_KEYS[k]);copy27(a,DP32_KEYS[k],k)
 dispatch_progress32(a)
 # Reserve is checked again after every confirmed quota change, before send.
 a.add(DINFO23);a.jump(0x39,'dp32_no_quota');save14(a,'dispatch32_quota_before',DINFO23+op(0x6f,0x060027fa));a.mark('dp32_no_quota');dispatch23(a)
 a.mark('end')
 for k in CTX27:copy27(a,k,DP32_KEYS[k]);copy27(a,DS32_KEYS[k],k)
 save14(a,'dispatch32_running',b'\x16');a.mark('done');return a.finish()

def dispatch_recover32():
 # The enclosing main-scene core catch must restore an interrupted context
 # swap before any native timer work or the next automatic job can run.
 a=IL();num14(a,'dispatch32_running');a.jump(0x39,'done')
 for k in CTX27:copy27(a,DS32_KEYS[k],k)
 set14(a,'dispatch32_pending','empty');save14(a,'dispatch32_ack',b'\x16');save14(a,'dispatch32_running',b'\x16');save14(a,'dispatch_at',b'\x16');save14(a,'dispatch_due30',now14()+i16(60)+b'\x58');a.mark('done');return a.finish()

def dispatch_after32(rv):
 if rv not in DISPATCH32_EVENTS:return b''
 n=DISPATCH32_EVENTS[rv];a=IL();exists(a,262144);a.jump(0x39,'done')
 if n==35803:save14(a,'dispatch32_enabled',b'\x17');save14(a,'dispatch_at',now14());save14(a,'dispatch_due30',b'\x16')
 # 35815 updates tavern level/quota; it is not an acceleration ACK.
 # Native 35810 has already committed the authoritative task update here.
 if n==35810:
  eq14(a,DP32_KEYS['pending'],'dispatch_speed','speed54');a.jump(0x38,'done');a.mark('speed54')
  a.add(DINFO23);a.jump(0x39,'done')
  task=DP23+read17(DP32_KEYS['expect_id'])+op(0x6f,0x06005db9)
  a.add(task);a.jump(0x39,'done');a.add(task+op(0x6f,0x060027eb)+b'\x18');a.jump(0x40,'done')
  save14(a,'dispatch32_ack',b'\x17')
 if n in ACK23:
  kind=ACK23[n];eq14(a,DP32_KEYS['pending'],kind,'match');a.jump(0x38,'done');a.mark('match')
  if n==35812:
   ids=b'\x04'+op(0x6f,0x06002817);a.add(ids);a.jump(0x39,'done');a.add(ids);num14(a,DP32_KEYS['expect_id']);a.add(op(0x6f,0x0a00063f));a.jump(0x39,'done')
  save14(a,'dispatch32_ack',b'\x17')
 a.mark('done');return a.finish()

# A result-known non-main battle does not need hero assets/debut animations.
# Keep the layers required by native reward and disposal paths, then defer its
# existing completion callback to the next timer turn to avoid closing an
# initializing UI. Winner is already server-provided; never fabricate a result.
def battle_init32():
 a=IL()
 for field,name in [(0x4004066,'BackEffectLayer'),(0x4004067,'FrontEffectLayer'),(0x4004068,'AoyiLayer')]:
  us=next(i.operand.value for i in body(0x17a3b0).instructions if i.opcode.name=='ldstr' and p.net.user_strings.get(i.operand.value&0xffffff).value==name)
  a.add(b'\x02\x02'+op(0x28,0x0a000154)+op(0x72,us)+op(0x6f,0x0a000266)+op(0x6f,0x0a00004f)+op(0x7d,field))
 a.add(b'\x02'+op(0x7b,0x4004064)+b'\x1a'+op(0x6f,0x06005c75))
 a.add(close_later(method=0x06006368)+b'\x2a');return a.finish()
methods.append((0x81d24,64,battle_init32(),0))
# Jump to the existing final win callback instead of loading BattleReward and
# awaiting 3x its animation length. The async builder cleanup remains native.
for j,(rv,bit,c,shift) in enumerate(methods):
 if rv==0x17d3d8:methods[j]=(rv,bit,patched(rv,[(0x20,0x26,br(0x38,0x20,0x56))]),shift)
