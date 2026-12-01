"""Package the signed APK and reproducible complete source/toolchain."""
from pathlib import Path
import zipfile,hashlib,shutil,json,sys
root=Path(__file__).resolve().parents[1];out=root.parents[1]/'output';out.mkdir(exist_ok=True)
checks=['migration','metadata','stack','independent','wallet','tokens','trial','roster','background','fill','red','ads','coin']
for name in checks:
 text=(root/'build'/('check-'+name+'97.log')).read_text()
 assert text and 'Traceback' not in text and ('PASS' in text or 'passed' in text or 'preserved' in text or 'verified' in text),name
apk=root/'PixelHelper_0.97.apk';a=out/apk.name;shutil.copyfile(apk,a)
with zipfile.ZipFile(a) as z:
 assert z.read('assets/runtime.bytes')==(root/'assets/runtime.bytes').read_bytes()
 assert z.read('assets/original.bytes')==(root/'assets/original.bytes').read_bytes()
 manifest=json.loads((root/'runtime_manifest.json').read_text());assert manifest['original']=='86f1c8c88a665cb1b515f8734f0df4f95176c80fc84896608df5e2553e66da78'
 assert manifest['original'] in manifest['known']
 assert manifest['original'].encode() in z.read('classes.dex')
assert 'Crypto61: FINAL APK' in (root/'build/apk97-final.log').read_text()
report={'checks':checks,'runtime_sha256':manifest['runtime'],'apk_sha256':hashlib.sha256(a.read_bytes()).hexdigest(),'device_tested':False}
(root/'build/verification97.json').write_text(json.dumps(report,indent=2))
f=out/'PixelHelper_0.97_Complete_Source.zip'
with zipfile.ZipFile(f,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for item in sorted(root.rglob('*')):
  rel=item.relative_to(root)
  if not item.is_file() or '__pycache__' in rel.parts or item.suffix=='.apk' or item.name.endswith('.apk.tmp'):continue
  if rel.parts[0]=='build':
   keep=rel.parts[1] in ['static_assets','upgrade_fixtures','rollback96'] or item.name in ['original96.bytes','original.dll','runtime.dll','migration97.json','ad_audit68.json','verification97.json'] or item.name.startswith('runtime_manifest_v') or item.name.endswith('97.log')
   if not keep:continue
  z.write(item,Path('egskip')/rel)
with zipfile.ZipFile(f) as z:
 assert z.testzip() is None
 for required in ['build.sh','tools/build_runtime.py','tools/check_migration97.py','assets/original.bytes','signing/egskip-v09.p12','toolchain/ecj.jar','toolchain/sdk/android-15/aapt']:assert 'egskip/'+required in z.namelist(),required
for file in [a,f]:print(file,file.stat().st_size,hashlib.sha256(file.read_bytes()).hexdigest(),flush=True)
