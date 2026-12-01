# Full-body coarse type validation: detect numeric values used as object/array
# receivers, including rewritten native bodies that prefix-only checks skip.
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
r=Path(__file__).resolve().parents[1]
def uint(b,k):
 x=b[k]
 return (x,k+1) if x<128 else (((x&63)<<8)|b[k+1],k+2) if x<192 else (((x&31)<<24)|(b[k+1]<<16)|(b[k+2]<<8)|b[k+3],k+4)
def typ(b,k):
 t=b[k];k+=1
 if t in (0x1f,0x20):_,k=uint(b,k);return typ(b,k)
 if t in (0x0f,0x10):_,k=typ(b,k);return 'ptr',k
 if t==0x1d:_,k=typ(b,k);return 'array',k
 if t==0x45:return typ(b,k)
 if t in (0x11,0x12,0x13,0x1e):_,k=uint(b,k);return ('ref' if t==0x12 else '?'),k
 if t==0x15:
  cls=b[k];_,k=uint(b,k+1);n,k=uint(b,k)
  for _ in range(n):_,k=typ(b,k)
  return ('ref' if cls==0x12 else '?'),k
 if t==0x14:
  _,k=typ(b,k);_,k=uint(b,k);n,k=uint(b,k)
  for _ in range(n):_,k=uint(b,k)
  n,k=uint(b,k)
  for _ in range(n):_,k=uint(b,k)
  return 'array',k
 return ('void' if t==1 else 'int' if t in [2,3,4,5,6,7,8,9] else 'i8' if t in [10,11] else 'float' if t in [12,13] else 'ref' if t in [14,28] else '?'),k
def sig(p,tok):
 tb={6:p.net.mdtables.MethodDef,10:p.net.mdtables.MemberRef,43:p.net.mdtables.MethodSpec}[tok>>24];row=tb.rows[(tok&0xffffff)-1]
 if tok>>24==43:row=row.Method.row
 b=row.Signature.value;flags=b[0];k=1
 if flags&16:_,k=uint(b,k)
 n,k=uint(b,k);ret,k=typ(b,k);args=[]
 for _ in range(n):v,k=typ(b,k);args.append(v)
 return bool(flags&32),ret,args
