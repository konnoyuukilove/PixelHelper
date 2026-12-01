# v44: replies continue the owning manor phase before other daily batches can
# age its snapshot. A bounded service opportunity prevents sticky daily-focus
# lanes from excluding the manor indefinitely.
_wake_before46=wake30
def wake30(a):
 _wake_before46(a)
 q='manor_fair46_'+str(len(a.code));num14(a,'manor_check46');a.jump(0x39,q+'_init')
 elapsed14(a,'manor_check46',30,q+'_done')
 # Never redirect a mining formation lease midway through native confirmation.
 num14(a,'extra_phase');a.add(i16(9));a.jump(0x3b,q+'_done')
 save14(a,'service_turn',b'\x17');save14(a,'manor_check46',now14());a.jump(0x38,q+'_done')
 a.mark(q+'_init');save14(a,'manor_check46',now14());a.mark(q+'_done')

_worker_before46=worker17
def worker17(a):
 save14(a,'manor_check46',now14());_worker_before46(a)

def farm_probe46(a,it,cfg):
 parts=[s14('farm_skip46'),getter28(it,0x0600351d),s14('diag28_sep'),str28(read17('growth_left'),'Int32')]
 for field in [0x04000569,0x0400056a]:parts +=[s14('diag28_sep'),str28(cfg+op(0x7b,field)+op(0x28,0x06004e35),'UInt64')]
 details28(a,'why_farm46',join28(*parts),True)

def farm_action46(a,fid,iid):
 details28(a,'why_farm46',join28(s14('farm_action46'),str28(fid),s14('diag28_sep'),str28(iid),s14('diag28_sep'),str28(b'\x07','Int32'),s14('diag28_sep'),str28(read17('growth_left'),'Int32')),True)

def core_error46():
 # OnTimer originally has two Int32 locals. Reuse an existing metadata local
 # signature extending those same two slots with a String at index 2.
 assert p.net.mdtables.StandAloneSig.rows[0x22e-1].Signature.value==b'\x07\x03\x08\x08\x0e'
 a=IL();save14(a,'scheduler_busy52',b'\x16');a.add(op(0x6f,0x0a0000ec)+b'\x0c')
 save14(a,'last_error46',b'\x08')
 details28(a,'last_error46',join28(s14('scheduler_error46'),b'\x08'),True)
 a.add(b'\x08'+s14('error')+op(0x28,0x0a0001cf)+op(0x28,0x0a000052))
 return a.finish()

# A continuous mining loop must not starve the due manor batch. Only hand over
# between acknowledged requests; the normal serial scheduler runs the batch.
def manor_yield54(a,q):
 skip=q+'_no_manor54'
 exists(a,262144);a.jump(0x39,skip)
 a.add(s14('record_path53')+op(0x28,0x0a0000e1));a.jump(0x3a,skip)
 for key in ['pending','dispatch32_pending','park27_pending','serial_family47']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,skip)
 elapsed14(a,'manor_check46',30,skip)
 save14(a,'ore_farm_allow64',b'\x17');save14(a,'ore_farm_start64',read17('farm_batch'))
 save14(a,'manor_check46',now14());set14(a,'serial_family47','farm_data');save14(a,'serial_lane47',b'\x17');save14(a,'serial_started47',now14());save14(a,'service_turn',b'\x17');save14(a,'worker_phase',b'\x16')
 ore_feedback62(a,'ore_daily62');details28(a,'why_farm46',s14('farm_yield54'),True);a.jump(0x38,q+'_done');a.mark(skip)

# A farm opportunity is a query + one confirmed mutation, not an entire 36-action lease.
def ore_farm_slot64(a):
 q='ore_farm_slot64_'+str(len(a.code));a.add(s14('record_path53')+op(0x28,0x0a0000e1));a.jump(0x3a,q+'_done')
 eq14(a,'serial_family47','farm_data',q+'_farm');save14(a,'ore_farm_allow64',b'\x16');a.jump(0x38,q+'_done');a.mark(q+'_farm')
 for pending64 in ['pending','dispatch32_pending','park27_pending']:
  get14(a,pending64);a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_done')
 num14(a,'ore_farm_allow64');a.jump(0x39,q+'_release');num14(a,'farm_batch');num14(a,'ore_farm_start64');a.jump(0x3e,q+'_done')
 a.mark(q+'_release');serial_finish_family47(a,'farm_data');save14(a,'manor_check46',now14());save14(a,'ore_farm_allow64',b'\x16');a.mark(q+'_done')
