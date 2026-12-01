from pathlib import Path
import zipfile
root=Path(__file__).resolve().parents[1]
with zipfile.ZipFile(root/'assets/developer_source.zip','w',zipfile.ZIP_DEFLATED) as z:
 for name in ['VERIFY_1.07.md','VERIFY_1.06.md','VERIFY_1.05.md','VERIFY_1.04.md','VERIFY_1.03.md','VERIFY_1.02.md','VERIFY_1.01.md','VERIFY_1.00.md','VERIFY_0.99.md','VERIFY_0.98.md','VERIFY_0.97.md','README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh','VERIFY_0.78.md','VERIFY_0.79.md','VERIFY_0.80.md','VERIFY_0.81.md','VERIFY_0.82.md','VERIFY_0.83.md','VERIFY_0.84.md','VERIFY_0.85.md','VERIFY_0.86.md','VERIFY_0.87.md','VERIFY_0.88.md','VERIFY_0.89.md']:z.write(root/name,name)
 for folder in ['src','tools','res']:
  for f in (root/folder).rglob('*'):
   if f.is_file() and '__pycache__' not in str(f) and f.name not in ['ui09.py','upgrade09.py','ui10.py','upgrade10.py','upgrade11.py','integrate_daily.py']:z.write(f,f.relative_to(root))
 for f in (root/'build').glob('runtime_manifest_v*.json'):z.write(f,f.relative_to(root))
