from pathlib import Path
import subprocess,tempfile
p=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*[str(p/('src/com/yuuki/egskip/'+n+'.java')) for n in ['MinePlanner','MineReplay','MineRoute56']],str(p/'tools/PlayerRoute56Test.java')],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.PlayerRoute56Test',str(p/'tools/fixtures56/player-record.txt')],check=True)
