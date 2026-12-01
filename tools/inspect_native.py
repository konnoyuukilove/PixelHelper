import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
p=dnfile.dnPE('build/original.dll');wanted=sys.argv[1:]
def label(v):
 if v>>24==0x70:return p.net.user_strings.get(v&0xffffff).value
 tb={4:'Field',6:'MethodDef',10:'MemberRef',43:'MethodSpec'}.get(v>>24)
 if not tb:return ''
 r=getattr(p.net.mdtables,tb).rows[(v&0xffffff)-1]
 if tb=='MethodSpec':r=r.Method.row
 return str(r.Name)
for j,t in enumerate(p.net.mdtables.TypeDef.rows):
 n=str(t.TypeName);full=any(w==n or w.endswith('*') and n.startswith(w[:-1]) for w in wanted)
 selected=[m for m in t.MethodList if full or hex(0x6000000+m.row_index) in wanted]
 if not selected:continue
 print('TYPE',hex(0x2000001+j),n,'FIELDS',[(str(f.row.Name),hex(0x4000000+f.row_index),f.row.Signature.value.hex()) for f in t.FieldList])
 for m in selected:
  print('BODY',m.row.Name,hex(0x6000000+m.row_index),hex(m.row.Rva),m.row.Signature.value.hex())
  if not m.row.Rva:continue
  for i in read_method_body_from_bytes(p.get_data(m.row.Rva,300000)).instructions:
   v=getattr(i.operand,'value',i.operand)
   print(hex(i.offset),i.opcode.name,hex(v) if isinstance(v,int) else str(v),label(v) if isinstance(v,int) and (i.opcode.name=='ldstr' or i.opcode.name in ['call','callvirt','newobj','ldftn','ldfld','stfld','ldsfld','stsfld','ldflda']) else '')
