from pathlib import Path
import sys,json
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
original=dnfile.dnPE(str(root/'build/original.dll'));runtime=dnfile.dnPE(str(root/'build/runtime.dll'))
manifest=json.loads((root/'runtime_manifest.json').read_text())
patched={x['original_rva']:x for x in manifest['methods']}
count=0
for owner in original.net.mdtables.TypeDef.rows:
 if not str(owner.TypeName).startswith('ActivityTreasureHunt'):continue
 for member in owner.MethodList:
  m=member.row
  if not m.Rva or m.Rva==0xbf3ff:continue
  new=runtime.net.mdtables.MethodDef.rows[member.row_index-1]
  assert m.Rva not in patched,(str(owner.TypeName),str(m.Name),'page method modified')
  assert new.Rva==m.Rva
  before=read_method_body_from_bytes(original.get_data(m.Rva,20000)).raw_bytes
  after=read_method_body_from_bytes(runtime.get_data(new.Rva,20000)).raw_bytes
  assert before==after,(str(owner.TypeName),str(m.Name))
  count+=1
for token in (0x530d,0x530f):
 assert runtime.net.mdtables.MethodDef.rows[token-1].Rva==original.net.mdtables.MethodDef.rows[token-1].Rva
x=patched[0xbf3ff];body=read_method_body_from_bytes(runtime.get_data(x['new_rva'],1000000))
instructions={i.offset:i for i in body.instructions};keys=list(instructions)
nextpc={k:keys[i+1] if i+1<len(keys) else None for i,k in enumerate(keys)}
def gate(exists,deadline,now):
 stack=[];pc=body.header_size;end=body.header_size+x['before']
 while pc<end:
  i=instructions[pc];name=i.opcode.name;operand=i.operand.value if hasattr(i.operand,'value') else i.operand
  pc=nextpc[pc]
  if name=='ldarg.0':return True
  if name=='ldstr':stack.append(runtime.net.user_strings.get(operand&0xffffff).value)
  elif name=='ldc.i4.0':stack.append(0)
  elif name=='call':
   value=stack.pop()
   if operand==0x0a0000e1:stack.append(exists)
   elif operand==0x0a0000d9:stack.append(str(deadline))
   elif operand==0x0a00017f:stack.append(int(value))
   elif operand==0x06004f0c:assert value==0;stack.append(now)
   else:raise AssertionError(hex(operand))
  elif name=='conv.i4':pass
  elif name=='brfalse':
   if not stack.pop():pc=operand
  elif name=='ble':
   b=stack.pop();a=stack.pop()
   if a<=b:pc=operand
  elif name=='leave':pc=operand
  else:raise AssertionError(name)
 return False
assert gate(False,1005,1000)==False
assert gate(True,999,1000)==False
assert gate(True,1000,1000)==False
assert gate(True,1005,1000)==True
print('PASS:',count,'treasure window methods byte-identical to native, including milk refresh; native replies preserved; default-off, expired, boundary and active lease paths verified')
