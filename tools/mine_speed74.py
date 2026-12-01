# Mining continuation is a queued main-thread callback, never a recursive send.
# Original game timer and daily cadence are unchanged.
def mine_enabled74(a,skip):
 exists(a,2097152);a.jump(0x39,skip)
 a.add(op(0x28,0x06004edd)+op(0x75,type18('MineWindow')));a.jump(0x39,skip)
 for path in ['ore_pause_path62','record_path53']:
  a.add(s14(path)+op(0x28,0x0a0000e1));a.jump(0x3a,skip)
 num14(a,'ore_halt48');a.jump(0x3a,skip)

def mine_queue74():
 a=IL();mine_enabled74(a,'done')
 a.add(op(0x28,0x06004ee3)+op(0x75,0x02000fa5));a.jump(0x39,'done')
 num14(a,'pump_pending34');a.jump(0x39,'queue');elapsed14(a,'pump_at34',5,'done');a.mark('queue')
 save14(a,'pump_pending34',b'\x17');save14(a,'pump_at34',now14())
 # 50ms is a readiness check. Native input mask, animation, nonce and ACK
 # barriers still decide whether a request can actually be sent.
 a.add(i16(50)+b'\x6a\x14\xfe\x06'+struct.pack('<I',PUMP34_TOKEN)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26')
 a.mark('done');return a.finish()

def mining_core74(daily):
 a=IL();num14(a,'fast_only');a.add(b'\x18');a.jump(0x40,'daily')
 # Only mining runs on the fast continuation; no other task is accelerated.
 ore_auto48(a);a.mark('end');a.jump(0x38,'done');a.mark('daily');a.add(daily);a.mark('done');return a.finish()

def build_pump34():
 a=IL();save14(a,'pump_pending34',b'\x16')
 a.add(op(0x28,0x06004ee3)+op(0x75,0x02000fa5));a.jump(0x39,'done')
 mine_enabled74(a,'daily');a.add(b'\x18');a.jump(0x38,'invoke')
 a.mark('daily');exists(a,262144);a.jump(0x39,'done');a.add(b'\x17');a.mark('invoke')
 # Keep stack empty at the protected region boundary.
 a.add(b'\x0a');start=len(a.code);save14(a,'fast_only',b'\x06')
 a.add(op(0x28,0x06004ee3)+op(0x74,0x02000fa5)+op(0x6f,0x060064d6));save14(a,'fast_only',b'\x16');a.jump(0xdd,'done');end=len(a.code)
 hs=len(a.code);a.add(op(0x6f,0x0a0000ec)+s14('pump_error34')+op(0x28,0x0a0001cf)+op(0x28,0x0a000052));save14(a,'fast_only',b'\x16');save14(a,'pump_pending34',b'\x16');a.jump(0xdd,'done');he=len(a.code)
 a.mark('done');a.add(b'\x2a');c=a.finish()
 # Local0 is Int32; reuse the existing MainScene timer locals signature.
 sig=body(0x8f0fc).local_var_sig_tok.value
 raw=bytearray(struct.pack('<HHII',0x301b,12,len(c),sig)+c);raw+=b'\0'*((-len(raw))%4);raw+=bytes([0x41,28,0,0])+struct.pack('<6I',0,start,end-start,hs,he-hs,0x01000029);return bytes(raw)
