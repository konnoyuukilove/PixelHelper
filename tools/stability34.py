# Coalesce reply continuations onto the next native timer turn. Do not execute
# the daily scheduler recursively inside a UI notification/binding callback.
def pump18():
 a=IL();exists(a,262144);a.jump(0x39,'done');a.add(op(0x28,0x06004ee3)+op(0x75,0x02000fa5));a.jump(0x39,'done')
 num14(a,'pump_pending34');a.jump(0x39,'queue');elapsed14(a,'pump_at34',5,'done');a.mark('queue');save14(a,'pump_pending34',b'\x17');save14(a,'pump_at34',now14());a.add(close_later(target=b'\x14',method=PUMP34_TOKEN));a.mark('done');return a.finish()

def build_pump34():
 a=IL();save14(a,'pump_pending34',b'\x16');exists(a,262144);a.jump(0x39,'done');a.add(op(0x28,0x06004ee3)+op(0x75,0x02000fa5));a.jump(0x39,'done')
 start=len(a.code);save14(a,'fast_only',b'\x17');a.add(op(0x28,0x06004ee3)+op(0x74,0x02000fa5)+op(0x6f,0x060064d6));save14(a,'fast_only',b'\x16');a.jump(0xdd,'done');end=len(a.code)
 hs=len(a.code);a.add(op(0x6f,0x0a0000ec)+s14('pump_error34')+op(0x28,0x0a0001cf)+op(0x28,0x0a000052));save14(a,'fast_only',b'\x16');save14(a,'pump_pending34',b'\x16');a.jump(0xdd,'done');he=len(a.code)
 a.mark('done');a.add(b'\x2a');c=a.finish();raw=bytearray(struct.pack('<HHII',0x300b,12,len(c),0)+c);raw+=b'\0'*((-len(raw))%4);raw+=bytes([0x41,28,0,0])+struct.pack('<6I',0,start,end-start,hs,he-hs,0x01000029);return bytes(raw)

def activity_busy34(a,done):
 a.add(now14());num14(a,'activity_manual_until34');a.jump(0x3f,done)
 q='activity_view34_'+str(len(a.code));top=op(0x28,0x06004edd);a.add(top+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,q)
 word=top+op(0x6f,0x0a000445);a.add(word+op(0x28,0x0a000290));a.jump(0x3a,q)
 for key in ['activity_ui34','chain_ui34']:a.add(word+op(0x6f,LOWER28_TOKEN)+s14(key)+op(0x6f,CONTAINS16));a.jump(0x3a,done)
 a.mark(q)

_manual_activity_before34=manual_setter25
def manual_setter25(rv):
 if rv not in ACTIVITY25_MANUAL:return _manual_activity_before34(rv)
 a=IL();a.add(_manual_activity_before34(rv));num14(a,'activity_sending25');a.jump(0x3a,'done');save14(a,'activity_manual_until34',now14()+i16(120)+b'\x58')
 for kind in ['activity_list','chain_data','sea_data','act_data27','act_chain27']:eq14(a,'pending',kind,'cancel')
 a.jump(0x38,'park');a.mark('cancel');set14(a,'pending','empty');save14(a,'recover',b'\x16');phase16(a,12);save14(a,'entry_index',b'\x16');save14(a,'module_index',b'\x16');release30(a,'catalog')
 a.mark('park');eq14(a,'park27_pending','chain_data','cancel_park');a.jump(0x38,'done');a.mark('cancel_park');set14(a,'park27_pending','empty');save14(a,'park27_sent',b'\x16');a.mark('done');return a.finish()

def activity_quarantine34(rv):
 cases={handler14('34203'):('list',0x060014c4,'activity_list'),handler14('34231'):('detail',0x06001625,'sea_data'),handler14('34258'):('detail',0x06001793,'chain_data'),handler14('34236'):('detail',0x06001678,'act_chain27')}
 if rv not in cases:return b''
 group,getter,kind=cases[rv];a=IL();exists(a,262144);a.jump(0x39,'done');ident=b'\x04'+op(0x6f,getter)
 a.add(owner_key25(group,ident)+op(0x28,0x06004ec0)+s14('one25')+op(0x28,0x0a000085));a.jump(0x39,'done');activity_busy34(a,'discard');a.jump(0x38,'done')
 a.mark('discard');eq14(a,'pending',kind,'match');a.jump(0x38,'finish');a.mark('match');a.add(ident);num14(a,'expect_id');a.jump(0x40,'finish');set14(a,'pending','empty');save14(a,'recover',b'\x16');phase16(a,12);save14(a,'entry_index',b'\x16');save14(a,'module_index',b'\x16');release30(a,'catalog')
 a.mark('finish');a.add(finish_reply27()+b'\x2a');a.mark('done');return a.finish()

def mine_priority34(a):
 q='mine_priority34_'+str(len(a.code));num14(a,'extra_phase');a.add(i16(9));a.jump(0x40,q);a.add(now14());num14(a,'mine_hold34');a.jump(0x41,q);save14(a,'service_turn',i16(2));a.mark(q)

_wake_before34=wake30
def wake30(a):_wake_before34(a);mine_priority34(a)

_main_request_before34=main_request21
def main_request21():
 a=IL();exists(a,262144);a.jump(0x39,'native');num14(a,'extra_phase');a.add(i16(9));a.jump(0x40,'native');a.add(now14());num14(a,'mine_hold34');a.jump(0x41,'native');a.add(b'\x2a');a.mark('native');a.add(_main_request_before34());return a.finish()

def mine_friends_audit34(rv):
 if rv!=handler14('37304'):return b''
 a=IL();eq14(a,'pending','mine_friends','match');a.jump(0x38,'done');a.mark('match');base=b'\x04'+op(0x6f,0x06002fb1);a.add(base);a.jump(0x39,'done');details28(a,'why_mine28',join28(s14('mine_scan34'),str28(base+op(0x6f,gl16(0x06002fb1)[0]),'Int32')),True);a.mark('done');return a.finish()
