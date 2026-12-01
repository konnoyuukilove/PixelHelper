# Two native requests without constructing or opening an EmbattleWindow.
# 34118/34119 confirms the rival; 37307 uses native Send(message, 37308).
# Helper-owned rival replies never write ArenaData or open a foreground page.
MINE_QUERY78=0x3ee28
MINE_REPLY78=handler14('34119')
QUIET27['mine_team78']='mine_team_owner78'
MANUAL27[MINE_QUERY78]='mine_team_owner78'
group47('mine_self',2,'mine_team78')
for rv in [MINE_QUERY78,MINE_REPLY78]:
 if not any(m[0]==rv for m in methods):methods.append((rv,0,code(rv),0))

_req78=req19
def req19(a,kind,action,n):
 if kind!='mine_snatch':return _req78(a,kind,action,n)
 # Do not touch manually edited formation or opponent UI contexts.
 manual_busy18(a,['EmbattleWindow','ArenaWindow'],'end')
 mine_prepare86(a)
 q='mine_bg78_'+str(len(a.code))
 num14(a,'mine_team_ready78');a.jump(0x39,q+'_query')
 a.add(read64_19('mine_team_target78')+read64_19('mine_target'));a.jump(0x40,q+'_query')
 a.add(now14());num14(a,'mine_team_ready78');a.add(b'\x59'+i16(15));a.jump(0x3c,q+'_query')
 save14(a,'mine_team_ready78',b'\x16')
 # No empty or fabricated team may consume energy. mine_team38 is request-only.
 a.add(mine_team38()+op(0x6f,LTEAM18[0]));a.jump(0x39,q+'_empty')
 save14(a,'mine_ui43',b'\x16');set14(a,'rpc_state42','rpc_wait42')
 send86=IL();save14(send86,'mine_sent_at',now14());save64_19(send86,'mine_sent_target',read64_19('mine_target'))
 send86.add(mine_key24()+str28(now14()+i16(300)+b'\x58','Int32')+op(0x28,0x06004ec1));mine_submit_audit84(send86)
 _req_base43(a,kind,send86.finish()+action,n) #83: raw native Send; helper owns ACK, no foreground wait-notification listener
 a.mark(q+'_empty');save14(a,'mine_sent_at',b'\x16');save14(a,'mine_retry_at',now14()+i16(60)+b'\x58');stage19(a,0)
 details28(a,'why_mine28',s14('mine_team36'),True);serial_finish_family47(a,'mine_self');a.jump(0x38,'end')
 a.mark(q+'_query');save14(a,'mine_team_ready78',b'\x16');save14(a,'mine_ui43',b'\x16')
 save64_19(a,'mine_team_target78',read64_19('mine_target'));save14(a,'mine_team_owner78',now14());set14(a,'rpc_state42','rpc_wait42')
 _req_base43(a,'mine_team78',read64_19('mine_target')+i16(9)+op(0x28,0x06004e7e),9)

def mine_background78(rv):
 a=IL()
 if rv==MINE_QUERY78:
  num14(a,'auto27');a.jump(0x3a,'native78')
  # A real manual rival request owns all subsequent native window handling.
  save14(a,'mine_team_owner78',b'\x16');save14(a,'mine_team_ready78',b'\x16')
  eq14(a,'pending','mine_team78','cancel78');a.jump(0x38,'native78');a.mark('cancel78')
  set14(a,'pending','empty');save14(a,'mine_retry_at',now14()+i16(60)+b'\x58');stage19(a,0);serial_finish_family47(a,'mine_self')
 elif rv==MINE_REPLY78:
  num14(a,'mine_team_owner78');a.jump(0x39,'native78')
  a.add(b'\x04'+op(0x6f,0x06001304)+i16(9));a.jump(0x40,'native78')
  # Suppress late/stale automatic type9 replies too. Only a matching current
  # target can advance the state; manual requests cancel ownership above.
  eq14(a,'pending','mine_team78','pending78');a.jump(0x38,'quiet78');a.mark('pending78')
  a.add(b'\x04'+op(0x6f,0x06001302)+read64_19('mine_team_target78'));a.jump(0x40,'quiet78')
  # Empty, unoccupied mines legitimately have no rival formation. Native
  # OpenJJCEmbattle accepts that null value. Target/type ACK still required.
  details28(a,'why_mine28',join28(s14('mine_team_reply81'),str28(read64_19('mine_team_target78'),'Int64'),s14('diag28_sep'),str28(b'\x04'+op(0x6f,0x06001306)+b'\x14\xfe\x01','Boolean')),True)
  mine_capture86(a)
  save14(a,'mine_team_ready78',now14());save14(a,'service_turn',i16(2));stage19(a,9)
  set14(a,'pending','empty');note14(a,'ready');daily_log30(a,'log_ack_text');a.add(pump18());a.jump(0x38,'quiet78')
  a.mark('invalid78');set14(a,'pending','empty');save14(a,'mine_team_ready78',b'\x16');save14(a,'mine_retry_at',now14()+i16(60)+b'\x58');stage19(a,0);serial_finish_family47(a,'mine_self')
  a.mark('quiet78');a.add(b'\x2a')
 a.mark('native78');return a.finish()
