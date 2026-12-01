from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output58';out.mkdir(exist_ok=True)
rows=(p/'build/regression58-final.txt').read_text().splitlines();assert len(rows)==55 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.58.apk';shutil.copy2(p/'build/final58-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/scheduler58.py','tools/check_scheduler58.py','tools/check_range58.py','tools/RangeGuard58Test.java','src/com/yuuki/egskip/RootPipe57.java','tools/check_pipe57.py','src/com/yuuki/egskip/MineRoute56.java','tools/check_route56.py','tools/check_resume56.py','tools/fixtures56/player-record.txt','tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.58：日常任务与矿井调度修正

## 安装

覆盖安装，点击“首次准备 / 更新并启动游戏”，重新启动游戏后进入矿井点“按记录复刻”。本版修改游戏内运行文件，单独更新助手APK不能应用全部修复。保留原示范、分组和开关。

## 已定位并修正

1. 真实生成逻辑中复现：farm_data等待超时后pending被清空，但serial_family47仍是farm_data，下一轮又重新查询庄园，其他任务持续被阻塞。现在超时清理后释放占用，为该类任务设置固定60秒冷却；再次访问不会推迟该期限。期间其他任务可继续，消费结果仍通过新查询核对，不直接重放。
2. 猫灵契约未到期时，work2直接返回，worker_phase仍为2，排在后面的商店阶段4/6无法正常获得执行机会。现在保存到期等待后推进到商店，契约本身不重复查询。
3. 原庄园施肥扫描结束后没有独立下次扫描期限，高速循环可能反复查询相同生长状态。现在按正在生长地块的最早到期和5分钟上限设置期限；非自家庄园不读取地块。采摘/收获仍使用原独立到期处理；施肥或农场变化、商店购买后清除扫描等待，以使用新获得的肥料。
4. complete30因缺少可靠服务器日界、旧快照或未匹配的刷新时刻而不能确认完成时，原实现既不标记完成也不设置等待。现在这类状态进入一小时复查。快速挂机作为服务器时钟来源不受这个缺省等待限制；已确认完成仍按原角色持久化到真实每日刷新时刻。

## 快速续跑

0.57只减少助手侧连接和轮询开销，游戏侧矿井仍主要等原生一秒定时器。现在复用独立的DeferredDailyPump，矿井页面使用50ms的延后回调，其余日常250ms。回调在Unity原生计时线程执行，fast_only保证辅助处理后在原生挂机计时逻辑之前返回，不增加游戏本身的每秒计数。

单一排队标记合并唤醒；已关闭功能或离开主场景时不继续挂辅助定时器。丢失的排队回调有5秒保护重启。所有在途请求、对应回包、超时、页面锁和串行检查保留。不是并发发送，也不保证固定实机倍速。相同状态的last-work轨迹最多每秒写一次，动作变化立即更新，正常请求/回包日志保留。

## 截图中的范围保护

旧复刻逻辑只要可见矿格存在百层魔石或9003级宠物，就阻止范围道具，没有判断是否真正受影响，提示也没有具体位置。现在使用道具作用范围检查，范围外的奖励和宠物不阻塞。

原生36606回包包含UpdateGridList、GridAwardList和DepthGridList，保留其奖励结算。已露出、可免费收取的百层魔石先收；完整矿石仍由录制的道具正常挖取，不强制额外逐个用镐。仅实际在作用范围内的高等级宠物进行拦截，能安全用镐接近时先接近，确需手动捕捉才提示本百层排列，处理后依新状态继续。金蛋优先级设为跳过时不再拦截。未新增自动捕捉协议。

## 验证

55项本地检查全部通过。新增生成CIL执行测试覆盖：无active30的循环任务超时释放、固定冷却、其他任务可运行、猫灵等待推进商店、庄园扫描等待、未确认完成每小时复查、确认完成的角色持久化、50/250ms续跑、关闭功能停止排队和fast_only返回。Java测试覆盖：范围外奖励/宠物不阻塞、露出魔石自动收取、完整魔石允许原道具采集、金蛋位置提示、跳过策略与缺资源保护。

保留真实141步示范回归，其中启用地图70个操作前状态均可规划；镐/道具不足、对应回包互斥、商店、派遣、负钻购买、元数据、异常处理、局部变量及堆栈检查通过。旧测试中矿井广告资源耗尽后5分钟复查调整为一小时；市集超时测试按“超时后60秒”核对冷却，不再按首次发送时间重查。

Java/D8、APK源码与运行指纹一致性、原证书签名检查通过。没有连接用户手机实测，不能声称全部实机网络及随机地图时序均已验证。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：`bash build.sh`；回归：`python tools/run_checks43.py`。结果`build/regression58-final.txt`与`build/v58final_*.log`。源码含离线工具链、原签名与升级夹具。
'''
(out/'Check_0.58.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.58_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.58.md','Check_0.58.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.58.md']},ensure_ascii=False,indent=2))
