from pathlib import Path
import ctypes,hashlib,json,struct,sys,zipfile,re
p=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(p/'toolchain/python'))
import dnfile
lib=ctypes.CDLL(str(p/'build/xxtea.so'));lib.decode.argtypes=lib.encode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
def decode_game(data):
 if len(data)<8 or len(data)%4:raise ValueError('invalid encrypted resource length')
 b=ctypes.create_string_buffer(data,len(data))
 # Independent literal: never import the builder's encryption-key variable.
 game_key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16)
 lib.decode(b,len(data)//4,game_key);n=struct.unpack('<I',b.raw[-4:])[0]
 if n<512 or n>len(data)-4 or b.raw[:2]!=b'MZ':raise ValueError('game cannot load this resource')
 return b.raw[:n]
version=re.search(r'versionCode="([0-9]+)"',(p/'AndroidManifest.xml').read_text()).group(1)
apk=p/('build/final'+version+'-signed.apk');m=json.loads((p/'runtime_manifest.json').read_text());expected=(p/'build/runtime.dll').read_bytes()
with zipfile.ZipFile(apk) as z:
 encrypted=z.read('assets/runtime.bytes');actual=decode_game(encrypted)
 assert hashlib.sha256(encrypted).hexdigest()==m['runtime']
 assert actual==expected,'APK resource differs from compiled assembly after decoding with game key'
 assert m['runtime'].encode() in z.read('classes.dex')
 image=dnfile.dnPE(data=actual);assert image.net is not None and len(image.net.mdtables.MethodDef.rows)>0
# A game-proven vector catches a shared encoder/decoder assumption error.
stable=decode_game((p/'assets/stable57.bytes').read_bytes());assert stable[:4]==b'MZ\x90\x00'
# Reproduce the delivered bug: ctypes accepts a Unicode pointer as void*,
# causing the ASCII loop-name bytes to be used instead of the game key.
bad_plain=expected+struct.pack('<I',len(expected));wrong=ctypes.create_string_buffer(bad_plain,len(bad_plain));wrong_key=ctypes.create_unicode_buffer('cool58_phantom_data31')
lib.encode(wrong,len(bad_plain)//4,wrong_key)
try:decode_game(wrong.raw);raise AssertionError('overwritten key was accepted')
except ValueError:pass
for old in [p/'build/upgrade_fixtures'/('runtime_v'+str(v)+'.bytes') for v in [58,60]]:
 if old.exists():
  try:decode_game(old.read_bytes());raise AssertionError('known bad delivered resource was accepted: '+old.name)
  except ValueError:pass
print('Crypto61: FINAL APK extracted, decoded with independent game key, exact DLL bytes/length/CLR metadata/DEX hash verified; stable game vector accepted; overwritten-key reproduction and available bad 0.58/0.60 resources rejected')
