from pathlib import Path
import subprocess,tempfile
p=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,str(p/'src/com/yuuki/egskip/MinePlanner.java'),str(p/'src/com/yuuki/egskip/MineReplay.java'),str(p/'tools/Groups54Test.java')],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Groups54Test'],check=True)
