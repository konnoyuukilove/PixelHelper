from pathlib import Path
import tempfile,subprocess
p=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='gold75-') as d:
 sources=[p/'src/com/yuuki/egskip'/(n+'.java') for n in ['MinePlanner','MineReplay','MineRoute56']]+[p/'tools/Gold75Test.java']
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,sources)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Gold75Test',str(p/'tools')],check=True)
# The protocol used by current snapshots cannot supply the pet's identity/tier.
import sys
sys.path.insert(0,str(p/'toolchain/python'))
import dnfile
image=dnfile.dnPE(str(p/'build/original.dll'))
t=next(t for t in image.net.mdtables.TypeDef.rows if str(t.TypeName)=='MSG_SingleMineGridInfo')
fields={str(m.row.Name) for m in t.MethodList if str(m.row.Name).startswith('get_')}
assert fields=={'get_GridId','get_GroundType','get_PalaceType','get_ResType','get_Unlocked'},fields
print('Protocol verified: current grid snapshot contains no specific pet ID/rarity; no unsupported red-only setting exposed.')
