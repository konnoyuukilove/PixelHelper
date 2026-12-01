from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1];m=json.loads((root/'runtime_manifest.json').read_text());p=root/'src/com/yuuki/egskip/RootOps.java';s=p.read_text();s=re.sub(r'static String\[\] KNOWN=.*?;', 'static String[] KNOWN={'+','.join('"'+v+'"' for v in m['known'])+'};',s);s=re.sub(r'ORIGINAL="[a-f0-9]+"','ORIGINAL="'+m['original']+'"',s);s=re.sub(r'RUNTIME="[a-f0-9]+"','RUNTIME="'+m['runtime']+'"',s);p.write_text(s)

version=re.search(r'versionName="([0-9.]+)',(root/"AndroidManifest.xml").read_text()).group(1)
s=p.read_text();s=re.sub(r'BUILD_VERSION="[^"]+"','BUILD_VERSION="'+version+'"',s);p.write_text(s)
