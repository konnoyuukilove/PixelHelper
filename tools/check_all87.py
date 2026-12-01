from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,json
p=Path(__file__).resolve().parents[1]
names="check_red87.py check_mine_roster86.py check_mine_audit85.py check_mine_progress84.py check_static_red83.py check_red83.py check_ads83.py check_presentation22.py check_mine_background78.py check_mine41.py check_mine_fill82.py check_mine40.py check_ad_rewards68.py check_phone81.py check_background79.py check_stack_prefix.py check_metadata.py check_array_types52.py check_collection69.py check_ledger30.py check_daily_extras.py check_batches82.py check_root_host.py check_crypto61.py check_io78.py check_independent_mine64.py check_scheduler67.py check_gold_native75.py check_refine76.py check_record_control53.py".split()
def run(n):
 with (p/'build'/('v87_'+n[:-3]+'.log')).open('w') as out:r=subprocess.run([sys.executable,'tools/'+n],cwd=p,stdout=out,stderr=subprocess.STDOUT)
 print(json.dumps([n,r.returncode]),flush=True);return n,r.returncode
with ThreadPoolExecutor(max_workers=4) as e:rows=list(e.map(run,names))
(p/'build/regression87.txt').write_text(''.join(f'{n} {c}\n' for n,c in rows))
print('CHECKS',len(rows),'PASS',sum(c==0 for n,c in rows),'FAIL',[(n,c) for n,c in rows if c],flush=True)
sys.exit(any(c for n,c in rows))
