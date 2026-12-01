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
 _timeout58(a);serial_quiet47(a)

def farm_deadline58(a):
 # Fertilizer scan is finished; don't keep querying unchanged growing plots.
 save14(a,'farm_next58',now14()+i16(300)+b'\x58')
 farm=F17+op(0x7b,0x4003b63);q='farm_deadline58_'+str(len(a.code));a.add(farm);a.jump(0x39,q+'_done');a.add(farm+op(0x6f,0x06005de6));a.jump(0x39,q+'_done')
 it=loop16(a,farm+op(0x7b,0x4003b59),LF17,q,q+'_done');a.add(it);a.jump(0x39,q+'_next')
 a.add(it+op(0x6f,0x0600351f)+i16(3));a.jump(0x40,q+'_next')
 left=it+op(0x6f,0x06003523)+b'\x69';a.add(left+b'\x16');a.jump(0x3e,q+'_next')
 due=now14()+left+b'\x58';a.add(due);num14(a,'farm_next58');a.jump(0x3c,q+'_next');save14(a,'farm_next58',due)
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

# The original AFK clock stays at its native cadence. Only helper work is
# scheduled again, with fast_only returning before the native timer body.
def pump_enabled58(a,skip):
 exists(a,262144);exists(a,2097152);a.add(b'\x60');a.jump(0x39,skip)
 a.add(op(0x28,0x06004ee3)+op(0x75,0x02000fa5));a.jump(0x39,skip)

def pump_loop58():
 a=IL();pump_enabled58(a,'done');num14(a,'pump_pending34');a.jump(0x39,'queue58');elapsed14(a,'pump_at34',5,'done');a.mark('queue58')
 save14(a,'pump_pending34',b'\x17');save14(a,'pump_at34',now14())
 exists(a,2097152);a.jump(0x39,'daily');a.add(op(0x28,0x06004edd)+op(0x75,type18('MineWindow')));a.jump(0x39,'daily')
 a.add(i16(50));a.jump(0x38,'queue');a.mark('daily');a.add(i16(250));a.mark('queue')
 a.add(b'\x6a\x14\xfe\x06'+struct.pack('<I',PUMP34_TOKEN)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26');a.mark('done');return a.finish()

def pump18():
 a=IL();pump_enabled58(a,'done');num14(a,'pump_pending34');a.jump(0x39,'queue');elapsed14(a,'pump_at34',5,'done')
 a.mark('queue');save14(a,'pump_pending34',b'\x17');save14(a,'pump_at34',now14());a.add(close_later(target=b'\x14',method=PUMP34_TOKEN));a.mark('done');return a.finish()

_pump_body58=build_pump34
def build_pump34():
 # Rebuild its small existing EH body to allow mining without daily automation.
 a=IL();save14(a,'pump_pending34',b'\x16');pump_enabled58(a,'done')
 start=len(a.code);save14(a,'fast_only',b'\x17');a.add(op(0x28,0x06004ee3)+op(0x74,0x02000fa5)+op(0x6f,0x060064d6));save14(a,'fast_only',b'\x16');a.jump(0xdd,'done');end=len(a.code)
 hs=len(a.code);a.add(op(0x6f,0x0a0000ec)+s14('pump_error34')+op(0x28,0x0a0001cf)+op(0x28,0x0a000052));save14(a,'fast_only',b'\x16');save14(a,'pump_pending34',b'\x16');a.jump(0xdd,'done');he=len(a.code)
 a.mark('done');a.add(b'\x2a');c=a.finish();raw=bytearray(struct.pack('<HHII',0x300b,12,len(c),0)+c);raw+=b'\0'*((-len(raw))%4);raw+=bytes([0x41,28,0,0])+struct.pack('<6I',0,start,end-start,hs,he-hs,0x01000029);return bytes(raw)

_trace58=trace_work52
def trace_work52(a):
 q='trace_tick58_'+str(len(a.code));a.add(now14());num14(a,'trace_at58');a.jump(0x40,q+'_write')
 get14(a,'last_action');get14(a,'trace_action58');a.add(op(0x28,0x0a000085));a.jump(0x3a,q+'_done')
 a.mark(q+'_write');save14(a,'trace_at58',now14());copy27(a,'last_action','trace_action58');_trace58(a);a.mark(q+'_done')
