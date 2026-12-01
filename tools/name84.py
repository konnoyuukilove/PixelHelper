# Naming-only rebuild, no runtime or DEX changes.
from pathlib import Path
import hashlib,subprocess,zipfile,os
r=Path(__file__).resolve().parents[1]
assert hashlib.sha256((r/'build/runtime.dll').read_bytes()).hexdigest()==(r/'build/tested84.sha256').read_text().strip()
dex=(r/'build/classes.dex').read_bytes();runtime=(r/'assets/runtime.bytes').read_bytes()
subprocess.run(['python3','tools/bundle_sources.py'],cwd=r,check=True)
u=r/'build/name84-unsigned.apk';b=r/'build/name84-aligned.apk';a=r/'build/final84-signed.apk'
subprocess.run([str(r/'toolchain/sdk/android-15/aapt'),'package','-f','-M',str(r/'AndroidManifest.xml'),'-S',str(r/'res'),'-I',str(r/'toolchain/android35.jar'),'-A',str(r/'assets'),'-F',str(u)],check=True)
with zipfile.ZipFile(u,'a',zipfile.ZIP_DEFLATED) as z:z.writestr('classes.dex',dex)
subprocess.run([str(r/'toolchain/sdk/android-15/zipalign'),'-f','-p','4',str(u),str(b)],check=True)
subprocess.run(['java','-jar',str(r/'toolchain/sdk/android-15/lib/apksigner.jar'),'sign','--ks',str(r/'signing/egskip-v09.p12'),'--ks-key-alias','egskip','--ks-pass','pass:egskip-local-test','--key-pass','pass:egskip-local-test','--out',str(a),str(b)],check=True)
subprocess.run(['java','-jar',str(r/'toolchain/sdk/android-15/lib/apksigner.jar'),'verify',str(a)],check=True)
with zipfile.ZipFile(a) as z:assert z.read('classes.dex')==dex and z.read('assets/runtime.bytes')==runtime
badging=subprocess.check_output([str(r/'toolchain/sdk/android-15/aapt'),'dump','badging',str(a)],text=True)
assert "versionCode='84'" in badging and "versionName='0.84'" in badging
print('Name=0.84; runtime and DEX unchanged; signature verified',flush=True)
subprocess.run(['python3','tools/check_crypto61.py'],cwd=r,check=True)
