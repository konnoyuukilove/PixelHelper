from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
r=Path(__file__).resolve().parents[1]
checks=['check_recurring26.py', 'check_stack_prefix.py', 'check_daily23.py', 'check_continuous20.py', 'check_adventure18.py', 'check_activity25.py', 'check_daily_extras.py', 'check_manor.py', 'check_daily19.py', 'check_quiet21.py', 'check_fast_loops.py', 'check_dispatch_operations.py', 'check_presentation22.py', 'check_power23.py', 'check_metadata.py', 'check_root_host.py', 'check_continuous27.py', 'check_activity_claim27.py', 'check_v09.py', 'check_reconcile28.py', 'check_logfix29.py', 'check_ledger30.py', 'check_phantom31.py', 'check_latency32.py', 'check_battle32.py', 'check_stability34.py', 'check_crash35.py', 'check_background36.py', 'check_mine38.py', 'check_arena39.py', 'check_mine40.py', 'check_mine41.py','check_mine43.py','check_status42.py','check_result_shop45.py','check_serial_manor47.py','check_ore48.py','check_refine49.py','check_calibration50.py','check_array_types52.py','check_repairs53.py','check_dispatch54.py','check_mining55.py','check_descent56.py','check_tool_conservation57.py','check_record53.py','check_record_control53.py','check_groups54.py','check_mining_manor54.py','check_bargain55.py','check_route56.py','check_resume56.py','check_pipe57.py','check_scheduler60.py','check_range58.py','check_crypto61.py','check_mine_lock62.py','check_mine_main63.py','check_independent_mine64.py','check_backtrack65.py','check_fertilizer66.py','check_scheduler67.py','check_ad_rewards68.py','check_collection69.py']
def run(n):
 with (r/'build'/('v69final_'+n+'.log')).open('w') as f:rc=subprocess.run(['python','tools/'+n],cwd=r,stdout=f,stderr=subprocess.STDOUT).returncode
 return n,rc
with ThreadPoolExecutor(max_workers=8) as pool:results=list(pool.map(run,checks))
for n,rc in results:print(n,rc,flush=True)
raise SystemExit(any(rc for _,rc in results))
