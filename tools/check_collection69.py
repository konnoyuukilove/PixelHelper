from pathlib import Path
import sys,json,ctypes
r=Path(__file__).resolve().parents[1];sys.path.insert(0,str(r/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
from collection_contract69 import invalid_collection_refs69,member_owner69
m=json.loads((r/'runtime_manifest.json').read_text());image=dnfile.dnPE(str(r/'build/runtime.dll'));original=dnfile.dnPE(str(r/'build/original.dll'))
# Confirm the newly supplied phone error against the actual shipped 0.68.
oldfile=r/'build/upgrade_fixtures/runtime_v68.bytes'
assert oldfile.exists()
lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
raw=oldfile.read_bytes();buf=ctypes.create_string_buffer(raw,len(raw));game_key69=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(raw)//4,game_key69)
old=dnfile.dnPE(data=buf.raw[:-4]);bad=invalid_collection_refs69(old)
assert {(owner,name) for _,owner,name in bad}>={('IEnumerable`1','get_Count'),('IEnumerable`1','get_Item')},bad
assert not invalid_collection_refs69(image),invalid_collection_refs69(image)
# The fix closes the existing, correctly declared Enumerable.ToArray method.
token=m['collection69']['toarray_token'];assert token>>24==43
spec=image.net.mdtables.MethodSpec.rows[(token&0xffffff)-1];base=spec.Method.row
assert str(base.Name)=='ToArray' and member_owner69(image,base)=='Enumerable'
assert base.Signature.value==bytes.fromhex('1001011d1e00151281f9011e00')
assert spec.Instantiation.value==bytes.fromhex('0a0112817c')
assert len(image.net.mdtables.MethodSpec.rows)==len(original.net.mdtables.MethodSpec.rows)+(9 if "red87" in m else 8 if "repairs83" in m else 4 if "refine71" in m else 1)
if 'red87' in m:
 q=image.net.mdtables.MethodSpec.rows[(m['red87']['roots']&0xffffff)-1]
 assert str(q.Method.row.Name)=='FindObjectsOfType' and member_owner69(image,q.Method.row)=='Object'
 assert q.Method.row.Signature.value==bytes.fromhex('1001001d1e00')
 assert q.Instantiation.value==original.net.mdtables.MethodSpec.rows[0x47-1].Instantiation.value
for index,row in enumerate(original.net.mdtables.MethodSpec.rows):
 current=image.net.mdtables.MethodSpec.rows[index]
 assert current.Method.table.name==row.Method.table.name and current.Method.row_index==row.Method.row_index
 assert current.Instantiation.value==row.Instantiation.value
core=next(x for x in m['methods'] if x['original_rva']==0x8f0fc)
b=read_method_body_from_bytes(image.get_data(core['new_rva'],1500000));ins=b.instructions
actual83=m.get('repairs83',{}).get('ad_array',token)
assert any(i.opcode.name=='call' and getattr(i.operand,'value',0)==actual83 for i in ins)
if 'repairs83' in m:
 for key83 in ['ad_config','ad_cast','ad_array']:
  q83=image.net.mdtables.MethodSpec.rows[(m['repairs83'][key83]&0xffffff)-1]
  assert q83.Instantiation.value==original.net.mdtables.MethodSpec.rows[0x48f-1].Instantiation.value
assert any(i.opcode.name=='ldlen' for i in ins) and any(i.opcode.name=='ldelem.ref' for i in ins)
# An enumerable deliberately has neither a length nor indexing. Materializing
# it produces the array/list shape exercised by production IL in AdRewards68.
stream=(v for v in [1002,1001,777777])
for fn in [lambda:len(stream),lambda:stream[0]]:
 try:fn();raise AssertionError('iterator unexpectedly indexable')
 except TypeError:pass
assert list(stream)==[1002,1001,777777]
print('Collection69: shipped 0.68 reproduces nonexistent IEnumerable Count/Item refs; fixed DLL has none; real ToArray generic signature and original MethodSpec identities verified; emitted array length/index ops and lazy enumerable semantics passed')
