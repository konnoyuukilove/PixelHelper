# Daily phantom summons use only native quotes: 36101 -> 36103 -> 36104.
# SummonType 0 is single, 1 is ten. The server chooses the quoted currency;
# therefore never issue a paid request when that quote names a summon token.
ACK31={36102:'phantom_data31',36104:'phantom_draw31'}
ACK31_RVAS={handler14(str(k)) for k in ACK31}
ACK27.update(ACK31);ACK27_RVAS.update(ACK31_RVAS)
QUERY30['phantom_data31']='phantom'
FOCUS30['phantom']=6
MUT30['phantom_draw31']='phantom'
QUIET27.update({'phantom_data31':'phantom_owner31','phantom_draw31':'phantom_owner31'})
PHANTOM_MANUAL31={p.net.mdtables.MethodDef.rows[n-1].Rva for n in [0x28f1,0x290c]}
for rv in PHANTOM_MANUAL31:
 MANUAL27[rv]='phantom_owner31'
 if not any(x[0]==rv for x in methods):methods.append((rv,0,code(rv),0))

def phantom_snapshot31(a,opcode):
 methods31=[0x060028fd,0x060028ff,0x06002901,0x06002903,0x06002905] if opcode==36102 else [0x06002911,0x06002913,0x06002915,0x06002917,0x06002919]
 left,cd,typ,single,ten=methods31
 for key,getter in [('phantom_left31',left),('phantom_cd31',cd),('phantom_type31',typ)]:save14(a,key,b'\x04'+op(0x6f,getter)+b'\x69')
 for label,getter in [('single',single),('ten',ten)]:
  q='phantom_cost31_'+label+str(len(a.code));base=b'\x04'+op(0x6f,getter);save14(a,'phantom_'+label+'_id31',b'\x16');save14(a,'phantom_'+label+'_price31',b'\x16');a.add(base);a.jump(0x39,q)
  save14(a,'phantom_'+label+'_id31',base+op(0x6f,0x060003eb));save14(a,'phantom_'+label+'_price31',base+op(0x6f,0x060003ed));a.mark(q)
 q='phantom_free_quote34_'+str(len(a.code));num14(a,'phantom_type31');a.jump(0x39,q);num14(a,'phantom_cd31');a.jump(0x39,q);a.add(now14());num14(a,'reset30');a.jump(0x41,q);save14(a,'phantom_free_due34',now14()+read17('phantom_cd31')+b'\x58');num14(a,'phantom_free_due34');num14(a,'reset30');a.jump(0x43,q+'_capped');save14(a,'phantom_free_due34',read17('reset30'));a.mark(q+'_capped');num14(a,'done30_phantom_free');num14(a,'phantom_free_due34');a.jump(0x41,q);save14(a,'done30_phantom_free',read17('phantom_free_due34'));a.mark(q)
 save14(a,'phantom_ready31',now14());details28(a,'why_daily30',join28(s14('phantom_state31'),str28(read17('phantom_left31'),'Int32')));daily_log30(a,'log_ack_text')

def phantom_ack31(rv):
 opcode=next(k for k in ACK31 if handler14(str(k))==rv);kind=ACK31[opcode];a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 getter=0x060028fd if opcode==36102 else 0x06002911
 a.add(b'\x04'+op(0x6f,getter)+b'\x16');a.jump(0x3f,'invalid')
 phantom_snapshot31(a,opcode);save14(a,'service_turn',i16(6));save14(a,'phantom_phase31',b'\x17')
 if opcode==36102:
  # Free preparation is allowed once per observed server day, never a ticket draw.
  num14(a,'phantom_day31');a.add(i16(10)+b'\x58');num14(a,'reset30');a.jump(0x3c,'same_day');save14(a,'phantom_free_used31',b'\x16');a.mark('same_day');save14(a,'phantom_day31',read17('reset30'))
 else:
  num14(a,'phantom_paid31');a.jump(0x39,'free_reply')
  num14(a,'phantom_before31');num14(a,'phantom_qty31');a.add(b'\x59');num14(a,'phantom_left31');a.jump(0x40,'no_progress')
  # Requery once after the last paid draw; do not close the day on an ambiguous ACK.
  num14(a,'phantom_left31');a.jump(0x3a,'ack');save14(a,'phantom_phase31',b'\x16');a.jump(0x38,'ack')
  a.mark('free_reply');num14(a,'phantom_before31');num14(a,'phantom_left31');a.jump(0x40,'no_progress');a.add(b'\x04'+op(0x6f,0x0600291b));a.jump(0x39,'no_progress');a.add(b'\x04'+op(0x6f,0x0600291b)+op(0x6f,gl16(0x0600291b)[0]));a.jump(0x39,'no_progress');save14(a,'phantom_free_used31',b'\x17');save14(a,'seen30_phantom_free',now14());save14(a,'seen_reset30_phantom_free',read17('reset30'));complete30(a,'phantom_free');num14(a,'phantom_left31');a.jump(0x3a,'free_keep_focus34');release30(a,'phantom');a.mark('free_keep_focus34');save14(a,'phantom_phase31',b'\x16');a.jump(0x38,'ack')
 a.jump(0x38,'ack');a.mark('no_progress');save14(a,'retry30_phantom_free',now14()+i16(60)+b'\x58');save14(a,'phantom_phase31',b'\x16');wait30(a,'phantom',60);a.jump(0x38,'ack')
 a.mark('invalid');save14(a,'phantom_phase31',b'\x16');save14(a,'retry30_phantom_free',now14()+i16(900)+b'\x58');wait30(a,'phantom',900)
 a.mark('ack');set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()

