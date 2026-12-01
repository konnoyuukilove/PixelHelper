from pathlib import Path
import subprocess,hashlib
r=Path(__file__).resolve().parents[1]
# 0.53 adds the ACK-confirmed recorder to the game patch; preserve upgrade compatibility.
import json
m=json.loads((r/'runtime_manifest.json').read_text());b=(r/'build/upgrade_fixtures/runtime_v51.bytes').read_bytes();assert hashlib.sha256(b).hexdigest() in m['known']
subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',str(r/'build/tools57-test'),str(r/'src/com/yuuki/egskip/MinePlanner.java'),str(r/'tools/ToolConservationTest.java')],check=True)
subprocess.run(['java','-cp',str(r/'build/tools57-test'),'com.yuuki.egskip.ToolConservationTest'],check=True)
print('0.53 recorder runtime accepts original 0.51 encrypted game runtime; pick-first planning policies executed against representative consecutive map updates. Native UI still requires device visual confirmation.')
