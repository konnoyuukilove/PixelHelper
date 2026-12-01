from pathlib import Path
import zipfile,json,hashlib,re
p=Path(__file__).resolve().parents[1];m=json.loads((p/'runtime_manifest.json').read_text())
h=lambda data:hashlib.sha256(data).hexdigest()
stable=(p/'assets/stable57.bytes').read_bytes();assert h(stable)==m['runtime']=='a7e4bea53a2c8578d739308231efc685aa32eb0924fa81be90dc24e2f1a0a053'
assert m['recovery59']['withdrawn_runtime'] in m['known']
assert 'scheduler58.py' not in (p/'tools/build_runtime.py').read_text()
with zipfile.ZipFile(p/'build/final59-signed.apk') as z:
 assert z.read('assets/runtime.bytes')==stable
 assert m['runtime'].encode() in z.read('classes.dex')
 assert m['recovery59']['withdrawn_runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(__import__('io').BytesIO(z.read('assets/developer_source.zip'))) as src:
  for n in ['RootOps','MainActivity','MineRoute56','MiningControl','RootPipe57','OverlayService']:
   name='src/com/yuuki/egskip/'+n+'.java';assert src.read(name)==(p/name).read_bytes(),name
assert 'select_stable59.py' in (p/'build.sh').read_text()
print('Recovery59: APK payload byte-identical to stable 0.57; withdrawn 0.58 accepted for replacement; source/DEX hashes and default fixed-runtime build verified')
