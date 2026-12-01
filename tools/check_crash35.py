from check_daily import *
import ctypes,hashlib
baseline46=dnfile.dnPE(str(r/'build/original.dll'))
# Validate every local access in complete generated bodies, including branches
# not taken when an automation switch is OFF. The native interpreter transforms
# the whole method on first invocation, before executing its boolean guards.
def inspect(image,manifest):
 bad=[]
 for row in manifest['methods']+[{ 'new_rva':h['rva'],'original_rva':h['rva']} for h in manifest.get('helpers',[])]:
  b=read_method_body_from_bytes(image.get_data(row['new_rva'],1000000));tok=b.local_var_sig_tok.value if b.local_var_sig_tok else 0
  sig=image.net.mdtables.StandAloneSig.rows[(tok&0xffffff)-1].Signature.value if tok else b''
  count=(sig[1] if sig[1]<128 else ((sig[1]&63)<<8)|sig[2]) if sig else 0
  for i in b.instructions:
   n=i.opcode.name
   if n.startswith(('ldloc','stloc')):
    idx=int(n[-1]) if n[-1].isdigit() else i.operand.index
    if idx>=count:bad.append((row['original_rva'],n,idx,count))
 return bad
assert not inspect(p,manifest)
old=(r/'build/upgrade_fixtures/runtime_v33.bytes').read_bytes();assert hashlib.sha256(old).hexdigest()=='794c3393b4c9e3386a0bd2b0bd648843f5a17b5e2df67f986b4c4369d0abc49d'
lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];buf=ctypes.create_string_buffer(old,len(old));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(old)//4,key)
previous=dnfile.dnPE(data=buf.raw[:-4]);oldmanifest=json.loads((r/'build/runtime_manifest_v33.json').read_text());bad=inspect(previous,oldmanifest)
assert {x[0] for x in bad}=={0x5375c,0x53fac} and all(idx==0 and count==0 for _,_,idx,count in bad),bad
oldrows={x['original_rva']:x for x in oldmanifest['methods']}
for row in manifest['methods']:
 oldrow=oldrows.get(row['original_rva']);current=read_method_body_from_bytes(p.get_data(row['new_rva'],1000000));prior=read_method_body_from_bytes(previous.get_data(oldrow['new_rva'],1000000)) if oldrow else read_method_body_from_bytes(baseline46.get_data(row['original_rva'],1000000))
 if row['original_rva'] in [0x5375c,0x53fac]:
  native=read_method_body_from_bytes(baseline46.get_data(row['original_rva'],1000000));at=current.header_size+row['original_start'];assert current.raw_bytes[at:at+native.code_size]==native.raw_bytes[native.header_size:native.header_size+native.code_size]
 if row['original_rva']==0x8f0fc:
  # Cache adds one Object[] local after the unchanged Int32/Int32/String slots.
  assert p.net.mdtables.StandAloneSig.rows[(current.local_var_sig_tok.value&0xffffff)-1].Signature.value==bytes.fromhex('070408080e1d1c')
  assert p.net.mdtables.StandAloneSig.rows[0x22e-1].Signature.value==b'\x07\x03\x08\x08\x0e'
 if row['original_rva'] not in [0x5375c,0x53fac,0x8f0fc]:assert (current.local_var_sig_tok.value if current.local_var_sig_tok else 0)==(prior.local_var_sig_tok.value if prior.local_var_sig_tok else 0)
for rv in [0x5375c,0x53fac]:
 x,b,ins,after=method(rv);sig=p.net.mdtables.StandAloneSig.rows[(b.local_var_sig_tok.value&0xffffff)-1].Signature.value
 assert sig==b'\x07\x01\x08' and b.flags.InitLocals
 # Both manually opened (OFF) and automatic (ON) responses keep their original
 # guard ownership decisions; the structural fix does not disable those pages.
 _,off=run(0,rv=rv,store=dict(BASE));assert off.get(K('reply_bg'),'0')=='0'
print('V34 reproduced static defect in exact delivered 0.33: activity 34205/34236 access local 0 without locals; current full bodies all valid, both Int32 signatures initialized, daily-OFF manual ownership retained. Native PC matches invalid-local-null access shape; real-device retest remains required.')
