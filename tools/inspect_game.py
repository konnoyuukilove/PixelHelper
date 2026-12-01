import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
from pathlib import Path
from dncil.cil.body.reader import read_method_body_from_bytes
p=dnfile.dnPE(str(Path(__file__).resolve().parents[1]/'build/original.dll'))
def tok(v):
 if not hasattr(v,'value'):return str(v)
 v=v.value;table=v>>24;idx=v&0xffffff
 if table==0x70:return repr(p.net.user_strings.get(idx).value)
 tabs={6:'MethodDef',10:'MemberRef',4:'Field',2:'TypeDef',1:'TypeRef',43:'MethodSpec'}
 try:
  r=getattr(p.net.mdtables,tabs[table]).rows[idx-1];return hex(v)+' '+str(getattr(r,'Name',getattr(r,'TypeName','')))
 except:return hex(v)
def dump(m):
 print('\nMETHOD',m.Name,hex(m.Rva));b=read_method_body_from_bytes(p.get_data(m.Rva,20000));print('size',b.code_size,'header',b.header_size,'maxstack',b.max_stack)
 for i in b.instructions:print(hex(i.offset),i.opcode.name,tok(i.operand))
