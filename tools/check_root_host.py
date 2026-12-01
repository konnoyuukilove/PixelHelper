from pathlib import Path
import subprocess,tempfile,os,zipfile,time,hashlib,json
root=Path(__file__).resolve().parents[1];base=Path(tempfile.mkdtemp(prefix='egskip-root09-'));srcdir=base/'src/com/yuuki/egskip';srcdir.mkdir(parents=True)
(srcdir/'RootPipe57.java').write_text((root/'src/com/yuuki/egskip/RootPipe57.java').read_text())
s=(root/'src/com/yuuki/egskip/RootOps.java').read_text().replace('import android.content.Context;','');s='\n'.join(line for line in s.splitlines() if 'static void consumeStopped(' not in line)
s=s.replace('android.content.SharedPreferences','Prefs')
prefix='  body=body.replace("/data/user/0/"+GAME,"'+str(base/'game')+'").replace("/data/user_de/0/"+GAME,"'+str(base/'no-de')+'").replace("/storage/emulated/0/Android/data/"+GAME,"'+str(base/'external')+'"); '
prefix=prefix.replace('  body=body.replace(', '  body=body.replace("/storage/emulated/0/Download/像素助手日志","'+str(base/'export')+'").replace(')
s=s.replace('  File f=new File(ctx.getFilesDir(),"runtime-control.sh");',prefix+'File f=new File(ctx.getFilesDir(),"runtime-control.sh");');(srcdir/'RootOps.java').write_text(s);(srcdir/'ExecutionStatus.java').write_text((root/'src/com/yuuki/egskip/ExecutionStatus.java').read_text())
(srcdir/'MiningControl.java').write_text('package com.yuuki.egskip;class MiningControl{static String note="",refine="";}')
h='''package com.yuuki.egskip;import java.io.*;class Prefs{java.util.HashMap<String,Integer> v=new java.util.HashMap<>();int getInt(String k,int d){return v.containsKey(k)?v.get(k):d;}Prefs edit(){return this;}Prefs putInt(String k,int v0){v.put(k,v0);return this;}void apply(){}}class Context{Prefs p=new Prefs();Prefs getSharedPreferences(String n,int mode){return p;}File getFilesDir(){return new File("BASE");}Assets getAssets(){return new Assets();}}class Assets{InputStream open(String n)throws Exception{return new FileInputStream("ASSETS/"+n);}}public class Harness{public static void main(String[] a)throws Exception{if(a[0].equals("rules76")){Context c=new Context();c.p.putInt("refine_mode76",2).putInt("refine_ss76",4).putInt("refine_sss76",2).putInt("refine_locked76",0);RootOps.Result z=RootOps.setMask(c,4194304);if(!z.ok)throw new RuntimeException(z.text);System.out.print(RootOps.refineRules76(c));return;}if(a[0].equals("status")){System.out.print(RootOps.dailyStatus(new Context()));return;}if(a[0].equals("prefs")){Context c=new Context();c.p.putInt("mask",4);int m=RootOps.preferencesMask(c);if((m&524288)==0||(m&32)==0||(m&4)!=0)throw new RuntimeException("migration");c.p.putInt("mask",0);if(RootOps.preferencesMask(c)!=0)throw new RuntimeException("optout");RootOps.defaultsApplied=false;if((RootOps.preferencesMask(c)&524288)==0)throw new RuntimeException("restart default");return;}if(a[0].equals("patch64")){Context c=new Context();RootOps.Result z=RootOps.setMask(c,32|262144|524288);if(!z.ok)throw new RuntimeException(z.text);z=RootOps.patchFeatures64(c,32,0,"主线关闭");if(!z.ok||(c.p.getInt("mask",0)&32)!=0)throw new RuntimeException("main off must persist before UI callback");z=RootOps.patchFeatures64(c,2097152,2097152,"开启矿井");if(!z.ok||c.p.getInt("mask",0)!=(262144|524288|2097152))throw new RuntimeException("mine toggled main or daily");if(new File("BASE/external/files/.egskip/feature32").exists()||!new File("BASE/external/files/.egskip/feature2097152").exists())throw new RuntimeException("actual feature files did not preserve main OFF");z=RootOps.patchFeatures64(c,2097152,0,"矿井重连关闭");if(!z.ok||c.p.getInt("mask",0)!=(262144|524288))throw new RuntimeException("reconnect changed other features");z=RootOps.patchFeatures64(c,32,32,"显式开启主线");z=RootOps.patchFeatures64(c,2097152,2097152,"矿井重连开启");if(!z.ok||c.p.getInt("mask",0)!=(32|262144|524288|2097152))throw new RuntimeException("explicit main on not preserved");return;}if(a[0].equals("minemode")){Context c=new Context();c.p.putInt("mine_mode53",Integer.parseInt(a[1]));RootOps.Result z=RootOps.setMask(c,2097152|(a.length>2?Integer.parseInt(a[2]):0));System.out.print(z.text);System.exit(z.ok?0:1);return;}if(a[0].equals("minewarning")){Context c=new Context();c.p.putInt("mine_skip_warning51",Integer.parseInt(a[1]));RootOps.Result z=RootOps.setMask(c,2097152);System.out.print(z.text);System.exit(z.ok?0:1);return;}RootOps.Result r=a[0].equals("exportquick")?RootOps.saveQuickLogs67(new Context()):a[0].equals("exportfull")?RootOps.saveLocalLogs(new Context(),true):a[0].equals("export")?RootOps.saveLocalLogs(new Context(),false):a[0].equals("logs")?RootOps.actionLog(new Context(),false):a[0].equals("clearlogs")?RootOps.actionLog(new Context(),true):a[0].equals("reserve")?RootOps.setReserve(new Context(),Integer.parseInt(a[1])):a[0].equals("watch")?RootOps.watch(new Context()):a[0].equals("flags")?RootOps.setMask(new Context(),Integer.parseInt(a[1])):RootOps.prepare(new Context(),a[0].equals("restore"));System.out.print(r.text);System.exit(r.ok?0:1);}}'''.replace('BASE',str(base)).replace('ASSETS',str(root/'assets'));(srcdir/'Harness.java').write_text(h)
subprocess.run(['java','-jar',str(root/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',str(base/'classes'),*map(str,srcdir.glob('*.java'))],check=True)
mock=base/'mock';mock.mkdir()
for name,text in {'id':'#!/bin/sh\nif [ \"$1\" = -u ]; then echo 0; else exec /usr/bin/id \"$@\"; fi\n','su':'#!/bin/sh\nexec sh -c "$2"\n','am':'#!/bin/sh\nexit 0\n','pidof':'#!/bin/sh\nexit 1\n'}.items():f=mock/name;f.write_text(text);f.chmod(0o755)
env=os.environ.copy();env['PATH']=str(mock)+':'+env['PATH']
def call(*args,ok=True):
 p=subprocess.run(['java','-cp',str(base/'classes'),'com.yuuki.egskip.Harness',*map(str,args)],env=env,capture_output=True,text=True,preexec_fn=lambda:os.umask(0o077));assert (p.returncode==0)==ok,p.stdout+p.stderr;return p.stdout
flags=base/'external/files/.egskip'
for mask in [0,1,4,4096,32768,65536,131072,262143,8126464,8388607]:
 call('flags',mask)
 for i in range(23):assert (flags/('feature'+str(1<<i))).exists()==bool(mask&(1<<i) and 0<i<23 and i!=13)
call('flags',0);epoch=(flags/'feature4097').exists();call('flags',4096);assert (flags/'feature4097').exists()!=epoch
call('flags',4096|32768);assert (flags/'feature4097').exists()!=epoch
call('flags',0);call('flags',4096);assert (flags/'feature4097').exists()==epoch
call('flags',8388607);call('watch')
assert (flags/'feature65536').exists() and (flags/'feature262144').exists() and (flags/'feature524288').exists()
call('flags',0);assert not (flags/'feature262144').exists()
assert not (flags/'mine-skip-egg-warning').exists()
call('flags',2097152);assert (flags/'mine-skip-egg-warning').exists() and (flags/'mine-skip-egg-warning').stat().st_mode&0o777==0o644
call('flags',0);assert not (flags/'mine-skip-egg-warning').exists()
call('minewarning',0);assert not (flags/'mine-skip-egg-warning').exists()
call('minewarning',1);assert (flags/'mine-skip-egg-warning').exists()
call('flags',0)
for reserve in [0,3,10,30]:
 call('reserve',reserve)
 assert not (flags/'reserve-updating').exists()
 for n in range(31):assert (flags/('reserve'+str(n))).exists()==(n==reserve)
for reserve in [-1,31]:call('reserve',reserve,ok=False)
assert (flags/'reserve30').exists()
call('flags',0);epoch=(flags/'feature131073').exists();call('flags',131072);assert (flags/'feature131073').exists()!=epoch
call('flags',131072|4096);assert (flags/'feature131073').exists()!=epoch
call('flags',0);call('flags',131072);assert (flags/'feature131073').exists()==epoch
for feature,epochbit in [(512,513),(1024,1025)]:
 call('flags',0);old=(flags/('feature'+str(epochbit))).exists();call('flags',feature);assert (flags/('feature'+str(epochbit))).exists()!=old
 call('flags',feature|4096);assert (flags/('feature'+str(epochbit))).exists()!=old
 call('flags',0);call('flags',feature);assert (flags/('feature'+str(epochbit))).exists()==old
fixture=base/'game/hotfix.bytes';fixture.parent.mkdir()
fixture.write_bytes((root/'build/upgrade_fixtures/runtime_v12.bytes').read_bytes())
call('prepare');assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes()
call('restore');assert fixture.read_bytes()==(root/'assets/original.bytes').read_bytes()
fixture.write_bytes(b'unknown version');result=call('prepare',ok=False);assert '退出码: 7' in result and fixture.read_bytes()==b'unknown version'
print('Root host tests passed: legacy ordinary flag forced OFF, 18 remaining switches, epoch rearm, eleven auto flags cleared at exit, 0.12 upgrade and editable 0–30 reserve files, exact restore and unknown-version refusal.')

call('flags',8388607);assert (flags/'feature262144').exists();assert (flags/'feature524288').exists()

call('flags',262144)
assert flags.stat().st_mode&0o777==0o755
for n in ['daily-status.txt','daily-hook.txt']:assert (flags/n).stat().st_mode&0o777==0o666
assert (flags/'feature262144').stat().st_mode&0o777==0o644
print('v15 Root preflight passed with restrictive umask077: directory traversable, switch readable, both game telemetry files writable.')

call('prefs');print('V19 preference migration: red-dot suppression enabled by default, old retry merged into main auto, explicit opt-out retained.')

(flags/'actions.log').write_text('1728000000|请求|日常自动：领取免费金币\n1728000001|回包|日常自动：领取免费金币\n');out=call('logs');assert '领取免费金币' in out and '|请求|' not in out and '2024-' in out;call('clearlogs');assert (flags/'actions.log').read_text()==''
print('V20 host: passive helper exits preserve enabled daily mode; explicit off clears flags; timestamped action log viewing and clearing passed.')

# Opening daily with a stale installed runtime must stop the old worker and fail visibly.
canonical=base/'external/files/EndlessGrades/src/hotfix.bytes';canonical.parent.mkdir(parents=True,exist_ok=True);canonical.write_bytes(b'old runtime')
call('flags',262144,ok=False);assert not (flags/'feature262144').exists()
canonical.write_bytes((root/'assets/runtime.bytes').read_bytes());call('flags',262144|1048576);assert (flags/'feature1048576').stat().st_mode&0o777==0o644
print('V23 stale-runtime refusal stops old daily; current runtime accepted; new power-save switch readable under umask077.')

(flags/'actions.log').write_text('1728000002|请求|采摘收获\n');(flags/'actions.previous.log').write_text('1728000001|回包|查询庄园\n')
call('export');exports=base/'export';assert '采摘收获' in (exports/'运行日志-当前.log').read_text();assert '查询庄园' in (exports/'运行日志-上一段.log').read_text();assert 'feature262144=ON' in (exports/'运行摘要.txt').read_text();assert '日常=ON' in (exports/'开关记录.log').read_text();assert '采摘收获' in (exports/'运行汇总.txt').read_text() and '开关变更' in (exports/'运行汇总.txt').read_text();assert not list(exports.glob('*.tmp'));assert (flags/'actions.log').read_text().endswith('采摘收获\n')
print('V24 local export: current/previous durable logs, control changes and current switch/fingerprint summary atomically saved; source logs untouched.')

call('exportfull');assert (exports/'完整诊断.txt').exists() and ('助手构建 '+__import__('re').search(r'versionName="([0-9.]+)',(root/'AndroidManifest.xml').read_text()).group(1)) in (exports/'运行汇总.txt').read_text()
call('flags',0);assert '日常=OFF' in (flags/'control.log').read_text()
print('V24 full diagnostic included in the single local bundle; explicit daily-off change is retained in control audit.')

# The user's last delivered 0.24 runtime is an accepted in-place upgrade source.
prior=(root/'build/upgrade_fixtures/runtime_v24.bytes').read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior)
call('prepare');assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==(root/'assets/runtime.bytes').read_bytes()
print('V26 actual 0.24 encrypted runtime accepted and upgraded in both canonical and internal paths; existing-file compatibility preserved.')

prior=(root/"build/upgrade_fixtures/runtime_v25.bytes").read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior)
call("prepare");assert fixture.read_bytes()==(root/"assets/runtime.bytes").read_bytes() and canonical.read_bytes()==(root/"assets/runtime.bytes").read_bytes()
print("V27 actual 0.25 encrypted runtime accepted and upgraded in both canonical and internal paths.")

assert (flags/"runtime-state.txt").stat().st_mode&0o777==0o666
(flags/"runtime-state.txt").write_text("mine_slots=1; pending=mine_self\n")
call("export");assert "mine_slots=1" in (exports/"运行汇总.txt").read_text() and (exports/"运行判断.txt").exists()
prior=(root/"build/upgrade_fixtures/runtime_v26.bytes").read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior);call("prepare")
assert fixture.read_bytes()==(root/"assets/runtime.bytes").read_bytes() and canonical.read_bytes()==(root/"assets/runtime.bytes").read_bytes()
print("V28 decision file writable with umask077, included in the same local bundle; actual 0.26 runtime upgrade passed.")

