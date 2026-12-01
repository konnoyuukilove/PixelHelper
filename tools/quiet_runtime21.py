# Final-entry guard: pending-kind ownership can expire before an async activity reply.
# Auto queries send raw messages and never call either native user-navigation entry.
def manual_activity21(rv):
 a=IL();exists(a,262144);a.jump(0x39,'done')
 if rv==0xc2b98:
  a.add(b'\x03');a.jump(0x39,'done');ident=b'\x03'+op(0x6f,0x0600147e)
 else:ident=b'\x03'
 save14(a,'manual_activity_id',ident);save14(a,'manual_activity_at',now14());a.mark('done');return a.finish()
def chain_window21():
 # V23 blocks automatic navigation at its request source; manual opens remain native.
 return b''
for rv in [0x43dc8,0x41d53,0xc2b98,0x4b520,0x64cd8]:
 assert not any(x[0]==rv for x in methods)
 methods.append((rv,0,code(rv),0))

def cap_log23(a):
 q='logcap_'+str(len(a.code));num14(a,'log_pending');a.add(i16(256));a.jump(0x3f,q);set14(a,'log_req','empty');save14(a,'log_pending',b'\x16');a.mark(q);inc14(a,'log_pending')
def main_log21(a,label,key='log_req'):
 key='log_req';cap_log23(a);a.add(s14(key));get14(a,key);a.add(now14()+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+s14(label)+op(0x28,0x0a0001cf)+s14('newline')+op(0x28,0x0a0001cf)+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))
def main_request21():
 a=IL();exists(a,32);a.jump(0x39,'native');manual_busy18(a,['EmbattleWindow','JJCEmbattleWindow','ArenaWindow','XWarBattleWindow'],'main_block27');eq14(a,'park27_pending','mine_snatch','main_block27');
 for kind in ['world_fight','world_sweep','god_fight']:eq14(a,'pending',kind,'main_block27')
 a.jump(0x38,'main_free27');a.mark('main_block27');a.add(b'\x2a');a.mark('main_free27');exists(a,262144);a.jump(0x39,'main_priority_done27')
 for key,values in [('adventure_phase',[9,11]),('extra_phase',[9])]:
  for value in values:
   num14(a,key);a.add(i16(value));a.jump(0x40,'main_priority_next27_'+key+str(value));a.add(b'\x2a');a.mark('main_priority_next27_'+key+str(value))
 a.mark('main_priority_done27');eq14(a,'pending','mine_detail','mine_busy24');eq14(a,'pending','mine_snatch','mine_busy24');a.jump(0x38,'main_available24');a.mark('mine_busy24');a.add(b'\x2a');a.mark('main_available24');a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d4b));a.jump(0x3a,'native')
 num14(a,'main_flight');a.jump(0x39,'send');a.add(now14());num14(a,'main_flight');a.add(b'\x59'+i16(10));a.jump(0x3c,'timeout');a.add(b'\x2a');a.mark('timeout');main_log21(a,'main_timeout21','log_error')
 a.mark('send');save14(a,'main_flight',now14());main_log21(a,'main_send21');a.mark('native');return a.finish()
def main_ack21():
 a=IL();num14(a,'main_flight');a.jump(0x39,'done');save14(a,'main_flight',b'\x16');main_log21(a,'main_ack21','log_ack');a.mark('done');return a.finish()
