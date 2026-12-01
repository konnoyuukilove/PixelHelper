# v14: one continuous switch; only normal/quick AFK and friend send/receive.
def s14(k):return op(0x72,extra_strings['d14_'+k])
def get14(a,k):a.add(s14(k)+op(0x28,0x06004ec0))
def set14(a,k,value):a.add(s14(k)+s14(value)+op(0x28,0x06004ec1))
def num14(a,k):
 q='num_'+str(len(a.code));get14(a,k);a.add(b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q+'parse');a.add(b'\x26\x16');a.jump(0x38,q+'end');a.mark(q+'parse');a.add(op(0x28,0x0a00017f));a.mark(q+'end')
def now14():return b'\x16'+op(0x28,0x06004f0c)+b'\x69'
def save14(a,k,value):a.add(s14(k)+value+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+op(0x28,0x06004ec1))
def inc14(a,k):
 a.add(s14(k));num14(a,k);a.add(b'\x17\x58'+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+op(0x28,0x06004ec1))
def eq14(a,k,value,label):get14(a,k);a.add(s14(value)+op(0x28,0x0a000085));a.jump(0x3a,label)
def write14(a,value):
 a.add(s14('status_path')+value+s14('count_prefix')+op(0x28,0x0a0001cf));num14(a,'count');a.add(op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+op(0x28,0x0a0001cf)+s14('suffix')+op(0x28,0x0a0001cf)+now14()+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+op(0x28,0x0a0001cf)+op(0x28,write_token))
def note14(a,status):
 set14(a,'stage',status)
 if status.endswith('_status'):a.add(s14('last_action')+s14(status)+op(0x28,0x06004ec1));record20(a,'log_req','log_req_text')
 elif status=='ready':rearm29(a);record20(a,'log_ack','log_ack_text')
 elif status=='timeout':retry_cadence29(a);record20(a,'log_error','log_error_text')
def send14(ctor):return op(0x73,ctor)+op(0x28,0x06004f00)
def request14(a,kind,action):
 serial_guard47(a,kind)
 request30(a,kind);save14(a,'recover',b'\x16');set14(a,'pending',kind);save14(a,'sent',now14());note14(a,kind+'_status');log(a,'DAILY14_REQUEST');a.add(quiet_action27(kind,action));a.jump(0x38,'end')