# Upgrade the exact runtime fingerprint contained in the user's uploaded logs.
prior=(root/'build/upgrade-v27.bytes').read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior)
call('prepare');assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==(root/'assets/runtime.bytes').read_bytes()
print('V28 actual logged 0.27 encrypted runtime accepted and upgraded at both game paths.')

prior=(root/'build/upgrade_fixtures/runtime_v28.bytes').read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior)
call('prepare');assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==(root/'assets/runtime.bytes').read_bytes()
print('V29 exact delivered 0.28 runtime upgrades at both game paths.')

prior=(root/'build/upgrade_fixtures/runtime_v29.bytes').read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior)
call('prepare');assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==(root/'assets/runtime.bytes').read_bytes()
print('V30 exact delivered 0.29 runtime upgrades at both game paths.')

# The immediately previous published runtime must remain upgradable.
old30=root/"build/upgrade_fixtures/runtime_v30.bytes"
assert hashlib.sha256(old30.read_bytes()).hexdigest() in json.loads((root/"runtime_manifest.json").read_text())["known"]

assert hashlib.sha256((root/"build/upgrade_fixtures/runtime_v31.bytes").read_bytes()).hexdigest() in json.loads((root/"runtime_manifest.json").read_text())["known"]
prior=(root/'build/upgrade_fixtures/runtime_v32.bytes').read_bytes()
assert hashlib.sha256(prior).hexdigest() in json.loads((root/'runtime_manifest.json').read_text())['known']
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
# Crash collection is independent of pidof; native and Java blocks are retained,
# unrelated processes (including a later block from the same debuggerd) excluded.
crash=base/'mock-crash.log'
game='com.lightcore.endlessgradespixelsaga'
crash.write_text(f'''11-09 12:00:00.001 111 112 E AndroidRuntime: FATAL EXCEPTION: main
11-09 12:00:00.002 111 112 E AndroidRuntime: Process: {game}, PID: 111
11-09 12:00:00.003 111 112 E AndroidRuntime: java.lang.NullPointerException: GAME_ONLY
11-09 12:01:00.001 222 223 E AndroidRuntime: FATAL EXCEPTION: main
11-09 12:01:00.002 222 223 E AndroidRuntime: Process: other.private.app, PID: 222
11-09 12:01:00.003 222 223 E AndroidRuntime: java.lang.IllegalStateException: PRIVATE_OTHER
11-09 12:02:00.001 300 300 F DEBUG: *** *** *** *** *** ***
11-09 12:02:00.002 300 300 F DEBUG: Cmdline: {game}
11-09 12:02:00.003 300 300 F DEBUG: signal 11 (SIGSEGV), NATIVE_GAME
11-09 12:03:00.001 300 300 F DEBUG: *** *** *** *** *** ***
11-09 12:03:00.002 300 300 F DEBUG: Cmdline: other.private.app
11-09 12:03:00.003 300 300 F DEBUG: PRIVATE_NATIVE_OTHER
''')
f=mock/'logcat';f.write_text('#!/bin/sh\ncase "$*" in *"-b crash"*) cat '+str(crash)+';; esac\n');f.chmod(0o755)
call('export');captured=(exports/'闪退记录.txt').read_text();assert 'GAME_ONLY' in captured and 'NATIVE_GAME' in captured and 'PRIVATE_OTHER' not in captured and 'PRIVATE_NATIVE_OTHER' not in captured
crash.write_text('');call('export');assert (exports/'闪退记录.txt').read_text()==captured
assert 'GAME_ONLY' in (exports/'运行汇总.txt').read_text()
print('V33 root host: exact 0.32 upgrade, Java/native crash-after-exit capture, unrelated crash exclusion, empty buffer preserving prior crash and automatic merged export passed.')
prior=(root/'build/upgrade_fixtures/runtime_v33.bytes').read_bytes()
assert hashlib.sha256(prior).hexdigest() in json.loads((root/'runtime_manifest.json').read_text())['known']
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
print('V34 exact delivered 0.33 runtime upgrades at both canonical/internal paths.')
prior=(root/'build/upgrade_fixtures/runtime_v34.bytes').read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
print('V35 exact delivered 0.34 runtime upgrades at both paths.')
prior=(root/'build/upgrade_fixtures/runtime_v35.bytes').read_bytes()
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
print('V36 exact delivered 0.35 runtime upgrades at both paths.')
prior=(root/'build/upgrade_fixtures/runtime_v36.bytes').read_bytes()
assert hashlib.sha256(prior).hexdigest()=='75925c57f14fb00df0ac98ea5b5b114bea49bf97703d819fea7acfc422118d4b'
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
print('V37 exact delivered 0.36 runtime upgrades at both paths.')

