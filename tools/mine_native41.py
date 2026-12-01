# Match the native EmbattleWindow mine submission: NetworkComponent.Send(message,
# 37308). Preserve completion notifications; silence only the owning UI callbacks.
NATIVE41_UI={0x12982f,0x1267d8}
NATIVE41_TIPS={0x3abd6,0x3abf8,0x402ff,0x41a38}
NATIVE41_RVAS=NATIVE41_UI|NATIVE41_TIPS
_req_before41=req19
def req19(a,kind,action,n):
 if kind=='mine_snatch':
  assert action.endswith(op(0x28,0x06004f00))
  save14(a,'mine_handed41',b'\x16')
  tail=IL();save14(tail,'mine_handed41',now14())
  details28(tail,'why_mine28',join28(s14('mine_send41'),str28(read64_19('mine_target'),'Int64')),True)
  action=action[:-5]+i16(37308)+op(0x28,0x06004f01)+tail.finish()
 return _req_before41(a,kind,action,n)

def mine_context41(a,end):
 exists(a,262144);a.jump(0x39,end)
 num14(a,'mine_sent_at');a.jump(0x39,end)
 a.add(now14());num14(a,'mine_sent_at');a.add(b'\x59'+i16(30));a.jump(0x3c,end)

def mine_before41(rva):
 if rva not in NATIVE41_RVAS:return b''
 a=IL()
 if rva in NATIVE41_UI:
  # reply_bg belongs to the synchronously executing 37308 handler. Do not
  # close/redraw a manually viewed mine on an automated response. Other native
  # subscribers still receive 37308, including the network completion listener.
  exists(a,262144);a.jump(0x39,'native');num14(a,'reply_bg');a.jump(0x39,'native');a.add(b'\x2a')
 else:
  mine_context41(a,'native')
  value=join28(s14('mine_report41'),str28(b'\x02','Int32'),s14('diag28_sep'),b'\x03') if rva==0x41a38 else join28(s14('mine_feedback41'),b'\x02')
  # This is correlated by time, not classified as a definitive mine rejection.
  # Leave the original tip/error handler intact after logging.
  get14(a,'hint_last102');a.add(value+op(0x28,0x0a000085));a.jump(0x39,'hint_changed102')
  elapsed14(a,'hint_at102',2,'native');a.mark('hint_changed102')
  save14(a,'hint_at102',now14());a.add(s14('hint_last102')+value+op(0x28,0x06004ec1))
  details28(a,'why_mine28',value,True)
 a.mark('native');return a.finish()

for rv in sorted(NATIVE41_RVAS):
 assert not any(x[0]==rv for x in methods),hex(rv)
 methods.append((rv,0,code(rv),0))
