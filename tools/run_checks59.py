from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
p=Path(__file__).resolve().parents[1]
names=['check_recovery59.py','check_metadata.py','check_stack_prefix.py','check_root_host.py','check_route56.py','check_range58.py','check_record_control53.py','check_pipe57.py']
def run(name):
 with (p/'build'/('v59final_'+name+'.log')).open('w') as f:code=subprocess.run(['python3','tools/'+name],cwd=p,stdout=f,stderr=subprocess.STDOUT).returncode
 return name,code
with ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(run,names))
for row in rows:print(*row)
raise SystemExit(any(code for _,code in rows))
