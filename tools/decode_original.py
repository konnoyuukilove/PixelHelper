from pathlib import Path
import ctypes,struct
root=Path(__file__).resolve().parents[1];lib=ctypes.CDLL(str(root/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];data=(root/'assets/original.bytes').read_bytes();b=ctypes.create_string_buffer(data,len(data));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(b,len(data)//4,key);size=struct.unpack('<I',b.raw[-4:])[0];assert b.raw[:2]==b'MZ';(root/'build/original.dll').write_bytes(b.raw[:size])
