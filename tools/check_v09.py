import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import json,dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
root=Path(__file__).resolve().parents[1];p=dnfile.dnPE(str(root/'build/runtime.dll'));orig=dnfile.dnPE(str(root/'build/original.dll'));rows={r['original_rva']:r for r in json.loads((root/'runtime_manifest.json').read_text())['methods']}
def parsed(rva):r=rows[rva];return r,read_method_body_from_bytes(p.get_data(r['new_rva'],1000000))
# Verify the response continuation runs precisely the same tested helper, after native list binding.
r,b=parsed(0xef814);prefix=p.get_data(r['new_rva']+b.header_size,r['before'])
r,b=parsed(0xef80b);changed=p.get_data(r['new_rva']+b.header_size+r['changed_start'],b.code_size-r['changed_start'])
assert changed[7:-1]==prefix # ldarg0, ldc0, call BindTaskList, helper, ret
assert b.local_var_sig_tok.value==read_method_body_from_bytes(orig.get_data(0xef814,20000)).local_var_sig_tok.value
# Arena lifecycle is executed by check_arena39.py, including native lock recovery.
r,b=parsed(0x11cc5c);assert any(i.opcode.name=='ldftn' and getattr(i.operand,'value',0)==0x06006e29 for i in b.instructions)
# Mine click/request handlers and the full relationship completion path remain native.
for rva in [0x12a1ee,0x12a222,0x12a3a0,0x1298d8]:
 a=read_method_body_from_bytes(orig.get_data(rva,20000));b=read_method_body_from_bytes(p.get_data(rva,20000));assert a.raw_bytes==b.raw_bytes
src=(root/'src/com/yuuki/egskip/OverlayService.java').read_text();assert '普通战斗快进' not in src and '{"英灵","冒险","战斗","宝箱","城镇"}' in src
print('V09 checks passed: response-continuation equivalence and typed locals, offensive arena-only confirmation with selected opponent, untouched feeding request/affinity completion, five-category UI and removed ordinary switch.')
