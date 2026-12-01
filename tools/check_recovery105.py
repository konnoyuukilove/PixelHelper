from pathlib import Path
import subprocess,tempfile
r=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='recovery105-') as d:
 files=[r/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[r/'tools/Recovery105Test.java']
 subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,files)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Recovery105Test',str(r/'tools')],check=True)
