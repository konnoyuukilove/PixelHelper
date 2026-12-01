from pathlib import Path
import tempfile,subprocess
p=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='replay77-') as d:
 sources=[p/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[p/'tools/Playback77Test.java']
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,sources)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Playback77Test',str(p/'tools/fixtures77')],check=True)
