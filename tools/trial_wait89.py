# Recover the native trial's own quota clock. This does not reset any ad/day ledger.
ACK18[37008]='trial_refresh89';group47('daily_data',0,'trial_refresh89')

def trial_deadline81(a,typ,data):
 q='trial_due89_'+str(typ)+'_'+str(len(a.code));key='trial_due47_'+str(typ)
 # Unknown/mismatched/incomplete state is not daily completion.
 save14(a,key,now14()+i16(60)+b'\x58')
 a.add(data);a.jump(0x39,q+'_done');a.add(data+op(0x6f,0x06002e3f)+i16(typ));a.jump(0x40,q+'_done')
 for getter in [0x06002e47,0x06002e4b]:a.add(data+op(0x6f,getter));a.jump(0x3a,q+'_done')
 seconds=data+op(0x6f,0x06002e41)+b'\x69'
 a.add(seconds+b'\x16');a.jump(0x3e,q+'_done');a.add(seconds+i16(604800));a.jump(0x3d,q+'_done')
 save14(a,key,now14()+seconds+b'\x58\x17\x58')
 a.mark(q+'_done');details28(a,'why_daily30',join28(s14('trial_wait89'),str28(i16(typ),'Int32'),s14('diag28_sep'),str28(read17(key),'Int32')),True)

def trial_recover89(a,typ,data,queryphase):
 q='trial_recover89_'+str(typ)+'_'+str(len(a.code))
 for getter in [0x06002e47,0x06002e4b,0x06002e41]:a.add(data+op(0x6f,getter));a.jump(0x3a,q)
 elapsed14(a,'trial_refresh_at89_'+str(typ),60,q)
 save14(a,'trial_refresh_at89_'+str(typ),now14())
 request18(a,'trial_refresh89',msg16(0x06002e78,(0x06002e77,i16(typ))),queryphase,i16(typ))
 a.mark(q)

_ack18_89=ack18
def ack18(kind):
 if kind!='trial_refresh89':return _ack18_89(kind)
 a=IL();exists(a,262144);a.jump(0x39,'done89');eq14(a,'pending',kind,'match89');a.jump(0x38,'done89');a.mark('match89')
 a.add(b'\x04'+op(0x6f,0x06002e79));num14(a,'expect_id');a.jump(0x40,'done89')
 set14(a,'pending','empty');save14(a,'service_turn',b'\x16');note14(a,'ready');a.mark('done89');return a.finish()

_observe18_89=observe18
def observe18(opcode):
 c=_observe18_89(opcode)
 if opcode!=37004:return c
 a=IL();parts=[s14('trial_state89')]
 for j,getter in enumerate([0x06002e3f,0x06002e47,0x06002e4b,0x06002e41]):
  if j:parts.append(s14('diag28_sep'))
  parts.append(str28(b'\x04'+op(0x6f,getter)+b'\x69','Int32'))
 details28(a,'trial_state89',join28(*parts),True)
 for typ in range(1,5):
  q='trial_snapshot89_'+str(typ);a.add(b'\x04'+op(0x6f,0x06002e3f)+i16(typ));a.jump(0x40,q);save14(a,'trial_due47_'+str(typ),b'\x16');a.mark(q)
 return c+a.finish()
