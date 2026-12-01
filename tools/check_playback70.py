from pathlib import Path
import subprocess,tempfile
p=Path(__file__).resolve().parents[1]
assert 'MineRoute56.chooseRecorded70(replay(c),m,world56(m),origin56())' in (p/'src/com/yuuki/egskip/MiningControl.java').read_text()
with tempfile.TemporaryDirectory(prefix='playback70-') as d:
 sources=[p/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[p/'tools/Playback70Test.java']
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,sources)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Playback70Test',str(p/'tools/fixtures70')],check=True)
