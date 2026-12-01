# Remove only native presentation entry points for an owned background response.
def owns_reply18(kind):
 a=IL();save14(a,'reply_candidate',b'\x16');save14(a,'reply_bg',b'\x16');eq14(a,'pending',kind,'owned');a.jump(0x38,'done');a.mark('owned');save14(a,'reply_candidate',b'\x17');a.mark('done');return a.finish()
def commit_reply18():
 a=IL();num14(a,'reply_candidate');a.jump(0x39,'done');get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'done');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()
def pump18():
 a=IL();exists(a,262144);a.jump(0x39,'done');a.add(op(0x28,0x06004ee3)+op(0x75,0x02000fa5));a.jump(0x39,'done');save14(a,'fast_only',b'\x17');a.add(op(0x28,0x06004ee3)+op(0x74,0x02000fa5)+op(0x6f,0x060064d6));save14(a,'fast_only',b'\x16');a.mark('done');return a.finish()
def relocate_reply18(c,b,tail=None):
 # Rewrite every return to one post-data continuation. Expand short branches and
 # remap switch/EH offsets, retaining the original data updates and notifications.
 fake=struct.pack('<HHII',0x3003,max(b.max_stack,8),len(c),b.local_var_sig_tok.value if b.local_var_sig_tok else 0)+c
 ins=read_method_body_from_bytes(fake).instructions;at=0;positions={};sizes={}
 for i in ins:
  old=i.offset-12;positions[old]=at;n=i.opcode.name
  size=5 if n=='ret' or n.endswith('.s') and n.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) else i.size
  sizes[old]=size;at+=size
 positions[len(c)]=at;out=bytearray()
 for i in ins:
  old=i.offset-12;n=i.opcode.name;raw=c[old:old+i.size];v=i.operand
  if n=='ret':out+=br(0x38,len(out),at)
  elif n.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) and isinstance(v,int):
   opcode=raw[0]+13 if n.endswith('.s') and raw[0]!=0xde else 0xdd if raw[0]==0xde else raw[0]
   out+=br(opcode,len(out),positions[v-12])
  elif n=='switch':
   count=len(v);end=len(out)+5+4*count;out+=b'\x45'+struct.pack('<I',count)+b''.join(struct.pack('<i',positions[x-12]-end) for x in v)
  else:out+=raw
 assert len(out)==at
 out+=(pump18() if tail is None else tail)+b'\x2a'
 eh=[]
 for e in b.exception_handlers:
  eh.append((e.exception_type,positions[e.try_start],positions[e.try_end]-positions[e.try_start],positions[e.handler_start],positions[e.handler_end]-positions[e.handler_start],positions[e.filter_start] if e.exception_type==1 else e.catch_type.value if e.catch_type else 0))
 return bytes(out),eh
def auto_ad_exchange18():
 # Use the already-owned ad-free entitlement and the same callback as native UI.
 a=IL();exists(a,262144);a.jump(0x39,'done');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'done');a.add(b'\x03');a.jump(0x39,'done');a.add(b'\x05');a.jump(0x39,'done');a.add(b'\x05'+op(0x6f,0x0a000080)+b'\x2a');a.mark('done');return a.finish()
