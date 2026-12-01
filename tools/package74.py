from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output74';out.mkdir(exist_ok=True)
rows=(p/'build/regression74.txt').read_text().splitlines();assert len(rows)==71 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.74.apk';shutil.copy2(p/'build/final74-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py','tools/check_scheduler72.py','tools/daily_runtime.py','tools/manor46.py','src/com/yuuki/egskip/RootOps.java','tools/daily_manor.py','tools/trace52.py','tools/check_fertilizer73.py','tools/check_smooth73.py','tools/mine_speed74.py','tools/check_mining74.py','tools/Playback74Test.java','tools/check_speed74.py']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.74：矿井复刻边界修复与主线程快速续跑

## 已确认的问题

用户本次暂停快照的本百层地图，与第二组录制路线完全相符，下一步应为第96/120步：用镐操作全局格1121360，当前窗口索引577。旧匹配逻辑把相邻的下一张随机地图也作为本图的进度条件；百层宠物品级不同也导致匹配失败。因此已经录过的路线在边界附近被误判为“没有对应录制步骤”。

## 本次修改

1. 回放按本百层的实际已挖状态匹配，不再把前后另一张随机地图的普通矿格混入身份条件。百层奖励行仍校验已拾取/未拾取状态；魔石和宠物的品质变化不改变地图身份。普通矿格与目标的实际地形、资源仍严格核对，未知状态不会自行绕路或消耗道具。
2. 道具结算过程短暂出现“没有对应录制步骤”时，先按实际矿格状态等待1.5秒稳定，再决定是否提示。矿格变化会重新计时。实际匹配恢复即按原路线继续，不用反复开关；真正未知状态仍保留一次提醒。
3. 挖矿页面增加50ms的主线程排队续跑检查，去掉每步等原慢定时器的空档。快速续跑只执行矿井核心，不执行主线或其他日常任务；原生游戏定时器节奏不变。关闭矿井、离开页面、手动录制、显式暂停、采矿超时均不再排入快速循环；队列合并，不堆积回调。
4. 每笔仍等待对应原生回包，旧nonce、未解锁落点、动画/输入遮罩、库存不足与未收到回包时都不会重复发送。新图到达后重新规划当前原录制动作，不以计划写入当成成功。原有录制记录不清空、不自动追加。
5. 轻量诊断中的构建版本随实际包更新，避免继续显示硬编码0.69。肥料小肥优先、完整时长使用与洗练属性保留规则保持。

## 验证与限制

71项本地回归通过。原始220个状态、199个连续平移状态和33次道具动作均保持原操作；本次用户真实暂停快照回到第二组第96步；更换相邻随机地图及百层宠物品质仍接到同一动作；当前地图实际地形不匹配仍停止。快速续跑模拟验证连续20次未确认检查不重复发送，错误回包不解除等待，正确回包解除；手动录制、暂停、关闭和退出页面停止快速排队。原有主线隔离、庄园、广告、任务账本、元数据、方法栈检查和APK密钥反解校验通过。

50ms是检查间隔，不是每50ms保证完成一次采矿；实际速度受游戏动画、网络和回包限制。本次未连接用户手机，以上为本地JVM与生成CLR字节码模拟、静态结构及最终APK校验。

## 安装

覆盖安装0.74，点击“首次准备 / 更新并启动游戏”以应用新补丁。进入矿井后选择“按记录复刻”；已有地图分组和操作记录保留，不需要重新录一遍。

APK SHA256：{h(apk.read_bytes())}

完整验证记录：build/regression74.txt及build/v74_*.log。
'''

(out/'Check_0.74.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.74_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.74.md','Check_0.74.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.74.md']},ensure_ascii=False,indent=2))