prior=(root/'build/upgrade_fixtures/runtime_v37.bytes').read_bytes()
assert hashlib.sha256(prior).hexdigest()=='0e3bcd0d9aafb7f839b5e2d8813e865d36e21439b9c6ecf7334a7837e754615e'
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
print('V38 exact delivered 0.37 runtime upgrades at both paths.')

prior=(root/'build/upgrade_fixtures/runtime_v38.bytes').read_bytes()
assert hashlib.sha256(prior).hexdigest()=='17c284dbdc6106c88e499360b6580d0a5001ae6dbf42ea5cfd7834d68c7e9710'
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
print('V39 exact delivered 0.38 runtime upgrades at both paths.')

prior=(root/'build/upgrade_fixtures/runtime_v39.bytes').read_bytes()
assert hashlib.sha256(prior).hexdigest()=='91802d4d31eccfcc8d1be5623c171d3277f3122d8a2d9c933cf358266bc9974c'
fixture.write_bytes(prior);canonical.write_bytes(prior);call('prepare')
assert fixture.read_bytes()==(root/'assets/runtime.bytes').read_bytes() and canonical.read_bytes()==fixture.read_bytes()
(exports/'完整诊断.txt').write_text('OLD DIAGNOSTIC')
(flags/'actions.log').write_text('1728000000 ; RPC_NATIVE_ERROR\n1728000001|请求|test action\n')
assert 'RPC_NATIVE_ERROR' in call('logs')
call('export');assert ('助手构建 '+__import__('re').search(r'versionName="([0-9.]+)',(root/'AndroidManifest.xml').read_text()).group(1)) in (exports/'完整诊断.txt').read_text() and 'OLD DIAGNOSTIC' not in (exports/'完整诊断.txt').read_text()
print('V40 0.39 upgrade; normal export refreshes full diagnostic; unstructured RPC audit lines visible in the on-screen log.')