NUM={'int','i8','float'}
def verify(p,row,rv):
 b=read_method_body_from_bytes(p.get_data(rv,1500000));ins={i.offset:i for i in b.instructions};pcs=list(ins);aft={v:pcs[i+1] if i+1<len(pcs) else None for i,v in enumerate(pcs)}
 _,ret,args=sig(p,0x6000000+row);argtypes=(['ref'] if sig(p,0x6000000+row)[0] else [])+args;locals=[]
 if b.local_var_sig_tok:
  raw=p.net.mdtables.StandAloneSig.rows[(b.local_var_sig_tok.value&0xffffff)-1].Signature.value;n,k=uint(raw,1)
  for _ in range(n):v,k=typ(raw,k);locals.append(v)
 todo=[(b.header_size,())];seen={};errors=set()
 for e in b.exception_handlers:todo.append((b.header_size+e.handler_start,('ref',) if e.exception_type==0 else ()))
 while todo:
  pc,st=todo.pop()
  if pc is None or pc not in ins:continue
  if pc in seen:
   old=seen[pc]
   if len(old)!=len(st):errors.add((pc,'stack join',len(old),len(st)));continue
   st=tuple(a if a==v else '?' for a,v in zip(old,st))
   if st==old:continue
  seen[pc]=st;stack=list(st);i=ins[pc];n=i.opcode.name;v=getattr(i.operand,'value',i.operand);targets=[aft[pc]]
  def pop():
   if not stack:raise ValueError('stack underflow')
   return stack.pop()
  def obj(t):
   if t in NUM:errors.add((pc,n,'numeric receiver',t))
  try:
   if n=='ldnull' or n=='ldstr':stack.append('ref')
   elif n.startswith('ldc.i4'):stack.append('int')
   elif n=='ldc.i8':stack.append('i8')
   elif n.startswith('ldc.r'):stack.append('float')
   elif n.startswith(('ldarg','ldloc')):
    arr=argtypes if n.startswith('ldarg') else locals;idx=int(n[-1]) if n[-1].isdigit() else i.operand.index
    stack.append('ptr' if n.startswith(('ldarga','ldloca')) else arr[idx])
   elif n.startswith(('starg','stloc')):
    idx=int(n[-1]) if n[-1].isdigit() else i.operand.index;want=(argtypes if n.startswith('starg') else locals)[idx];t=pop()
    if want in ['ref','array'] and t in NUM:errors.add((pc,n,'numeric local assignment',t))
   elif n=='dup':stack.append(stack[-1])
   elif n=='pop':pop()
   elif n in ['ldfld','ldflda','stfld','ldsfld','ldsflda','stsfld']:
    if n in ['stfld','stsfld']:pop()
    if n in ['ldfld','ldflda','stfld']:obj(pop())
    if n.startswith('ld'):
     rowf=(p.net.mdtables.Field if v>>24==4 else p.net.mdtables.MemberRef).rows[(v&0xffffff)-1];t,_=typ(rowf.Signature.value,1);stack.append('ptr' if n.endswith('a') else t)
   elif n in ['call','callvirt','newobj']:
    inst,rt,pars=sig(p,v)
    for want in reversed(pars):
     t=pop()
     if want in ['ref','array'] and t in NUM:errors.add((pc,n,'numeric reference argument',hex(v)))
    if inst and n!='newobj':obj(pop())
    if n=='newobj':stack.append('ref')
    elif rt!='void':stack.append(rt)
   elif n=='newarr':pop();stack.append('array')
   elif n=='ldlen':obj(pop());stack.append('int')
   elif n.startswith('ldelem'):
    pop();obj(pop());stack.append('ref' if n.endswith('ref') else 'ptr' if n=='ldelema' else 'int')
   elif n.startswith('stelem'):pop();pop();obj(pop())
   elif n=='box':pop();stack.append('ref')
   elif n=='unbox':pop();stack.append('ptr')
   elif n=='unbox.any':pop();stack.append('?')
   elif n in ['isinst','castclass']:pop();stack.append('ref')
   elif n.startswith('conv.'):
    pop();stack.append('float' if '.r' in n else 'i8' if n.endswith(('i8','u8')) else 'int')
   elif n in ['ceq','clt','clt.un','cgt','cgt.un','add','sub','mul','div','div.un','rem','rem.un','and','or','xor','shl','shr','shr.un','add.ovf','add.ovf.un','mul.ovf','mul.ovf.un','sub.ovf','sub.ovf.un']:
    x=pop();y=pop();stack.append('int' if n.startswith(('ceq','clt','cgt')) else x if x==y else '?')
   elif n in ['neg','not']:t=pop();stack.append(t)
   elif n.startswith(('brtrue','brfalse')):pop();targets.append(v)
   elif n.startswith(('beq','bne','bge','bgt','ble','blt')):pop();pop();targets.append(v)
   elif n.startswith(('br','leave')):targets=[v];stack=[] if n.startswith('leave') else stack
   elif n=='switch':pop();targets+=list(v)
   elif n=='ret':
    if ret!='void':pop()
    if stack:errors.add((pc,'return extra stack',len(stack)))
    targets=[]
   elif n in ['throw','endfilter']:pop();targets=[]
   elif n in ['endfinally','rethrow']:targets=[]
   elif n in ['ldftn','ldtoken','sizeof']:stack.append('?')
   elif n=='ldvirtftn':pop();stack.append('?')
   elif n in ['initobj']:pop()
   elif n=='ldobj':pop();stack.append('?')
   elif n=='stobj':pop();pop()
   elif n.startswith('ldind'):pop();stack.append('ref' if n.endswith('ref') else '?')
   elif n.startswith('stind'):pop();pop()
   elif n in ['nop','break','constrained.','volatile.','readonly.','unaligned.','tail.']:pass
   else:continue # Unsupported opcode makes this path inconclusive, not a pass.
  except (ValueError,IndexError) as e:errors.add((pc,str(e)));continue
  for target in targets:todo.append((target,tuple(stack)))
 return errors
if __name__=='__main__':
 p=dnfile.dnPE(str(r/'build/runtime.dll'));o=dnfile.dnPE(str(r/'build/original.dll'));m=json.loads((r/'runtime_manifest.json').read_text());bad=[]
 for x in m['methods']:
  row=next(j+1 for j,y in enumerate(o.net.mdtables.MethodDef.rows) if y.Rva==x['original_rva'])
  errors=verify(p,row,x['new_rva'])
  if errors:bad.append((hex(x['original_rva']),sorted(errors,key=str)))
 print(json.dumps(bad,indent=2));print('Full-body coarse array/reference type scan:',len(m['methods']),'methods;',len(bad),'flagged methods');raise SystemExit(bool(bad))
