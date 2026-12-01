# Daily background dispatch, without opening native dispatch/team windows.
DP23=inst16('DispatchData');DC23=inst16('DispatchController');DINFO23=DP23+op(0x7b,0x4003af3);LDT23=gl16(0x060027fe)
ACK23={35803:'dispatch_data',35805:'dispatch_send',35809:'dispatch_refresh',35812:'dispatch_claim'}
ACK23_RVAS={handler14(str(k)) for k in ACK23}
def ack23(rv):
 kind=ACK23[next(k for k in ACK23 if handler14(str(k))==rv)];a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match');save14(a,'dispatch_due30',b'\x16');save14(a,'dispatch_at',now14() if kind=='dispatch_data' else b'\x16');set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()
def dispatch_manual23():
 a=IL();exists(a,262144);a.jump(0x39,'done');save14(a,'dispatch_manual',b'\x17');eq14(a,'dispatch32_pending','dispatch_data','manual_query32');a.jump(0x38,'done');a.mark('manual_query32');set14(a,'dispatch32_pending','empty');save14(a,'dispatch32_ack',b'\x16');save14(a,'dispatch_due30',now14()+i16(15)+b'\x58');a.mark('done');return a.finish()
def dispatch_ui23():
 a=IL();exists(a,262144);a.jump(0x39,'done');save14(a,'reply_bg',b'\x17');num14(a,'dispatch_manual');a.jump(0x39,'done');save14(a,'reply_bg',b'\x16');save14(a,'dispatch_manual',b'\x16');a.mark('done');return a.finish()