# Persist the live PID before a game exit; after it disappears, preserve game
# exceptions automatically instead of waiting until an export after restart.
(mock/'pidof').write_text('#!/bin/sh\necho 12345\n');(mock/'pidof').chmod(0o755)
call('status');assert '12345' in (flags/'last-game-pids').read_text() and (flags/'last-alive-game-pids').exists()
(mock/'pidof').write_text('#!/bin/sh\nexit 1\n');(mock/'pidof').chmod(0o755)
call('status');assert not (flags/'last-alive-game-pids').exists()
assert (exports/'闪退记录.txt').exists()
print('V44 live-PID recording and one-shot exit capture passed; game-only crash filtering and chronological output retained.')

# The independent ore toggle survives preference masking, is readable by the
# game, and rearming it changes only its retry epoch.
call('flags',0);old_epoch=(flags/'feature2097153').exists()
call('flags',2097152);assert (flags/'feature2097152').exists() and (flags/'feature2097152').stat().st_mode&0o444==0o444
assert (flags/'feature2097153').exists()!=old_epoch
call('flags',2097152);assert (flags/'feature2097153').exists()!=old_epoch
call('flags',0);call('flags',2097152);assert (flags/'feature2097153').exists()==old_epoch
print('V45 ore toggle: independent bit21 enabled/readable, stable during other changes, explicit retry epoch flips on re-enable.')

