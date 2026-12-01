import sys
sys.path.insert(0,'toolchain/python')
import dnfile,json
from dncil.cil.body.reader import read_method_body_from_bytes
p=dnfile.dnPE('build/runtime.dll');o=dnfile.dnPE('build/original.dll')
assert len(p.net.mdtables.MemberRef.rows)>=len(o.net.mdtables.MemberRef.rows)+1
for a,b in zip(p.net.mdtables.MemberRef.rows,o.net.mdtables.MemberRef.rows):
 assert str(a.Name)==str(b.Name) and a.Signature.value==b.Signature.value and a.struct.Class_CodedIndex==b.struct.Class_CodedIndex
new=p.net.mdtables.MemberRef.rows[len(o.net.mdtables.MemberRef.rows)];assert str(new.Name)=='WriteAllText' and str(new.Class.row.TypeName)=='File' and new.Signature.value==bytes.fromhex('0002010e0e')
# Resolve the singleton's actual generic argument to the owner of FriendList, rather than giving arbitrary objects matching fields in the VM.
def compressed(n):return bytes([n]) if n<128 else bytes([(n>>8)|128,n&255]) if n<16384 else bytes([(n>>24)|192,(n>>16)&255,(n>>8)&255,n&255])
owner=next(j+1 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if any(f.row_index==0x3bba for f in t.FieldList))
assert p.net.mdtables.MemberRef.rows[0x60c-1].Class.row.Signature.value.endswith(b'\x12'+compressed(owner<<2))
assert not p.net.mdtables.MemberRef.rows[0xb33-1].Class.row.Signature.value.endswith(b'\x12'+compressed(owner<<2))
m=json.load(open('runtime_manifest.json'));rows={x['original_rva']:x for x in m['methods']}
for rv in rows:
 if rows[rv]['flag']!=262144:continue
 x=rows[rv];b=read_method_body_from_bytes(p.get_data(x['new_rva'],1000000));ins=[i for i in b.instructions if i.offset>=b.header_size+x['changed_start']]
 assert not any(i.opcode.name=='callvirt' and getattr(i.operand,'value',0)==0x0600501d for i in ins)
 for i in ins:
  if i.opcode.name=='call' and getattr(i.operand,'value',0)>>24==43:
   name=str(p.net.mdtables.MethodSpec.rows[(i.operand.value&0xffffff)-1].Method.row.Name)
   assert not any(s in name for s in ['OpenWindow','ShowWindow','OpenMainWindow','OpenCommonWindow','OpenMapWindow']), (hex(rv),name)
print('Metadata identities preserved; appended File.WriteAllText signature verified; FriendList owner matches actual singleton; background data handlers retain native data updates without opening their windows.')

for row in p.net.mdtables.MemberRef.rows[len(o.net.mdtables.MemberRef.rows)+1:]:
 if str(row.Name)=='Coroutine':
  assert row.Class.table.name=='TypeSpec' and row.Class.row.Signature.value==bytes.fromhex('151280f5011280f9') and row.Signature.value==bytes.fromhex('200001');continue
 if str(row.Name) in ['AppendAllText','Copy']:
  assert str(row.Class.row.TypeName)=='File';continue
 if str(row.Name) in ['GetString','Save']:
  assert str(row.Class.row.TypeName)=='PlayerPrefs' and row.Signature.value==bytes.fromhex('00020e0e0e' if str(row.Name)=='GetString' else '000001');continue
 if str(row.Name)=='ToLowerInvariant':
  assert str(row.Class.row.TypeName)=='String' and row.Signature.value==bytes.fromhex('20000e');continue
 if str(row.Name)=='GetComponentsInChildren':
  assert row.Class.table.name=='TypeRef' and str(row.Class.row.TypeName)=='Component' and row.Signature.value==bytes.fromhex('3001011d1e0002');continue
 if str(row.Name)=='GetRange':
  assert row.Class.table.name=='TypeSpec' and row.Signature.value==bytes.fromhex('2002151281250113000808');continue
 assert str(row.Name) in ['get_Count','get_Item'] and row.Class.table.name=='TypeSpec'
 assert row.Signature.value in [bytes.fromhex('200008'),bytes.fromhex('2001130008')]
assert p.net.mdtables.MethodDef.rows[0x64d6-1].Flags.mdPublic
# Chest skip sends the identical native request once, without playing its timeline.
x=rows[0x91b88];b=read_method_body_from_bytes(p.get_data(x['new_rva'],1000000))
tokens=[getattr(i.operand,'value',0) for i in b.instructions if i.offset>=b.header_size+x['changed_start']]
assert tokens.count(0x060050e7)==1 and 0x0a001276 not in tokens
print('V18 background presentation calls removed across all owned handlers; chest skip sends one native request; fast continuation has a callable tick entry.')
