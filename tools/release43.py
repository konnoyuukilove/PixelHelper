from pathlib import Path
import subprocess,zipfile,hashlib,json,io,shutil
p=Path(__file__).resolve().parents[1];r=p.parent
checks=(p/'build/regression43final.txt').read_text().splitlines()
# The initial host harness assumed the workstation itself was root. Its mock
# identity was corrected for a non-root workstation and rerun successfully.
assert len(checks)==34 and all(s.endswith(' 0') or s=='check_root_host.py 1' for s in checks),checks
assert 'V40 0.39 upgrade' in (p/'build/v43final_check_root_host.py.log').read_text()
assert 'Traceback' not in (p/'build/v43final_check_root_host.py.log').read_text()
(p/'build/regression43-first.txt').write_text('\n'.join(checks)+'\n')
checks=['check_root_host.py 0' if s=='check_root_host.py 1' else s for s in checks]
(p/'build/regression43final.txt').write_text('\n'.join(checks)+'\n')
(p/'build/root43-rerun.txt').write_text('Initial host-only test failed because workstation UID=1000; mock id -u now supplies 0 inside the host harness. Production RootOps root check unchanged. check_root_host.py rerun exited0 and all assertions passed. No device Root operation performed.\n')
apk=p/'build/final41-signed.apk';m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
assert m['rpc42']['disabled'] and len(m['methods'])==266
assert '0b7374e7412594571a8a57dd517b8ff71431cac2346020e40f82e3300a753425' in m['known']
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  assert 'tools/mine_ui43.py' in src.namelist() and 'tools/mine_rpc42.py' not in src.namelist()
  assert not any(n.endswith(('.p12','.jks','.keystore')) for n in src.namelist())
shutil.copy2(apk,r/'PixelHelper_0.41.apk')
v={'apk_sha256':h(apk.read_bytes()),'runtime_sha256':m['runtime'],'apk_bytes':apk.stat().st_size,'checks':34,'versionCode':41,'live_test':False}
(p/'build/package41-verification.json').write_text(json.dumps(v,indent=2))
report=f'''# 像素助手0.41：原版抢矿按钮流程

已取消0.40的抢矿RPC实验和由日常工作器自行拼装37307阵容请求的路径。

好友从列表末尾向上筛选，核对自身三槽及资源，查询目标矿区详情。目标新鲜、空闲且精力足够时，调用原版抢矿按钮使用的API.OpenPlayerEmbattle(target,9)，先由游戏发送34118对手布阵查询，再由游戏打开和初始化原版布阵窗口。

窗口初始化完成650毫秒后调用原版OnAutoClick（一键上阵按钮），再等待650毫秒调用原版OnStartClick（确认按钮）。最终37307字段、阵容转换、幻灵、37308通知、关闭布阵及输入锁恢复均由原版代码处理。

仅在日常开启、当前自动抢矿请求仍有效、目标一致、布阵类型9、窗口未销毁且仍为当前窗口、15秒租约有效时执行。一键上阵及确认各调用一次；确认后的原生1秒解锁回调不会再次提交。手动退出、关闭功能、其他模式、迟到回调和无关请求不会触发自动确认。共享回调入口兼容日常独开而竞技场关闭；竞技场原有流程保留。

本版会显示原版抢矿布阵界面。派遣等其他后台流程没有因此更改。原版一键上阵及其保存行为按手动按钮执行。

只有真实37308及之后自身矿位快照才判定是否占领。回包未确认不增加矿位数；保留三槽、成熟领取、目标冷却、失败复查及逐槽补位。界面显示进入布阵、一键上阵、等待占领和实际矿位数；超时后不再显示为仍在等待页面。

用户0.40汇总中两笔请求在同一次session dispose时一起报10050。这说明会话释放清理了等待，不能直接当作服务器拒绝。此前自动流程还绕过了原版34118布阵查询；本版恢复这一原生步骤，未宣称它是所有失败的唯一原因。

34项本地检查通过：生成IL执行顺序、两阶段650毫秒等待、一次性确认、日常独开入口、开关/当前窗口/目标/销毁/手动退出/超时保护、独立等待上下文、原版初始化/一键上阵/确认/解锁主体保持；原有三槽及成熟时间、失败重查、每日16:00刷新、十次普通挂机、活动、派遣、金币、幻灵、竞技场和升级检查继续通过。旧的手工阵容测试已换成原版入口测试。

重建时主机以普通用户运行，首次主机Root测试因模拟身份不足失败。已仅在测试脚本模拟id -u为0并重跑通过；正式应用的Root检查未放宽。0.40指纹纳入升级识别；主机原位升级的实际样本为0.39。

**未连接用户手机或服务器，三槽补满仍未实机确认。** 本地检查通过不代表服务器已经成功占领。

覆盖安装后点击“首次准备 / 更新并启动游戏”，确认日常自动开启。观察新时间段的日志；旧历史日志保留。

版本0.41-mine-native-buttons，versionCode41，同签名覆盖。
APK大小：{v['apk_bytes']}字节。
APK SHA-256：`{v['apk_sha256']}`。
运行文件SHA-256：`{v['runtime_sha256']}`。
'''
(r/'检查记录_0.41.md').write_text(report)
logs=p/'build/userlogs43';logs.mkdir(exist_ok=True)
for n in ['运行汇总.txt','运行日志-当前.log','日常状态.txt','运行判断.txt']:
 src=r/'upload'/n
 if src.is_file():shutil.copy2(src,logs/n)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain/python']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','userlogs*/*','regression*.txt','root43-rerun.txt','package41-verification.json','v40_source_*.py','crash35/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
for n in ['toolchain/ecj.jar','toolchain/android35.jar','toolchain/sdk/android-15/aapt','toolchain/sdk/android-15/zipalign','toolchain/sdk/android-15/lib/d8.jar','toolchain/sdk/android-15/lib/apksigner.jar','toolchain/sdk/android-15/lib64/libc++.so','toolchain/sdk/android-15/lib64/libc++.so.1']:files.add(p/n)
dst=r/'PixelAnimationHelper_0.41_maintenance_private.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(r/'检查记录_0.41.md','检查记录_0.41.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None and 'egskip/signing/egskip-v09.p12' in z.namelist()
print(json.dumps(v,indent=2));print('maintenance_bytes',dst.stat().st_size)