def elapsed14(a,key,seconds,skip):a.add(now14());num14(a,key);a.add(b'\x59'+op(0x20,seconds));a.jump(0x3f,skip)
def daily14():
 a=IL();refine_drain49(a);ore_auto48(a);exists(a,262144);a.jump(0x39,'end')
 quarantine23(a)
 # _isInit belongs to hero-list initialization. It is deliberately NOT a readiness guard.
 a.add(b'\x02'+op(0x7b,0x40041ce));a.jump(0x3a,'scene_ready');note14(a,'loading');a.jump(0x38,'end');a.mark('scene_ready');serial_dispatch47(a);park_wait27(a)
 get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x3a,'free')
 elapsed14(a,'sent',15,'waiting')
 # Reconcile using fresh server data after a timeout, then continue. Never permanently block the queue.
 mine_timeout24(a);afk_timeout26(a);num14(a,'recover');a.jump(0x39,'primary_timeout');a.add(s14('phase'));get14(a,'recover');a.add(op(0x28,0x06004ec1));save14(a,'recover',b'\x16');a.mark('primary_timeout');set14(a,'pending','empty');note14(a,'timeout');a.jump(0x38,'end')
 a.mark('waiting');a.jump(0x38,'end');a.mark('free');initialize20(a);wake30(a)
 # Refresh quick AFK data at least every 15s; replies contain the real server day-reset countdown.
 serial_allowed47(a,'quick_data','normal');skip30(a,'quick',done='normal');elapsed14(a,'quick_check',1800,'quick_ready');save14(a,'quick_check',now14());request14(a,'quick_data',send14(0x06000e75));a.mark('quick_ready')
 # Ad-free card claims use the original entitlement and server path.
 a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d45));a.jump(0x39,'paid')
 a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'paid');request14(a,'quick_ad',op(0x28,0x0a00076f)+op(0x6f,0x060050dc))
 a.mark('paid');a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d41));a.jump(0x39,'normal')
 # Price may be nonzero. The user explicitly enabled all remaining quick AFK claims.
 item_count(a,1001);a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d42)+b'\x6a');a.jump(0x3f,'normal');request14(a,'quick_paid',op(0x28,0x0a00076f)+op(0x6f,0x060050db))
 a.mark('normal');serial_finish_family47(a,'quick_data');serial_allowed47(a,'afk_data','friend');quick_end30(a);num14(a,'count');a.add(i16(10));a.jump(0x3c,'friend');elapsed14(a,'afk_retry26',60,'friend');num14(a,'afk_need26');a.jump(0x39,'afk_current26');request14(a,'afk_data',send14(0x06000e53));a.mark('afk_current26')
 # Strictly more than one minute, checked again by the native receive method.
 a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d3c)+b'\x1f\x3c');a.jump(0x43,'normal_wait')
 inc14(a,'budget');request14(a,'afk',op(0x28,0x0a00076f)+op(0x6f,0x060050da))
 a.mark('normal_wait');elapsed14(a,'afk_check',30,'friend');save14(a,'afk_check',now14());request14(a,'afk_data',send14(0x06000e53))
 a.mark('friend');serial_finish_family47(a,'afk_data');serial_allowed47(a,'friend_data','idle');skip30(a,'friend',done='idle');elapsed14(a,'friend_check',1800,'friend_ready');save14(a,'friend_check',now14());request14(a,'friend_data',op(0x28,FRIEND_CONTROLLER)+op(0x6f,0x0600500d));a.mark('friend_ready')
 base=op(0x28,0x0a00060c)+op(0x7b,0x4003bba);a.add(base);a.jump(0x39,'idle')
 friend_receives82(a,base);a.add(b'\x16\x0a');a.mark('friend_loop');a.add(base+op(0x6f,FRIEND_COUNT)+b'\x06');a.jump(0x3e,'friend_complete30')
 a.add(base+b'\x06'+op(0x6f,FRIEND_ITEM));a.jump(0x39,'friend_next')
 a.add(base+b'\x06'+op(0x6f,FRIEND_ITEM)+op(0x6f,0x06002456)+b'\x17');a.jump(0x40,'friend_next');fd82=op(0x28,0x0a00060c);a.add(fd82+op(0x7b,0x4003bbc)+fd82+op(0x7b,0x4003bbd));a.jump(0x41,'friend_next');request14(a,'friend',FRIEND_SEND)
 a.mark('friend_next');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,'friend_loop');a.mark('friend_complete30');complete30(a,'friend');a.mark('idle');serial_finish_family47(a,'friend_data');serial_allowed47(a,'pass_open','serial_pass_done47');live_pass20(a);a.mark('serial_pass_done47');serial_allowed47(a,'farm_data','serial_farm_done47');farm20(a);a.mark('serial_farm_done47');serial_allowed47(a,'coin20_data','serial_coins_done47');coins20(a);serial_finish_family47(a,'coin20_data');a.mark('serial_coins_done47');wake30(a);services18(a);a.mark('end');save14(a,'scheduler_busy52',b'\x16');a.mark('return52');return a.finish()
def reset_day14(a,getter):
 dayclock30(a,getter)
 # Compute the reset endpoint only from a fresh server reply, never a stale UI countdown.
 q='day_'+str(len(a.code));a.add(b'\x04'+op(0x6f,getter));a.jump(0x39,q+'end')
 endpoint=now14()+b'\x6a\x04'+op(0x6f,getter)+b'\x6a\x58'+op(0x20,1800)+b'\x6a\x58'+op(0x20,3600)+b'\x6a\x5b\x69'
 get14(a,'day');a.add(endpoint+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+op(0x28,0x0a000085));a.jump(0x3a,q+'end')
 save14(a,'day',endpoint);save14(a,'count',b'\x16');save14(a,'budget',b'\x16');a.mark(q+'end')
def ack14(kind):
 a=IL();exists(a,262144);a.jump(0x39,'end')
 if kind=='quick_data':reset_day14(a,0x06000e7a)
 elif kind=='quick_paid':reset_day14(a,0x06000e8a)
 elif kind=='afk_data':reset_day14(a,0x06000e5c)
 eq14(a,'pending',kind,'matched');a.jump(0x38,'end');a.mark('matched')
 if kind=='afk_data':save14(a,'afk_need26',b'\x16');save14(a,'afk_retry26',b'\x16')
 if kind=='afk':
  a.add(b'\x04'+op(0x6f,0x06000e6a));a.jump(0x39,'end');a.add(b'\x04'+op(0x6f,0x06000e6e));a.jump(0x3a,'end');inc14(a,'count');save14(a,'afk_check',now14())
 if kind in ['quick_paid','quick_ad']:save14(a,'quick_check',b'\x16')
 if kind=='friend':save14(a,'friend_check',b'\x16')
 set14(a,'pending','empty');note14(a,'ready');log(a,'DAILY14_ACK');a.mark('end');return a.finish()
