from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output75';out.mkdir(exist_ok=True)
rows=(p/'build/regression75.txt').read_text().splitlines();assert len(rows)==73 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.75.apk';shutil.copy2(p/'build/final75-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py','tools/check_scheduler72.py','tools/daily_runtime.py','tools/manor46.py','src/com/yuuki/egskip/RootOps.java','tools/daily_manor.py','tools/trace52.py','tools/check_fertilizer73.py','tools/check_smooth73.py','tools/mine_speed74.py','tools/check_mining74.py','tools/Playback74Test.java','tools/check_speed74.py','tools/Gold75Test.java','tools/check_gold75.py','tools/check_gold_native75.py','tools/ore49.py','tools/RangeGuard58Test.java','tools/DescentRoutingTest.java','tools/MinePlannerTest.java','tools/PlayerRoute56Test.java']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.75：所有金蛋统一暂停

## 行为

自动选路、按记录复刻、显式镐替代及范围道具保护统一检查当前附近矿格：资源9003或手动标记为金蛋的矿格一旦被发现，立即停止规划后续自动采矿。是否已经解锁、是否还有石头包裹、是否在炸药/地钻范围内，均不影响暂停。镐子、炸药、地钻、免费拾取都不会继续发出。已经发出的请求仍等待原生回包，不能撤销已发生的动作。

暂停提示给出本百层相对行列，按原提示设置提醒；同一金蛋不反复提醒。旧的金蛋跳过/采集优先级不再覆盖此规则，界面显示“固定暂停（所有金蛋）”。普通蛋、蓝蛋及其他资源设置保持。

手动挖开并处理金蛋后，金蛋从最新矿格数据中消失时，自动恢复，不用反复开关。百层宠物格手动处理后为空，不再因此让原录制地图失配；其余普通矿格仍严格校验。已有录制不清空、不自动追加。

## 执行前再次检查

除Java规划器外，游戏原生主线程在读取并执行矿井计划之前，也检查与当前快照一致的附近矿格窗口（上方6排到下方12排，按实际列表边界截断）。发现9003就不发出任何新的自动采矿请求。这层检查覆盖旧计划与辅助轮询间的时间差，不阻挡用户直接手动操作。金蛋消失后不保留永久暂停锁；旧nonce计划仍拒绝执行。

## 红色宠物判断

当前使用的MSG_SingleMineGridInfo只提供GridId、GroundType、PalaceType、ResType、Unlocked，没有蛋内具体宠物ID或品质字段。因此本版不提供未经验证的“只停红宠”选项，采用用户明确允许的“所有金蛋都停”。这里只说明当前矿格协议能力，不声称游戏其他阶段绝对无法提供宠物信息。

## 验证

73项完整本地回归通过。新增84项JVM断言覆盖两种模式、镐/地钻/炸药、完整或已挖石头、未解锁、旧跳过设置、待回包、手动标记资源以及原路线续跑；实际已有百层宠物格变为金蛋后停止，手动捕捉使该格为空后接回同一录制动作。新增24组生成CLR字节码流程验证4种自动动作在金蛋前都不发送、没有永久锁、金蛋消失后拒绝旧计划并能执行新nonce计划。

保留原220个录制状态、199个连续平移状态、33次道具动作验证，及0.74相邻地图边界修复、50ms挖矿主线程检查、主线隔离、肥料、洗练与日常功能回归。最终APK签名及独立游戏密钥反解校验通过。

没有连接用户手机实测。只能检查游戏当前已接收并发布的附近矿格，不能提前检测尚未收到的地下地图；已经发送或由用户手动发出的动作不撤销。

## 安装

覆盖安装0.75 → 首次准备 / 更新并启动游戏 → 进入矿井按记录复刻或自动选路。原记录保留。遇到金蛋后手动处理，处理完自动继续。

APK SHA256：{h(apk.read_bytes())}

验证记录：build/regression75.txt及build/v75_*.log。
'''

(out/'Check_0.75.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.75_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.75.md','Check_0.75.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.75.md']},ensure_ascii=False,indent=2))