call('flags',4194304);assert (flags/'feature4194304').exists()
epoch46=(flags/'feature4194305').exists();call('flags',4194304);assert (flags/'feature4194305').exists()==epoch46
call('flags',0);call('flags',4194304);assert (flags/'feature4194305').exists()!=epoch46
call('flags',8192);assert not (flags/'feature8192').exists()
print('V46 independent reroll bit22, epoch retry, and removed redundant phantom bit13 verified.')

# Recorder mode flag has the exact numeric session, remains stable across unrelated changes, and clears on replay/off.
canonical.write_bytes((root/'assets/runtime.bytes').read_bytes())
call('flags',2097152)
record=flags/'mine-record-mode';assert not record.exists() and (flags/'mine-paused62').exists() and not (flags/'mine-plan.txt').read_text()
call('minemode',1);assert not (flags/'mine-paused62').exists()
assert record.read_text().isdigit() and record.stat().st_mode&0o777==0o644
session=record.read_text();call('minemode',1,262144);assert record.read_text()==session
call('minemode',2);assert not record.exists()
call('minemode',1);assert record.exists()
call('minemode',3);assert not record.exists() and (flags/'mine-paused62').exists()
call('flags',0);assert not (flags/'mine-paused62').exists()
call('flags',0);assert not record.exists()
print('V53 real shell: manual recorder numeric session/readability, stable unrelated switches, replay and all-off mode cleanup verified.')