_ack27_before31=ack27
def ack27(rv):return phantom_ack31(rv) if rv in ACK31_RVAS else _ack27_before31(rv)

def phantom_send31(a,quantity,paid):
 save14(a,'phantom_last_draw31',now14());save14(a,'phantom_qty31',i16(quantity));save14(a,'phantom_paid31',i16(paid));save14(a,'phantom_before31',read17('phantom_left31'));save14(a,'phantom_phase31',b'\x16')
 # Free entitlement is committed only by a nonempty native reward response.
 req16(a,'phantom_draw31',msg16(0x0600290c,(0x0600290b,b'\x17' if quantity==10 else b'\x16')),0,i16(quantity))

def phantom31(a):
 # The paid quota and daily free single have independent completion ledgers.
 a.add(now14());num14(a,'done30_phantom');a.jump(0x41,'phantom_enter34');a.add(now14());num14(a,'done30_phantom_free');a.jump(0x3f,'phantom_done31');a.mark('phantom_enter34')
 manual_busy18(a,['AnimalSummonWindow'],'phantom_done31')
 a.add(now14());num14(a,'done30_phantom_free');a.jump(0x3f,'phantom_free_wait34');a.add(now14());num14(a,'retry30_phantom_free');a.jump(0x41,'phantom_can_query34')
 a.mark('phantom_free_wait34');a.add(now14());num14(a,'done30_phantom');a.jump(0x3f,'phantom_done31');a.add(now14());num14(a,'retry30_phantom');a.jump(0x3f,'phantom_done31');a.mark('phantom_can_query34')
 num14(a,'phantom_phase31');a.jump(0x39,'phantom_query31');fresh17(a,'phantom_ready31',180,'phantom_query31')
 num14(a,'phantom_left31');a.jump(0x3a,'phantom_left_ready34');complete30(a,'phantom');a.mark('phantom_left_ready34')
 a.add(now14());num14(a,'reset30');a.jump(0x41,'phantom_clock31')
 # Always take the genuinely free native single before paid pulls, even at 0 diamonds left.
 a.add(now14());num14(a,'done30_phantom_free');a.jump(0x3f,'phantom_paid34');num14(a,'phantom_type31');a.jump(0x3a,'phantom_paid34');num14(a,'phantom_cd31');a.jump(0x3a,'phantom_paid34')
 a.add(now14());num14(a,'retry30_phantom_free');a.jump(0x3f,'phantom_done31');elapsed14(a,'phantom_last_draw31',1,'phantom_done31');phantom_send31(a,1,0)
 a.mark('phantom_paid34');num14(a,'phantom_left31');a.jump(0x39,'phantom_done31');skip30(a,'phantom',done='phantom_done31');elapsed14(a,'phantom_last_draw31',1,'phantom_done31')
 for quantity,label in [(10,'ten'),(1,'single')]:
  q='phantom_'+label+'_next31';num14(a,'phantom_left31');a.add(i16(quantity));a.jump(0x3f,q)
  if quantity==1:num14(a,'phantom_type31');a.jump(0x39,q)
  num14(a,'phantom_'+label+'_id31');a.add(i16(1001));a.jump(0x40,q);num14(a,'phantom_'+label+'_price31');a.add(b'\x16');a.jump(0x3e,q)
  a.add(i16(1001)+op(0x28,0x06004e35));num14(a,'phantom_'+label+'_price31');a.add(b'\x6a');a.jump(0x44,q);phantom_send31(a,quantity,1);a.mark(q)
 phantom_wait31(a,'phantom_quote_wait31',900);a.jump(0x38,'phantom_done31');a.mark('phantom_clock31');phantom_wait31(a,'phantom_clock_wait31',60);a.jump(0x38,'phantom_done31')
 a.mark('phantom_query31');save14(a,'phantom_phase31',b'\x17');save14(a,'phantom_ready31',b'\x16');req16(a,'phantom_data31',send14(0x060028f1),0)
 a.mark('phantom_done31')

_quiet_reply_before31=quiet_reply27
def quiet_reply27(rv):
 if rv not in ACK31_RVAS:return _quiet_reply_before31(rv)
 a=IL();exists(a,262144);a.jump(0x39,'done');num14(a,'phantom_owner31');a.jump(0x39,'done');elapsed14(a,'phantom_owner31',300,'owned');a.jump(0x38,'done');a.mark('owned');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()

_manual_before31=manual27
def manual27(rv):
 if rv not in PHANTOM_MANUAL31:return _manual_before31(rv)
 a=IL();num14(a,'auto27');a.jump(0x3a,'done');save14(a,'phantom_owner31',b'\x16')
 for kind in ACK31.values():eq14(a,'pending',kind,'cancel')
 a.jump(0x38,'done');a.mark('cancel');set14(a,'pending','empty');save14(a,'phantom_phase31',b'\x16');wait30(a,'phantom',60);a.mark('done');return a.finish()

def phantom_background31(rv,c,b):
 if rv!=handler14('36104'):return bytes(c)
 # Refresh the already-open animal page using its existing data binding event,
 # without triggering the 36104 summon-result animation or opening a page.
 found=0
 for i in b.instructions:
  if i.opcode.name=='ldc.i4' and i.operand==36104:
   at=i.offset-b.header_size;c[at+1:at+5]=struct.pack('<I',36102);found+=1
 assert found==1
 return bytes(c)

def phantom_wait31(a,word,seconds):
 save14(a,'retry30_phantom',now14()+i16(seconds)+b'\x58');release30(a,'phantom');details28(a,'why_daily30',s14(word));daily_log30(a,'log_wait30')
