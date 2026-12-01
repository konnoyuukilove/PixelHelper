from pathlib import Path
import tempfile,subprocess
p=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='mining74-') as d:
 sources=[p/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[p/'tools/Playback74Test.java']
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,sources)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Playback74Test',str(p/'tools')],check=True)
s=(p/'src/com/yuuki/egskip/MiningControl.java').read_text()
assert 'p.note.contains("当前矿格状态没有对应录制步骤")' in s
assert 'stablePause57(p.note+":"+MineReplay.shape(m,true)' in s
print('Transient mismatches are debounced against terrain state; changing tool settlement restarts the stable window.')