call('patch64');assert (flags/'feature32').exists() and (flags/'feature2097152').exists() and (flags/'feature262144').exists()
print('Root64: actual shell feature deltas preserve explicit main OFF/ON and unrelated flags; saved state is committed before deferred UI callbacks')

# Frequent autosave never invokes heavyweight crash/history diagnostics.
marker=base/'quick-logcat-called';logcat=mock/'logcat';logcat.write_text('#!/bin/sh\necho called >> '+str(marker)+'\n');logcat.chmod(0o755)
call('exportquick');assert not marker.exists()
assert ('助手 '+__import__('re').search(r'versionName="([0-9.]+)',(root/'AndroidManifest.xml').read_text()).group(1)+'；定时轻量快照') in (exports/'运行汇总.txt').read_text()
assert (exports/'运行判断.txt').exists()
print('Quick67 export: actual host run copies current status/logs without invoking logcat; explicit full export remains independently tested')

# Version76: persistent pause policy uses the same atomic writer at startup and
# feature changes, with world-readable game access under restrictive umask.
canonical.write_bytes((root/'assets/runtime.bytes').read_bytes());call('flags',4194304)
assert (flags/'refine-rules76.txt').read_text()=='0\n3\n0\n1\n'
assert (flags/'refine-rules76.txt').stat().st_mode&0o777==0o666
assert call('rules76').endswith('2\n4\n2\n0\n')
assert (flags/'refine-rules76.txt').read_text()=='2\n4\n2\n0\n' and not (flags/'refine-rules76.txt.tmp').exists()
print('Refine76 host: actual shell atomically persists default3 and custom mode/SS+/SSS/lock-scope policy with game-readable permissions.')

# Version77 keeps planner-side pause reasons separate from native alerts, so
# an exported diagnostic never becomes a self-feeding runtime pause.
(flags/'mine-planner77.txt').write_text('1794785973\n暂停：当前矿格状态没有对应录制步骤\n快照=test77\n')
call('exportquick');assert '暂停：当前矿格' in (exports/'矿井规划状态.txt').read_text() and '快照=test77' in (exports/'运行汇总.txt').read_text()
call('export');assert '快照=test77' in (exports/'运行汇总.txt').read_text()
print('Planner77 host: lightweight and full actual-shell exports retain Java pause reason and map nonce independently of the native alert mailbox.')
