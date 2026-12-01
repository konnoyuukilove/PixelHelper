from pathlib import Path
import json,hashlib,shutil,ctypes
p=Path(__file__).resolve().parents[1]
expected='a7e4bea53a2c8578d739308231efc685aa32eb0924fa81be90dc24e2f1a0a053'
data=(p/'assets/stable57.bytes').read_bytes()
assert hashlib.sha256(data).hexdigest()==expected,'stable checkpoint mismatch'
m=json.loads((p/'runtime_manifest.json').read_text());assert m['runtime']==expected
shutil.copy2(p/'assets/stable57.bytes',p/'assets/runtime.bytes')
lib=ctypes.CDLL(str(p/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
buf=ctypes.create_string_buffer(data,len(data));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(data)//4,key)
(p/'build/runtime.dll').write_bytes(buf.raw[:-4])
print('0.59 recovery selects byte-identical stable 0.57 game runtime; no 0.58 recurring scheduler')
