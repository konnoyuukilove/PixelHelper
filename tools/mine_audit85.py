# Observe actual native API arguments, both automatic and manual; no request
# setters, no fabricated responses, no UI calls, no changes to pending/slots.
AUDIT85_SEND={0x41214:False,0x41221:True}
AUDIT85_REPLY=handler14('37308')
AUDIT85_SEGMENTS={}
for rv in AUDIT85_SEND:
 if not any(m[0]==rv for m in methods):methods.append((rv,0,code(rv),0))
def audit_append85(a,value):
 a.add(s14('audit_packet85'));get14(a,'audit_packet85');a.add(value+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))
def audit_rows85(a,base,refs,tag):
 q='audit_list85_'+tag;a.add(base);a.jump(0x39,q+'_null')
 for i in range(6):
  nxt=q+'_'+str(i);a.add(base+op(0x6f,refs[0])+i16(i));a.jump(0x3e,nxt)
  row=base+i16(i)+op(0x6f,refs[1]);a.add(row);a.jump(0x39,nxt)
  vals=[getter28(row,get) for get in [0x060004af,0x060004b1,0x060004b3,0x060004b5,0x060004b7,0x060004b9]]
  parts=[s14('audit_'+tag+str(i)+'_85')]
  for j,v in enumerate(vals):
   if j:parts.append(s14('audit_sep85'))
   parts.append(v)
  audit_append85(a,join28(*parts));a.mark(nxt)
 a.jump(0x38,q+'_done');a.mark(q+'_null');audit_append85(a,s14('audit_null85'));a.mark(q+'_done')
def mine_audit85(rv):
 if rv not in AUDIT85_SEND and rv!=AUDIT85_REPLY:return b''
 a=IL()
 if rv in AUDIT85_SEND:
  typ=type18('C2M_SnatchTreasureRequest_37307');msg=b'\x02'+op(0x74,typ)
  a.add(b'\x02'+op(0x75,typ));a.jump(0x39,'audit_done85')
  num14(a,'auto27');a.jump(0x39,'audit_manual85');set14(a,'audit_origin85','audit_auto85');a.jump(0x38,'audit_origin85')
  a.mark('audit_manual85');set14(a,'audit_origin85','audit_manual85');a.mark('audit_origin85')
  parts=[s14('audit_req85'),s14('audit_origin85')+op(0x28,0x06004ec0),s14('audit_mode85'),s14('audit_notify85' if AUDIT85_SEND[rv] else 'audit_raw85')]
  for label,get in [('rpc',0x06002fcc),('target',0x06002fce),('occupier',0x06002fd2),('leader',0x06002fd4)]:parts +=[s14('audit_'+label+'85'),getter28(msg,get)]
  a.add(s14('audit_packet85')+join28(*parts)+op(0x28,0x06004ec1))
  audit_rows85(a,msg+op(0x6f,0x06002fd0),gl16(0x06002fd0),'T')
  audit_rows85(a,msg+op(0x6f,0x06002fd6),gl16(0x06002fd6),'P')
 else:
  parts=[s14('audit_reply85')]
  for label,get in [('target',0x06002fd9),('success',0x06002fdb)]:parts +=[s14('audit_'+label+'85'),getter28(b'\x04',get)]
  a.add(s14('audit_packet85')+join28(*parts)+op(0x28,0x06004ec1))
  li=b'\x04'+op(0x6f,0x06002fdf);a.add(li);a.jump(0x39,'audit_list_done85')
  audit_append85(a,join28(s14('audit_slots85'),str28(li+op(0x6f,gl16(0x06002fdf)[0]),'Int32')));a.mark('audit_list_done85')
 details28(a,'audit_packet85',s14('audit_packet85')+op(0x28,0x06004ec0),True)
 a.mark('audit_done85');return a.finish()
def safe_mine_audit85(rv):
 raw=mine_audit85(rv)
 if not raw:return b'',[]
 end=len(raw)+11
 result=raw+br(0xdd,len(raw),end)+b'\x26'+br(0xdd,len(raw)+6,end)
 AUDIT85_SEGMENTS[str(rv)]=len(result)
 return result,[(0,0,len(raw)+5,len(raw)+5,6,0x01000029)]