def background_reply(rv):
 # Keep every native data update. Suppress only the UI-open tasks for background data queries.
 c=bytearray(code(rv));b=body(rv)
 if DAILY14_ACKS[rv] not in {'quick_data','afk_data','friend_data','dispatch_data'}|EXTRA16_QUERIES|{'farm_data','cat_data','cat_reward','town_data'}|set(ACK27.values())|set(ACK18.values())|set(ACK19.values())|set(ACK20.values())|set(ACK23.values()):return bytes(c)

 if DAILY14_ACKS[rv]=='farm_data':
  for i in b.instructions:
   if i.opcode.name=='callvirt' and i.operand.value in [0x06004f7d,0x06004fe9]:c[i.offset-b.header_size:i.offset-b.header_size+5]=(b'\x26\x26\0\0\0' if i.operand.value==0x06004fe9 else b'\x26\0\0\0\0')
  return phantom_background31(rv,c,b)
 if DAILY14_ACKS[rv]=='friend_data':
  # Native handler uses FriendController directly instead of generic OpenWindow.
  for i in b.instructions:
   if i.opcode.name=='callvirt' and i.operand.value==0x0600501d:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\0\0\0\0'
  return phantom_background31(rv,c,b)
 for i in b.instructions:
  if DAILY14_ACKS[rv]=='activity_list' and i.opcode.name=='call' and i.operand.value==0x2b000011:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\x26\0\0\0'
  if DAILY14_ACKS[rv]=='sea_data' and i.opcode.name=='call' and i.operand.value==0x06004ef9:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\0\0\0\0'
  if DAILY14_ACKS[rv]=='chain_data' and i.opcode.name=='callvirt' and i.operand.value==0x06004f7d:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\0\0\0\0'
  if DAILY14_ACKS[rv] in {'guild_base80','cat_data','cat_reward','god_data','mine_collect27','guild_sign27','guild_bargain27','act_data27','act_claim27','world_fight','world_sweep','god_fight','forge','farm_gift','access_data','access_claim'} and i.opcode.name=='call' and i.operand.value==0x06004ef9:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\0\0\0\0'
  if DAILY14_ACKS[rv]=='mine_detail' and i.opcode.name=='callvirt' and i.operand.value==0x0a0000ba:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\0\0\0\0'
  direct={0x06004faf:1,0x06004fbe:1,0x06005029:1,0x0600502a:2,0x06004f9e:2,0x06004f9f:1}
  if i.opcode.name=='callvirt' and i.operand.value in direct:
   n=direct[i.operand.value];c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26'*n+b'\0'*(5-n)
 for i in b.instructions:
  if DAILY14_ACKS[rv] in {'act_chain27','act_chain_claim27','act_box27'} and i.opcode.name=='call' and i.operand.value in [0x2b000228,0x2b00022a,0x2b00022b]:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\x26\0\0\0'
  if DAILY14_ACKS[rv]=='guild_data27' and i.opcode.name=='call' and i.operand.value==0x2b0002c8:c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\x26\0\0\0'
 for j,i in enumerate(b.instructions):
  if i.opcode.name!='call' or i.operand.value>>24!=43:continue
  row=p.net.mdtables.MethodSpec.rows[(i.operand.value&0xffffff)-1].Method.row
  if not any(z in str(row.Name) for z in ['OpenWindow','ShowWindow','OpenMainWindow','OpenCommonWindow','OpenMapWindow']):continue
  sig=row.Signature.value;k=1
  if sig[0]&16:k+=1
  argc=sig[k];assert not (sig[0]&32) and argc<=10,(hex(rv),hex(i.offset),sig.hex())
  following=b.instructions[j+1];assert following.opcode.name=='callvirt' and str(p.net.mdtables.MemberRef.rows[(following.operand.value&0xffffff)-1].Name)=='Coroutine'
  assert following.offset==i.offset+5
  c[i.offset-b.header_size:following.offset-b.header_size+5]=b'\x26'*argc+b'\0'*(10-argc)
 return phantom_background31(rv,c,b)
