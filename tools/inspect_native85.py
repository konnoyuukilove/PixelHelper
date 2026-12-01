from pathlib import Path
import sys,struct
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
p=dnfile.dnPE(str(Path(__file__).resolve().parents[1]/'build/original.dll'))
owners={m.row_index:str(t.TypeName) for t in p.net.mdtables.TypeDef.rows for m in t.MethodList}
def token(t):
 if t>>24==0x70:return repr(p.net.user_strings.get(t&0xffffff).value)
 table={6:'MethodDef',10:'MemberRef',4:'Field',2:'TypeDef',1:'TypeRef',43:'MethodSpec'}.get(t>>24)
 if not table:return hex(t)
 row=getattr(p.net.mdtables,table).rows[(t&0xffffff)-1]
 if t>>24==43:return hex(t)+' '+token((0x6000000 if row.Method.table.name=='MethodDef' else 0xa000000)+row.Method.row_index)
 return hex(t)+' '+(owners.get(t&0xffffff,'')+'.' if t>>24==6 else '')+str(getattr(row,'Name',getattr(row,'TypeName',row)))
for val in sys.argv[1:]:
 if val.startswith('0x'):
  t=int(val,16);rv=p.net.mdtables.MethodDef.rows[(t&0xffffff)-1].Rva if t>>24==6 else t
  print(token(t) if t>>24==6 else val,hex(rv));b=read_method_body_from_bytes(p.get_data(rv,50000))
  for i in b.instructions:print(hex(i.offset),i.opcode.name,token(i.operand.value) if hasattr(i.operand,'value') else i.operand)
 else:
  for typ in p.net.mdtables.TypeDef.rows:
   if str(typ.TypeName)==val:
    print('TYPE',typ.TypeName)
    for m in typ.MethodList:print(hex(0x6000000+m.row_index),m.row.Name,hex(m.row.Rva))
