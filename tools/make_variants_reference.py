import pathlib,struct,ctypes,hashlib,json,dnfile
root=pathlib.Path('/workspace/scratch/ca4fbf7dccc7/egskip');original=pathlib.Path('/tmp/eg_hotfix_new.dll').read_bytes();pe=dnfile.dnPE(data=original)
def branch(op,at,dest):return bytes([op])+struct.pack('<i',dest-at-5)
def token(op,t):return bytes([op])+struct.pack('<I',t)
def patch(b,rva,start,end,code):
 assert len(code)<=end-start
 off=pe.get_offset_from_rva(rva)+start;b[off:off+end-start]=code+b'\0'*(end-start-len(code))
def animate(b):
 # Skip replay only for standard mode with a known winner. Retain other modes.
 code=b'\x02'+token(0x7b,0x4004061)
 code+=branch(0x3a,0xc+len(code),0x4e)
 code+=b'\x02'+token(0x7b,0x4004064)+token(0x6f,0x06005c82)
 code+=branch(0x39,0xc+len(code),0x4e)
 code+=b'\x02'+token(0x7b,0x4004064)+b'\x18'+token(0x6f,0x06005c75)
 code+=b'\x02\x16'+token(0x28,0x06006367)+b'\x2a'
 patch(b,0x8280c,0xc,0x4e,code)
 patch(b,0x17cff0,0x76,0x7e,branch(0x38,0x76,0x279))
 patch(b,0x17d3d8,0xe5,0xeb,branch(0x38,0xe5,0xcc))
def popup(b):
 code=token(0x28,0x0a0004bf)+token(0x6f,0x06005c93)+b'\x1a'
 # type4 -> set flag; type8 -> set flag; others -> finish.
 setat=0x3c4+11+5+11+5
 code+=branch(0x3b,0x3c4+len(code),setat)
 code+=token(0x28,0x0a0004bf)+token(0x6f,0x06005c93)+b'\x1e'
 endat=setat+11
 code+=branch(0x40,0x3c4+len(code),endat)
 code+=token(0x28,0x0a000653)+b'\x17'+token(0x7d,0x4003b0b)
 code+=branch(0x38,0x3c4+len(code),0x498)
 patch(b,0x18f010,0x3c4,0x419,code)
# Standard XXTEA, same key/format as the input loader.
lib=ctypes.CDLL('/tmp/eg_xxtea.so')
lib.encode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];lib.decode.argtypes=lib.encode.argtypes
key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16)
manifest={}
for flags in range(4):
 b=bytearray(original)
 if flags&1:animate(b)
 if flags&2:popup(b)
 clear=bytes(b);padded=clear+struct.pack('<I',len(clear));buf=ctypes.create_string_buffer(padded,len(padded));lib.encode(buf,len(padded)//4,key);enc=buf.raw
 dec=ctypes.create_string_buffer(enc,len(enc));lib.decode(dec,len(enc)//4,key);assert dec.raw==padded
 if flags==0:assert enc==pathlib.Path('/workspace/scratch/ca4fbf7dccc7/upload/hotfix.bytes').read_bytes()
 (root/'assets'/f'variant{flags}.bytes').write_bytes(enc)
 manifest[str(flags)]=hashlib.sha256(enc).hexdigest()
(root/'assets/hashes.json').write_text(json.dumps(manifest))
(root/'variant_hashes.json').write_text(json.dumps(manifest,indent=2))
print('Built four variants; original encryption round trip verified.')
