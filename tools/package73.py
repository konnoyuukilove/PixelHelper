from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output73';out.mkdir(exist_ok=True)
rows=(p/'build/regression73.txt').read_text().splitlines();assert len(rows)==69 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.73.apk';shutil.copy2(p/'build/final73-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py','tools/check_scheduler72.py','tools/daily_runtime.py','tools/manor46.py','src/com/yuuki/egskip/RootOps.java','tools/daily_manor.py','tools/trace52.py','tools/check_fertilizer73.py','tools/check_smooth73.py']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.73：肥料完整时长、小肥优先及减少重复开销

## 本次肥料规则

按用户最新要求替换旧的25～35分钟/55～65分钟窗口：剩余时间至少1800秒且有小肥时，优先用1个小肥；小肥没有库存或未配置，且剩余至少3600秒时，用1个大肥。小肥优先级高于大肥，即使作物还有几小时、同时持有两种肥料，也先用小肥。没有上限窗口。小于30分钟不用小肥，小于1小时不用大肥，不为了立刻成熟浪费超出剩余时长的效果。

每次只发1个，用原生回包与新的庄园查询重算剩余时间。同一轮作物可以连续施肥，不再永久限制1个。每份肥料确认生效、剩余时间仍足够时可以继续；库存按游戏实际值读取，不自动购买。

旧防重复锁改为每个角色/地块/作物的预计成熟时间校验：发出前记录“本次施肥后应到达的成熟时间”；下一次新快照必须反映出相应的提前量，才允许再用。单纯自然倒计时不会改变预计成熟时间，所以不会把等待几秒误当成肥料已生效。允许5秒舍入差。采收和补种仍清理相应地块标记；其他账号、其他地块和非自己庄园不混用。旧版只有“一轮已用过”标记、没有新进度字段时，在重新查询后按新规则处理。

## 减少重复开销

1. 洗练品质校准文件：不变数据最多每秒写一次，数据改变立即写入。游戏内品质判断、暂停与发请求的节奏保持原样。
2. 界面回调诊断：不同回调交替发生时，文件写盘也统一限为每秒一次；最近回调ID仍即时更新在内存。这里是诊断采样，完整请求/回包日志照常记录。
3. 挖矿辅助读文件：只有手动录制才读取录制事件历史；仅洗练时不读矿井快照、地图、事件和回执；未启用洗练时不读洗练数据。录制事件读取与回放ACK确认仍保留。
4. 悬浮窗不再反复设置相同文字；日志不变时不重新设置长文本和滚动位置。矿井辅助仍25ms轮询；仅洗练的辅助状态读取改为200ms，实际洗练判定仍在游戏原生计时器执行。

以上是减少可确认的重复工作，不是手机帧率实测，无法仅凭本地检查保证所有卡顿消失。

## 验证

69项完整本地回归通过。肥料验证包括68组时间/库存边界，真实生成字节码的“施肥请求→38404回包→庄园查询→38402回包→再次施肥”连续流程；两份小肥后切换大肥；不足完整时长时不使用；自然倒计时、旧回包和重启保存状态不产生重复施肥；旧锁迁移；角色/地块隔离。

重复开销检查在40次同秒洗练数据刷新中仅发生1次校准文件写入；品质变化立即写入；40次交替界面回调仅发生1次诊断文件写入，内存回调ID仍更新。控制器检查确认只在录制模式读取历史，回放仍读取ACK，并实际执行生成的shell命令验证分隔符换行。

保留0.72忙碌标志恢复、0.71洗练属性选择/手动续跑、0.70矿井原步骤回放，以及庄园、广告、派遣、主线隔离、账本、元数据和完整方法栈检查。最终APK沿用原签名，独立游戏密钥反解验证运行程序集、CLR元数据与DEX指纹。

没有连接用户手机实测。

## 安装

覆盖安装0.73，点击“首次准备 / 更新并启动游戏”，替换本版游戏补丁。日常自动开启时执行施肥。原矿井记录、洗练选择、任务账本和其他设置保留。

APK SHA256：{h(apk.read_bytes())}

检查记录：build/regression73.txt、build/v73_*.log、build/fertilizer73-test.log、build/smooth73-test.log。'''

(out/'Check_0.73.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.73_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.73.md','Check_0.73.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.73.md']},ensure_ascii=False,indent=2))
