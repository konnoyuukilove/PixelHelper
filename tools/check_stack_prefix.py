from check_runtime import *
def uint(blob,k):
 x=blob[k]
 if x<128:return x,k+1
 if x<192:return ((x&63)<<8)|blob[k+1],k+2
 return ((x&31)<<24)|(blob[k+1]<<16)|(blob[k+2]<<8)|blob[k+3],k+4
def sig(token):
 table=token>>24;idx=(token&0xffffff)-1
 row=(p.net.mdtables.MethodDef if table==6 else p.net.mdtables.MemberRef if table==10 else p.net.mdtables.MethodSpec).rows[idx]
 if table==43:row=row.Method.row
 b=row.Signature.value;flags=b[0];k=1
 if flags&16:_,k=uint(b,k)
 argc,k=uint(b,k)
 while b[k] in [0x1f,0x20]:_,k=uint(b,k+1)
 return argc,bool(flags&32),b[k]!=1
helper_rows34=[dict(h,new_rva=h['rva'],original_rva=h['rva'],original_start=999999,changed_start=999999,before=999999) for h in m.get('helpers',[])]
for x in m['methods']+helper_rows34:
 b=parsed(x);ins={i.offset:i for i in b.instructions};ks=list(ins);after={k:ks[j+1] if j+1<len(ks) else None for j,k in enumerate(ks)}
 stops={b.header_size+x['original_start'],b.header_size+x['changed_start']};todo=[(b.header_size,0)]+[(b.header_size+e.handler_start,1 if e.exception_type==0 else 0) for e in b.exception_handlers if e.handler_start<x['before'] and e.exception_type in [0,2]];heights={}
 while todo:
  pc,h=todo.pop()
  if pc in stops:assert h==0,(hex(x['original_rva']),hex(pc),'body entry stack',h);continue
  if pc in heights:assert heights[pc]==h,(hex(x['original_rva']),hex(pc),h,heights[pc]);continue
  heights[pc]=h;i=ins[pc];n=i.opcode.name;v=i.operand.value if hasattr(i.operand,'value') else i.operand;pop=push=0;nexts=[after[pc]]
  if n.startswith(('ldarg','ldloc','ldc.')) or n in ['ldstr','ldnull','ldftn','ldsfld','ldsflda']:push=1
  elif n=='ldfld' or n=='ldflda':pop=push=1
  elif n.startswith(('starg','stloc')) or n in ['pop','stsfld']:pop=1
  elif n=='stfld':pop=2
  elif n=='dup':pop=1;push=2
  elif n in ['call','callvirt','newobj']:
   c,this,ret=sig(v);pop=c+(int(this) if n!='newobj' else 0);push=int(ret) if n!='newobj' else 1
  elif n in ['or','and','add','sub','mul','div','rem','ceq','clt','clt.un','cgt','cgt.un']:pop=2;push=1
  elif n.startswith('conv.') or n in ['box','unbox.any','isinst','castclass','ldlen','newarr']:pop=push=1
  elif n.startswith('ldelem'):pop=2;push=1
  elif n.startswith('stelem'):pop=3
  elif n in ['nop','constrained.']:pass
  elif n=='ret':pop=int(sig(x['token'] if 'token' in x else 0x06000000+next(j+1 for j,row in enumerate(original.net.mdtables.MethodDef.rows) if row.Rva==x['original_rva']))[2]);nexts=[]
  elif n in ['br','br.s']:nexts=[v]
  elif n in ['leave','leave.s']:assert h==0;nexts=[v]
  elif n=='endfinally':assert h==0;nexts=[]
  elif n.startswith(('brtrue','brfalse')):pop=1;nexts.append(v)
  elif n.startswith(('beq','bne','bge','bgt','ble','blt')):pop=2;nexts.append(v)
  else:raise AssertionError((hex(x['original_rva']),hex(pc),n))
  assert h>=pop,(hex(x['original_rva']),hex(pc),n,h,pop)
  nh=h-pop+push;assert nh<=b.max_stack,(hex(x['original_rva']),hex(pc),nh,b.max_stack)
  for to in nexts:
   if to is not None:todo.append((to,nh))
print('All production wrapper prefixes and gates passed metadata-derived call arity, stack-height joins and declared max-stack bounds.')
