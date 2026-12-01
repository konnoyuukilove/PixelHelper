from pathlib import Path
import sys,struct
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
p=dnfile.dnPE(str(Path(__file__).resolve().parents[1]/'build/original.dll'))
own={m.row_index:str(t.TypeName) for t in p.net.mdtables.TypeDef.rows for m in t.MethodList}
for t in p.net.mdtables.TypeDef.rows:
 for f in t.FieldList:
  if f.row_index in [0x3998,0x3bb0]:print('FIELD',hex(0x4000000+f.row_index),t.TypeName,f.row.Name)
rows=sorted((m.Rva,j+1) for j,m in enumerate(p.net.mdtables.MethodDef.rows) if m.Rva)
for idx,(rv,j) in enumerate(rows[:-1]):
 data=p.get_data(rv,min(rows[idx+1][0]-rv,100000))
 for f in [0x4003bb1,0x4003999]:
  if b'\x7d'+struct.pack('<I',f) in data:print('WRITE',hex(f),hex(0x6000000+j),own[j],p.net.mdtables.MethodDef.rows[j-1].Name,hex(rv))
