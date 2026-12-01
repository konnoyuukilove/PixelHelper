# Fix the global maturity query's lease/phase mismatch. Keep native timer and
# deferred pump unchanged; all sends still stop the current scheduler pass.
_request67=request30
def request30(a,kind):
 _request67(a,kind)
 if kind=='farm_data':stage17(a,1)

_wake67=wake30
def wake30(a):
 _wake67(a)
 q='farm_repair67_'+str(len(a.code))
 eq14(a,'serial_family47','farm_data',q+'_owned');a.jump(0x38,q+'_end');a.mark(q+'_owned')
 for wait67 in ['pending','dispatch32_pending','park27_pending']:
  get14(a,wait67);a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_end')
 num14(a,'worker_phase');a.add(b'\x18');a.jump(0x3f,q+'_end')
 stage17(a,1);details28(a,'why_farm46',s14('repair_farm67'),True);a.mark(q+'_end')

def trial_before67(a,typ,data):
 serial_allowed47(a,'daily_data','end')
 save14(a,'trial_wait67_'+str(typ),b'\x17')
 for name67,getter67 in [('left',0x06002e47),('ad',0x06002e4b)]:save14(a,'trial_'+name67+'67_'+str(typ),data+op(0x6f,getter67)+b'\x69')

def trial_guard67(a,typ,data,nextphase):
 q='trial_guard67_'+str(typ)
 num14(a,'trial_wait67_'+str(typ));a.jump(0x39,q+'_done')
 save14(a,'trial_wait67_'+str(typ),b'\x16')
 for name67,getter67 in [('left',0x06002e47),('ad',0x06002e4b)]:
  a.add(data+op(0x6f,getter67)+b'\x69');num14(a,'trial_'+name67+'67_'+str(typ));a.jump(0x40,q+'_done')
 save14(a,'trial_due47_'+str(typ),now14()+i16(300)+b'\x58');advance18(a,nextphase)
 details28(a,'why_daily30',join28(s14('trial_nochange67'),str28(i16(typ),'Int32')),True)
 serial_finish_family47(a,'daily_data');a.jump(0x38,'adv_done');a.mark(q+'_done')

_note67=note14
def note14(a,status):
 if status.endswith('_status'):save14(a,'last_send67',now14())
 elif status=='ready':save14(a,'last_ack67',now14())
 _note67(a,status)

def extras67(a):
 q='extras67_'+str(len(a.code))
 num14(a,'fast_only');a.jump(0x39,q)
 num14(a,'phase');a.jump(0x3a,q)
 elapsed14(a,'cycle_at',300,'services_done');a.mark(q);extras16(a)

def fert_clear_ready67(a,base,state):
 # Native whole-field commands affect all matching plots, not just the first
 # row used to decide whether to send. Keep unrelated growing crops locked.
 q='fert_bulk_reset67_'+str(len(a.code))
 it=loop16(a,base,LF17,q,q+'_done',1);a.add(it);a.jump(0x39,q+'_next')
 a.add(it+op(0x6f,0x0600351f)+i16(state));a.jump(0x40,q+'_next')
 fert_reset66(a,it+op(0x6f,0x0600351d));a.mark(q+'_next');next16(a,q,1);a.mark(q+'_done')
