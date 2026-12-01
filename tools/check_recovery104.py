from pathlib import Path
import subprocess,tempfile
r=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='recovery104-') as d:
 files=[r/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[r/'tools/Recovery104Test.java']
 subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,files)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Recovery104Test',str(r/'tools/fixtures104')],check=True)
