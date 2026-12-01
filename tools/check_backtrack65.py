from pathlib import Path
import tempfile,subprocess
r=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='backtrack65-') as d:
 sources=[r/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[r/'tools/Backtrack65Test.java']
 subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,sources)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Backtrack65Test'],check=True)
