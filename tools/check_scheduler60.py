from check_daily import *
N=1728000000
D=N+3600
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s,now=N,extra=None,top=None,**kw):
 for k in ['quick_check','friend_check','afk_check','coin20_at']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+600)
 return run(ON,store=s,now=now,extra=extra,top=top,**kw)
# Reproduce the delivered version's empty-active recurrent owner surviving timeout.
s=S(pending='farm_data',sent=N-16,serial_family47='farm_data',serial_lane47=1,serial_started47=N-16,worker_phase=1,manor_check46=N,phase=2)
a,s=tick(s);assert not a and s[K('pending')]=='' and s[K('serial_family47')]=='',s
assert s[K('cool58_farm_data')]==str(N+60)
s[K('service_turn')]='4';a,s=tick(s,now=N+1);assert a and s[K('pending')]=='task_data',a
# Cooldown must survive further visits and not prevent a different family.
s=S(cool58_farm_data=N+60,service_turn=1,worker_phase=0,phase=2,manor_check46=N)
a,s=tick(s,now=N+10);assert all('38401' not in n for n,_ in a) and s[K('cool58_farm_data')]==str(N+60)
# A growing cat contract is not a barrier in front of both daily shops.
s=S(service_turn=1,worker_phase=2,cat_due27=N+7200,manor_check46=N)
a,s=tick(s);assert not a and s[K('worker_phase')]=='4',a
s[K('service_turn')]='1';a,s=tick(s,now=N+1);assert a and a[0][0].endswith('36401') and s[K('town_expect')]=='4',a
# Already scanned growing plots wait; a due harvest remains independently scheduled.
s=S(service_turn=1,worker_phase=0,farm_next58=N+300,cat_due27=N+100,manor_check46=N)
a,s=tick(s);assert all('38401' not in n for n,_ in a) and s[K('worker_phase')]=='4',a
# Without a trustworthy server reset clock, don't pretend daily completion;
# do suppress repeated empty month queries for one hour.
s=S(service_turn=4,phase=1,seen30_month=N,seen_reset30_month=0,manor_check46=N)
a,s=tick(s,extra={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}})
assert K('done30_month')+' ; 42' not in s and s[K('retry30_month')]==str(N+3600)
s=S(service_turn=4,phase=0,cycle_at=0,manor_check46=N+100,retry30_month=N+3600);a,s=tick(s,now=N+100);assert all(n!='C2M_GetMonthSignUpDataRequest_34701' for n,_ in a) and s[K('phase')]=='2',a
# Confirmed completion remains persisted until the real server-day endpoint.
s=S(service_turn=4,phase=1,seen30_month=N,seen_reset30_month=D,manor_check46=N);s[K('reset30')+' ; 42']=str(D)
a,s=tick(s,extra={'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}});assert s[K('done30_month')+' ; 42']==str(D)
# Daily cadence remains native. Version74 adds one explicitly gated mining-only continuation.
import ctypes
old_cipher=(r/'assets/stable57.bytes').read_bytes();lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p]
buf=ctypes.create_string_buffer(old_cipher,len(old_cipher));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(old_cipher)//4,key)
old=dnfile.dnPE(data=buf.raw[:-4]);prior=json.loads((r/'build/runtime_manifest_v57.json').read_text())
read=lambda image,at:read_method_body_from_bytes(image.get_data(at,1000000))
ob=read(old,prior['helpers'][0]['rva']);nb=read(p,manifest['helpers'][0]['rva'])
assert prior['helpers'][0]['token']==manifest['helpers'][0]['token'], 'existing callback token identity preserved'
oldrow=next(x for x in prior['methods'] if x['original_rva']==0x8f0fc);ob=read(old,oldrow['new_rva']);nb=read(p,rows[0x8f0fc]['new_rva'])
count_timeout=lambda body:sum(i.opcode.name in ['call','callvirt'] and getattr(i.operand,'value',0)==0x06004eee for i in body.instructions)
assert count_timeout(nb)==count_timeout(ob)+1, 'exactly one mining-only queue site added'
mine74=(r/'tools/mine_speed74.py').read_text();assert 'mine_enabled74' in mine74 and 'ore_auto48(a)' in mine74 and 'daily14()' not in mine74
assert 'core=mining_core74(daily14())' in (r/'tools/build_runtime.py').read_text()
source=(r/'tools/build_runtime.py').read_text();fixes=(r/'tools/daily_fixes60.py').read_text()
assert 'pump_loop58' not in source and 'scheduler58.py' not in source and '06004eee' not in fixes
assert manifest['daily60']['periodic_pump'] is False
print('Scheduler60: timeout release/cooldown, cat-wait shops, farm scan deadlines, hourly uncertain completion, persisted daily completion; daily cadence preserved; one gated mining-only queue site and stable callback token verified (mine behavior covered by check_speed74)')
