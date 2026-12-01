from pathlib import Path
import zipfile,hashlib,shutil,subprocess,sys,io
root=Path(__file__).resolve().parents[1]
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root.parent/'output';out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256((root/'build/runtime.dll').read_bytes()).hexdigest()==(root/'build/tested89.sha256').read_text().strip()
checks=[x.split() for x in (root/'build/regression89.txt').read_text().splitlines()];assert checks and all(c=='0' for _,c in checks),checks
apk=root/'build/final89-signed.apk'
subprocess.run(['java','-jar',str(root/'toolchain/sdk/android-15/lib/apksigner.jar'),'verify',str(apk)],check=True)
a=out/'PixelHelper_0.89.apk';shutil.copyfile(apk,a)
with zipfile.ZipFile(a) as z:
 assert z.read('assets/runtime.bytes')==(root/'assets/runtime.bytes').read_bytes()
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as s:
  for name in ['tools/trial_wait89.py','tools/check_trial89.py','tools/adventure_runtime18.py','tools/check_trial88.py','tools/red87.py','tools/check_red87.py','tools/scheduler82.py','tools/repairs83.py','tools/mine_progress84.py','tools/mine_audit85.py','tools/mine_roster86.py','tools/check_mine_roster86.py','tools/check_mine_audit85.py','tools/check_mine_progress84.py','tools/ledger30.py','tools/check_static_red83.py','tools/check_red83.py','tools/check_ads83.py','VERIFY_0.89.md','README.txt']:
   assert s.read(name)==(root/name).read_bytes(),name
p=out/'PixelHelper_0.89_Complete_Source.zip'
with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(root.rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts and f.suffix!='.apk' and not f.name.endswith('.apk.tmp'):z.write(f,Path('egskip')/f.relative_to(root))
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 for name in ['build.sh','tools/scheduler82.py','tools/check_all89.py','build/regression89.txt','VERIFY_0.89.md','toolchain/ecj.jar','signing/egskip-v09.p12']:assert 'egskip/'+name in z.namelist()
for f in [a,p]:print(f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest(),flush=True)
