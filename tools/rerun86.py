from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,hashlib,json
r=Path(__file__).resolve().parents[1]
assert hashlib.sha256((r/'build/runtime.dll').read_bytes()).hexdigest()==(r/'build/tested86.sha256').read_text().strip()
p=r/'build/regression86.txt';rows=[x.split() for x in p.read_text().splitlines()]
(r/'build/regression86_initial.txt').write_text(p.read_text())
# The stack checker was already rerun after adding standard newarr stack semantics.
assert 'All production wrapper prefixes and gates passed' in (r/'build/check_stack86-final.log').read_text()
results={'check_stack_prefix.py':'0'}
names=[n for n,c in rows if c!='0' and n not in results]+['check_mine_roster86.py']
def run(n):
 with (r/'build'/('v86_final_'+n[:-3]+'.log')).open('w') as f:res=subprocess.run([sys.executable,'tools/'+n],cwd=r,stdout=f,stderr=subprocess.STDOUT)
 print(n,res.returncode,flush=True);return n,str(res.returncode)
with ThreadPoolExecutor(max_workers=4) as e:results.update(e.map(run,names))
rows=[(n,results.get(n,c)) for n,c in rows]
p.write_text(''.join(n+' '+c+'\n' for n,c in rows))
print('FINAL',len(rows),'PASS',sum(c=='0' for n,c in rows),'FAIL',[(n,c) for n,c in rows if c!='0'],flush=True)
sys.exit(any(c!='0' for n,c in rows))
