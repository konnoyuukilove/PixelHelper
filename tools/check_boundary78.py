from pathlib import Path
import tempfile,subprocess
p=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 sources=[p/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[p/'tools/Boundary78Test.java']
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,sources)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Boundary78Test'],check=True)