def dispatch23(a):
 manual_busy18(a,['DispatchTeamWindow','DispatchDetailWindow'],'dispatch23_done')
 # The overview may stay open; independent page automation remains its sole owner when enabled.
 for bit in [4096,131072]:
  q='dispatch32_native_'+str(bit);exists(a,bit);a.jump(0x39,q);manual_busy18(a,['DispatchWindow'],'dispatch23_done');a.mark(q)
 a.add(now14());num14(a,'dispatch_due30');a.jump(0x3f,'dispatch23_done');a.add(DINFO23);a.jump(0x39,'dispatch23_query');num14(a,'dispatch_at');a.jump(0x39,'dispatch23_query');elapsed14(a,'dispatch_at',300,'dispatch23_scan');a.jump(0x38,'dispatch23_query')
 a.mark('dispatch23_scan');num14(a,'dispatch_due30');a.jump(0x3a,'dispatch_deadline_ready30');dispatch_deadline30(a);a.mark('dispatch_deadline_ready30');base=DINFO23+op(0x6f,0x060027fe)
 # Always claim completed tasks before applying a reserve to new assignments.
 t=loop16(a,base,LDT23,'dispatch23_claim','dispatch23_quota');a.add(t);a.jump(0x39,'dispatch23_claim_next');a.add(t+op(0x6f,0x060027eb)+b'\x18');a.jump(0x40,'dispatch23_claim_next');req16(a,'dispatch_claim',msg16(0x0600281e,(0x0600281d,t+op(0x6f,0x060027e7))),0,t+op(0x6f,0x060027e7));a.mark('dispatch23_claim_next');next16(a,'dispatch23_claim')
 a.mark('dispatch23_quota');a.add(op(0x72,reserve_updating)+op(0x28,0x0a0000e1));a.jump(0x3a,'dispatch23_done')
 for n in range(31):
  a.add(op(0x72,reserve_paths[n])+op(0x28,0x0a0000e1));a.jump(0x39,'dispatch23_reserve'+str(n));a.add(DINFO23+op(0x6f,0x060027fa)+i16(n));a.jump(0x43,'dispatch23_done');a.jump(0x38,'dispatch23_work');a.mark('dispatch23_reserve'+str(n))
 a.add(DINFO23+op(0x6f,0x060027fa)+b'\x19');a.jump(0x43,'dispatch23_done')
 a.mark('dispatch23_work')
 # Prioritize running tasks when >=10 opportunities remain, then unassigned scrolls.
 for status in [1,0]:
  q='dispatch23_task'+str(status);t=loop16(a,base,LDT23,q,q+'_done');a.add(t);a.jump(0x39,q+'_next');a.add(t+op(0x6f,0x060027eb)+i16(status));a.jump(0x40,q+'_next');cfg=t+op(0x6f,0x060027e9)+op(0x8c,0x01000183)+op(0x28,0x2b00049b)
  a.add(cfg);a.jump(0x39,q+'_next')
  if status==1:
   a.add(DINFO23+op(0x6f,0x060027fa)+i16(10));a.jump(0x3f,q+'_next');a.add(t+op(0x6f,0x060027ed));a.jump(0x39,q+'_next');a.add(b'\x17'+op(0x8c,0x0100014a)+op(0x28,0x2b00049c));a.jump(0x39,q+'_next');dcfg=b'\x17'+op(0x8c,0x0100014a)+op(0x28,0x2b00049c);a.add(dcfg+op(0x7b,0x040002e8)+b'\x16');a.jump(0x3e,q+'_next')
   price=t+op(0x6f,0x060027ed)+b'\x76\x6b'+dcfg+op(0x7b,0x040002e8)+b'\x6b\x5b'+dcfg+op(0x7b,0x040002e9)+b'\x6b\x58\x6c'+op(0x28,0x0a0006d8)+b'\x69\x6a';a.add(i16(1001)+op(0x28,0x06004e35)+price);a.jump(0x44,q+'_next');req16(a,'dispatch_speed',msg16(0x06002823,(0x06002822,t+op(0x6f,0x060027e7))),0,t+op(0x6f,0x060027e7))
  else:
   a.add(cfg+op(0x7b,0x040002df));a.jump(0x39,q+'_next');a.add(cfg+op(0x7b,0x040002df)+b'\x8e\x69');a.jump(0x39,q+'_next');a.add(cfg+op(0x7b,0x040002df)+b'\x16\x94'+i16(40011));a.jump(0x40,q+'_next');heroes=DC23+cfg+op(0x6f,0x06004fa9);a.add(heroes);a.jump(0x39,q+'_next');a.add(cfg+op(0x7b,0x040002db));a.jump(0x39,q+'_next');a.add(cfg+op(0x7b,0x040002db)+b'\x8e\x69');a.jump(0x39,q+'_next');a.add(heroes+op(0x6f,0x0a00063d)+cfg+op(0x7b,0x040002db)+b'\x16\x94');a.jump(0x3f,q+'_next')
   for check in [0x06004fab,0x06004fac]:a.add(DC23+heroes+cfg+op(0x6f,check));a.jump(0x39,q+'_next')
   req16(a,'dispatch_send',msg16(0x06002807,(0x06002804,t+op(0x6f,0x060027e7)),(0x06002806,heroes)),0,t+op(0x6f,0x060027e7))
  a.mark(q+'_next');next16(a,q);a.mark(q+'_done')
 # Never refresh away an unassigned scroll; pause if available heroes cannot meet it.
 a.add(b'\x16\x0b');t=loop16(a,base,LDT23,'dispatch23_filter','dispatch23_refresh');a.add(t);a.jump(0x39,'dispatch23_filter_next');a.add(t+op(0x6f,0x060027eb));a.jump(0x3a,'dispatch23_filter_next');cfg=t+op(0x6f,0x060027e9)+op(0x8c,0x01000183)+op(0x28,0x2b00049b);a.add(cfg);a.jump(0x39,'dispatch23_done');a.add(cfg+op(0x7b,0x040002df));a.jump(0x39,'dispatch23_done');a.add(cfg+op(0x7b,0x040002df)+b'\x8e\x69');a.jump(0x39,'dispatch23_done');a.add(cfg+op(0x7b,0x040002df)+b'\x16\x94'+i16(40011));a.jump(0x3b,'dispatch23_done');a.add(b'\x17\x0b');a.mark('dispatch23_filter_next');next16(a,'dispatch23_filter')
 a.mark('dispatch23_refresh');a.add(b'\x07');a.jump(0x39,'dispatch23_done');dcfg=b'\x17'+op(0x8c,0x0100014a)+op(0x28,0x2b00049c);a.add(dcfg);a.jump(0x39,'dispatch23_done');a.add(dcfg+op(0x7b,0x040002ea)+b'\x16');a.jump(0x3e,'dispatch23_done');a.add(i16(1001)+op(0x28,0x06004e35)+dcfg+op(0x7b,0x040002ea)+b'\x6a');a.jump(0x44,'dispatch23_done');req16(a,'dispatch_refresh',send14(0x0600280f),0)
 a.mark('dispatch23_query');a.add(now14());num14(a,'dispatch_due30');a.jump(0x3f,'dispatch23_done');save14(a,'dispatch_due30',now14()+i16(300)+b'\x58');req16(a,'dispatch_data',send14(0x060027e6),0);a.mark('dispatch23_done')
methods.append((0x44ce7,0,code(0x44ce7),0))
