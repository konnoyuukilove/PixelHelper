from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output60';out.mkdir(exist_ok=True)
rows=(p/'build/regression60-final.txt').read_text().splitlines();assert len(rows)==55 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.60.apk';shutil.copy2(p/'build/final60-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/daily_fixes60.py','tools/check_scheduler60.py','tools/scheduler58.py','tools/check_scheduler58.py','tools/check_range58.py','tools/RangeGuard58Test.java','src/com/yuuki/egskip/RootPipe57.java','tools/check_pipe57.py','src/com/yuuki/egskip/MineRoute56.java','tools/check_route56.py','tools/check_resume56.py','tools/fixtures56/player-record.txt','tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.60：保留稳定定时器，恢复日常修复

覆盖安装后点“首次准备 / 更新并启动游戏”。进入矿井后点“按记录复刻”。旧记录、分组和设置保留。0.59安装ZIP保留为历史归档；应急时请在当前助手中点“恢复原版并关闭游戏”，不需要卸载或降级APK。

## 本次启用

在0.59所用稳定0.57源码上，仅补回日常逻辑修正：猫灵未到期时推进到后续商店；循环任务超时后释放占用并设置固定60秒冷却；庄园施肥扫描结束后按最早生长到期或5分钟上限等待，农场变化/商店购买后允许重新扫描；每日完成证据不足时一小时复查，可靠完成继续按角色保存到服务器刷新。

市集在进入查询逻辑前检查该类任务的冷却，防止查询没有发出却推迟下次检查。价格变化和派遣等多次任务仍按各自期限运行，消费请求超时先查状态，不直接重发。

保留助手侧矿图复刻、范围提示修正和缺道具用镐补路。暴露的百层魔石自动收，完整矿石仍可被录制道具正常采集；金蛋保护按当前设置与实际范围处理。

## 本次没有启用

0.58引入的50/250ms循环调度没有恢复。现有DeferredDailyPump.Run的CIL与稳定0.57逐字节相同；主场景的SetTimeout调用数量与稳定版本相同。没有新的周期回调，也没有改动原生每秒计时。

0.58卡在资源检查阶段的确切原因仍未由实机日志确认。用户确认原版和恢复版均可进入，只能作为稳定基础，不能证明具体是哪一处新逻辑导致卡住。本版减少变更范围，优先恢复日常修复；不会宣称全部加速已恢复。

## 验证

55项本地检查通过，包括新日常逻辑、固定冷却、市集期限、角色每日刷新、商店、派遣、庄园、原生回包互斥、元数据与堆栈。新增稳定定时器对照检查：解密0.57检查点，核对辅助回调CIL完全一致，并比较主场景SetTimeout调用数，验证没有新增周期注册。

保留真实141步示范中的70个启用状态规划、范围提示和缺资源检查。APK源码与指纹、Java/D8和原证书验证通过。没有连接手机实测，启动及实际耗时仍需安装后确认。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；检查：python tools/run_checks43.py。结果build/regression60-final.txt与build/v60final_*.log。
'''
(out/'Check_0.60.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
import re
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.60_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.60.md','Check_0.60.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.60.md']},ensure_ascii=False,indent=2))
