from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,json
p=Path(__file__).resolve().parents[1]
names=list(dict.fromkeys([line.split()[0] for line in (p/'build/regression80.txt').read_text().splitlines()]+['check_mine77.py','check_boundary78.py','check_pipe57.py','check_mine_background78.py','check_io78.py','check_background79.py','check_handoff80.py','check_queue80.py','check_guild_manual80.py','check_dispatch_wake80.py','check_phone81.py']))
def run(name):
 with (p/'build'/('v81_'+name[:-3]+'.log')).open('w') as out:
  r=subprocess.run([sys.executable,'tools/'+name],cwd=p,stdout=out,stderr=subprocess.STDOUT)
 result=(name,r.returncode)
 print(json.dumps(result),flush=True)
 return result
with ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(run,names))
(p/'build/regression81.txt').write_text(''.join(f'{n} {c}\n' for n,c in rows))
print('CHECKS',len(rows),'PASS',sum(c==0 for _,c in rows),'FAIL',[(n,c) for n,c in rows if c],flush=True)
sys.exit(any(c for _,c in rows))
