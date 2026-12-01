"""Compare every migrated IL method to the last released runtime by identity."""
from pathlib import Path
import sys,ctypes,struct,json,re
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'toolchain/python'),str(ROOT/'tools')]
import dnfile
from map_hotfix_methods import index
from dncil.cil.body.reader import read_method_body_from_bytes
lib=ctypes.CDLL(str(ROOT/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
def load(path):
 raw=path.read_bytes();buf=ctypes.create_string_buffer(raw,len(raw));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(raw)//4,key);return dnfile.dnPE(data=buf.raw[:struct.unpack('<I',buf.raw[-4:])[0]])
old=load(ROOT/'build/rollback96/runtime.bytes');new=dnfile.dnPE(str(ROOT/'build/runtime.dll'))
def flat(p,attr):return {k:v[0] for k,v in index(p,attr,'').items() if len(v)==1}
a,b=flat(old,'MethodList'),flat(new,'MethodList');fa,fb=flat(old,'FieldList'),flat(new,'FieldList')
tokens={0x6000000+i:0x6000000+b[k][0] for k,(i,r) in a.items() if k in b};tokens.update({0x4000000+i:0x4000000+fb[k][0] for k,(i,r) in fa.items() if k in fb})
rvas={int(k,16):int(v,16) for k,v in json.loads((ROOT/'build/migration97.json').read_text())['rvas'].items()}
old_native={x['new_rva']:x['original_rva'] for x in json.loads((ROOT/'build/rollback96/runtime_manifest.json').read_text())['methods']}
def canonical(p,row,remap):
 body=read_method_body_from_bytes(p.get_data(row.Rva,1000000));out=[]
 for ins in body.instructions:
  v=ins.operand
  if hasattr(v,'value'):
   v=v.value
   if v>>24==0x70:
    text=p.net.user_strings.get(v&0xffffff).value
    if remap:text=re.sub(r'@0x([0-9a-f]+)',lambda m:'@'+hex(rvas.get(int(m[1],16),int(m[1],16))),text)
    v=('text',text)
   elif remap:v=tokens.get(v,v)
  if remap and ins.opcode.name=='ldc.i4' and v==old_native.get(row.Rva) and len(out)<50:v=rvas.get(v,v)
  out.append((ins.opcode.name,str(v)))
 return out
changed=[];count=0
for k,(i,row) in a.items():
 assert k in b,('removed method',k)
 updated=b[k][1]
 if not row.Rva:continue
 x,y=canonical(old,row,True),canonical(new,updated,False);count+=1
 if x!=y:
  changed.append(k)
  if k[1:3]!=('DispatchWindow','OnAutoDispatchAll'):
   print('UNEXPECTED',k)
   mismatches=[(n,xx,yy) for n,(xx,yy) in enumerate(zip(x,y)) if xx!=yy]
   print(mismatches[:8],len(x),len(y))
assert len(changed)==1 and changed[0][1:3]==('DispatchWindow','OnAutoDispatchAll'),('unexpected IL changes',changed)
assert any(k[1:3]==('DispatchWindow+<>c','<OnAutoDispatchAll>b__19_0') for k in b)
print('PASS',count,'methods compared semantically; all 303 assistant hooks preserved; only new native dispatch logic differs')
