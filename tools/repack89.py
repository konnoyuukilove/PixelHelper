# Refresh embedded source/documentation after regression, retaining the tested
# runtime and the already compiled DEX. Re-align and sign with the original key.
from pathlib import Path
import subprocess,zipfile,os,hashlib
r=Path(__file__).resolve().parents[1]
assert hashlib.sha256((r/'build/runtime.dll').read_bytes()).hexdigest()==(r/'build/tested89.sha256').read_text().strip()
subprocess.run(['python3','tools/bundle_sources.py'],cwd=r,check=True)
a=r/'build/final89-signed.apk';u=r/'build/repack89-unsigned.apk';b=r/'build/repack89-aligned.apk';o=r/'build/repack89-signed.apk'
with zipfile.ZipFile(a) as src,zipfile.ZipFile(u,'w') as dst:
 for info in src.infolist():
  if info.filename.upper().startswith('META-INF/'):continue
  data=(r/'assets/developer_source.zip').read_bytes() if info.filename=='assets/developer_source.zip' else src.read(info.filename)
  dst.writestr(info,data)
subprocess.run([str(r/'toolchain/sdk/android-15/zipalign'),'-f','-p','4',str(u),str(b)],check=True)
subprocess.run(['java','-jar',str(r/'toolchain/sdk/android-15/lib/apksigner.jar'),'sign','--ks',str(r/'signing/egskip-v09.p12'),'--ks-key-alias','egskip','--ks-pass','pass:egskip-local-test','--key-pass','pass:egskip-local-test','--out',str(o),str(b)],check=True)
subprocess.run(['java','-jar',str(r/'toolchain/sdk/android-15/lib/apksigner.jar'),'verify',str(o)],check=True)
os.replace(o,a)
subprocess.run(['python3','tools/check_crypto61.py'],cwd=r,check=True)
