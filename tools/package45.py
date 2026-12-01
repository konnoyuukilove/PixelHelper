from pathlib import Path
import zipfile,shutil,hashlib,json
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output'
apk=out/'PixelHelper_0.43.apk';shutil.copy2(p/'build/final43-signed.apk',apk)
report='''# 像素助手0.43\n\n截图页面对应 XwarResultWindow（诸神试炼伤害、排名、挑战奖励及伤害阶段奖励结算）。启用日常自动或普通战斗跳过时，保留原有初始化的数据准备，跳过纯展示 InitUI/Spine/飞奖励/滚动动画，在下一个原生定时器回调关闭窗口；原生 OnDispose 恢复音乐不变。服务端奖励、胜负与数据回包不改。关闭这两个功能时保留原版页面。\n\n庄园与排位种子商店原来扫描一次后按全日完成键停止。新版本隔离旧完成键，扫描结束后按商店或商品实际刷新时间安排复查，最长等待300秒；余额不足60秒后重试。过期、缺失或不匹配类型的缓存重新查询，不能记成买完。购买继续遵循原有范围（庄园免费/金币，排位限定每日种子），不扩大钻石消费。新增购买商品、商店类型、数量和余额不足日志。主商城免费领取路径通过原有回归，本次没有实机日志，不能确定用户所见商店问题只有这一原因。\n\n安装：覆盖安装同签名 APK，打开助手重新应用/更新游戏补丁，重启游戏后开启日常自动。仅覆盖安装助手不会更新已经运行的游戏 DLL。0.42透明悬浮及拖边隐藏保留。\n\n验证：33项原有检查通过；Root主机检查中的版本文本断言从0.42更新到0.43后单独重跑通过；新增结算/商店检查通过，总计35项本地检查。Java/D8编译、APK签名与内置运行指纹一致性核对通过。没有连接用户手机、游戏服务器或模拟器；实际自动关闭及购物结果待安装验证，抢矿三槽也仍未实机确认。\n\n源码包保留构建工具、Python依赖、原版运行文件、静态模板、历史升级回归夹具、签名材料及检查日志；省去旧用户运行日志和原生崩溃二进制备份。签名材料仅用于用户继续维护本项目，勿公开分享。\n\n构建：在egskip执行 chmod +x toolchain/sdk/android-15/aapt toolchain/sdk/android-15/zipalign，然后 bash build.sh。回归执行 python tools/run_checks43.py（含35项）。新逻辑入口tools/result_shop45.py和tools/daily_manor.py。\n'''
(out/'Check_0.43.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','root45-rerun.txt','v40_source_*.py','package4*-verification.json']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
# Preserve the delivery runtime as an upgrade regression fixture for later work.
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v43.bytes');files.add(p/'build/upgrade_fixtures/runtime_v43.bytes')
with zipfile.ZipFile(out/'PixelHelper_0.43_Complete_Source.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.43.md','Check_0.43.md')
with zipfile.ZipFile(out/'PixelHelper_0.43_Complete_Source.zip') as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in out.iterdir() if f.is_file()},indent=2))
