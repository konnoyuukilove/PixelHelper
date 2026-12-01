# Conservative daily fixes only. No periodic timer or pump changes.
# Retry and completion deadlines are independent of a serial batch's lifetime.
COOL58=sorted({rep for rep,lane in FAMILY47.values()}-{'ore_pick48','refine_work49'})
_allowed58=serial_allowed47
def serial_allowed47(a,rep,skip):
 if rep in COOL58:
  a.add(now14());num14(a,'cool58_'+rep);a.jump(0x3f,skip)
 _allowed58(a,rep,skip)

_timeout58=retry_cadence29
def retry_cadence29(a):
 # Called only after the timed-out primary pending slot has been cleared.
 for rep in COOL58:
  q='cool58_'+rep+'_'+str(len(a.code));eq14(a,'serial_family47',rep,q);a.jump(0x38,q+'_done');a.mark(q)
  save14(a,'cool58_'+rep,now14()+i16(60)+b'\x58');a.mark(q+'_done')
 q='god_recheck_after_timeout'
 eq14(a,'last_action','god_fight_status',q);a.jump(0x38,q+'_done');a.mark(q)
 advance18(a,10);save14(a,'god_ready',b'\x16')
 a.mark(q+'_done')
 _timeout58(a);serial_quiet47(a)

def farm_deadline58(a):
 # Fertilizer scan is finished; don't keep querying unchanged growing plots.
 save14(a,'farm_next58',now14()+i16(300)+b'\x58')
 farm=F17+op(0x7b,0x4003b63);q='farm_deadline58_'+str(len(a.code));a.add(farm);a.jump(0x39,q+'_done');a.add(farm+op(0x6f,0x06005de6));a.jump(0x39,q+'_done')
 it=loop16(a,farm+op(0x7b,0x4003b59),LF17,q,q+'_done');a.add(it);a.jump(0x39,q+'_next')
 a.add(it+op(0x6f,0x0600351f)+i16(3));a.jump(0x40,q+'_next')
 left=it+op(0x6f,0x06003523)+b'\x69';a.add(left+b'\x16');a.jump(0x3e,q+'_next')
 due=now14()+left+b'\x58';a.add(due);num14(a,'farm_next58');a.jump(0x3c,q+'_next');save14(a,'farm_next58',due)
 for duration in (1800,3600):
  label=q+'_window_'+str(duration);a.add(left+i16(duration+300));a.jump(0x3e,label)
  due=now14()+left+b'\x58'+i16(duration+300)+b'\x59';a.add(due);num14(a,'farm_next58');a.jump(0x3c,label);save14(a,'farm_next58',due);a.mark(label)
 a.mark(q+'_next');next16(a,q);a.mark(q+'_done')

_worker58=worker17
def worker17(a):
 q='farm_wait58_'+str(len(a.code));num14(a,'worker_phase');a.jump(0x3a,q)
 a.add(now14());num14(a,'farm_next58');a.jump(0x3c,q)
 serial_finish_family47(a,'farm_data');stage17(a,2);a.mark(q);_worker58(a)

_request58=request30
def request30(a,kind):
 _request58(a,kind)
 if kind=='farm_change':save14(a,'farm_next58',b'\x16')
_observe58=observe17
def observe17(opcode):
 c=_observe58(opcode)
 if opcode not in [38404,36404]:return c
 a=IL();save14(a,'farm_next58',b'\x16');return c+a.finish()

