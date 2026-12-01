# Suppress native hard-coded red markers as well as config-driven markers.
def red_calls20(b):
 ins=b.instructions;found=[]
 for j,i in enumerate(ins):
  if i.opcode.name!='callvirt' or i.operand.value!=0x0a000050:continue
  # Find the most recent child lookup, without crossing an earlier SetActive.
  for k in range(j-1,max(-1,j-35),-1):
   z=ins[k]
   if z.opcode.name=='callvirt' and z.operand.value==0x0a000050:break
   if z.opcode.name=='callvirt' and z.operand.value>>24==10 and str(p.net.mdtables.MemberRef.rows[(z.operand.value&0xffffff)-1].Name)=='GetChild':
    names=[p.net.user_strings.get(v.operand.value&0xffffff).value.lower() for v in ins[max(0,k-6):k] if v.opcode.name=='ldstr']
    if names and any(w in names[-1] for w in ['reddot','red_dot','redpoint','red_point','hotdot','img_red','common_red']):found.append(i.offset-b.header_size)
    break
 return set(found)
def rewrite_red20(b,sites):
 c=b.raw_bytes[b.header_size:b.header_size+b.code_size];ins=b.instructions;pos={};at=0
 for i in ins:
  old=i.offset-b.header_size;pos[old]=at;n=i.opcode.name
  at+=7 if old in sites else 5 if n.endswith('.s') and n.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) else i.size
 pos[len(c)]=at;out=bytearray()
 for i in ins:
  old=i.offset-b.header_size;n=i.opcode.name;raw=c[old:old+i.size];v=i.operand
  if old in sites:out+=b'\x26\x16'+raw
  elif n.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) and isinstance(v,int):
   opcode=raw[0]+13 if n.endswith('.s') and raw[0]!=0xde else 0xdd if raw[0]==0xde else raw[0];out+=br(opcode,len(out),pos[v-b.header_size])
  elif n=='switch':
   end=len(out)+5+4*len(v);out+=b'\x45'+struct.pack('<I',len(v))+b''.join(struct.pack('<i',pos[x-b.header_size]-end) for x in v)
  else:out+=raw
 eh=[(e.exception_type,pos[e.try_start],pos[e.try_end]-pos[e.try_start],pos[e.handler_start],pos[e.handler_end]-pos[e.handler_start],pos[e.filter_start] if e.exception_type==1 else e.catch_type.value if e.catch_type else 0) for e in b.exception_handlers]
 return bytes(out),eh
RED82_OWNER={m.row.Rva:str(t.TypeName) for t in p.net.mdtables.TypeDef.rows for m in t.MethodList}
RED20_EH={};RED20_COUNT=0;existing={x[0] for x in methods}
for row in p.net.mdtables.MethodDef.rows:
 if not row.Rva or row.Rva in existing:continue
 if RED82_OWNER.get(row.Rva,'').startswith('ActivityTreasureHunt'):continue
 try:b=body(row.Rva);sites=red_calls20(b)
 except Exception:continue
 if not sites:continue
 changed,eh=rewrite_red20(b,sites);RED20_EH[row.Rva]=eh;RED20_COUNT+=len(sites);methods.append((row.Rva,524288,changed,0))
print('Red-dot presentation:',RED20_COUNT,'hard-coded marker calls in',len(RED20_EH),'methods; all marker owners hidden')
