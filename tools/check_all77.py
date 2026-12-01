from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
p=Path(__file__).resolve().parents[1]
names=[line.split()[0] for line in (p/'build/regression76.txt').read_text().splitlines()]+['check_mine77.py']
def run(name):
 with (p/'build'/('v77_'+name[:-3]+'.log')).open('w') as out:r=subprocess.run([sys.executable,'tools/'+name],cwd=p,stdout=out,stderr=subprocess.STDOUT)
 return name,r.returncode
with ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(run,names))
(p/'build/regression77.txt').write_text(''.join(f'{name} {code}\n' for name,code in rows))
print('CHECKS',len(rows),'PASS',sum(c==0 for _,c in rows),'FAIL',[(n,c) for n,c in rows if c])
