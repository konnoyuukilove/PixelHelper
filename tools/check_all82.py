from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,json
p=Path(__file__).resolve().parents[1]
names=list(dict.fromkeys(['check_batches82.py','check_mine_fill82.py','check_tokens82.py','check_presentation22.py','check_mine40.py']+[line.split()[0] for line in (p/'build/regression81.txt').read_text().splitlines()]))
def run(name):
 with (p/'build'/('v82_'+name[:-3]+'.log')).open('w') as out:
  r=subprocess.run([sys.executable,'tools/'+name],cwd=p,stdout=out,stderr=subprocess.STDOUT)
 result=(name,r.returncode)
 print(json.dumps(result),flush=True)
 return result
with ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(run,names))
(p/'build/regression82.txt').write_text(''.join(f'{n} {c}\n' for n,c in rows))
print('CHECKS',len(rows),'PASS',sum(c==0 for _,c in rows),'FAIL',[(n,c) for n,c in rows if c],flush=True)
sys.exit(any(c for _,c in rows))
