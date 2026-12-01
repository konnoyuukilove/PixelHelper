from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output54';out.mkdir(exist_ok=True)
rows=(p/'build/regression54-final.txt').read_text().splitlines();assert len(rows)==49 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.54.apk';shutil.copy2(p/'build/final54-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.54：地图分组与庄园施肥调度

## 安装

覆盖安装后，请点一次“首次准备 / 更新并启动游戏”。本次调整了游戏内任务调度，需要更新运行补丁并重启游戏。原有记录文件保留，升级读取时兼容0.53格式，保存新格式前保留上一版.bak。无需卸载辅助。

## 下一张地图与后续修改

入口：战斗 → 矿井录制 / 复刻 / 编辑。

- 下一张新地图：点“新地图：新建分组并记录”，输入名字，再收起窗口手动操作。
- 同一张补录：点“当前地图：继续补录”，选择已有分组，步骤继续追加到该地图。
- 录完点“按记录复刻（全部启用地图）”，按当前矿格状态匹配全部启用分组，不需每次手动选播放地图。
- 修改时点“管理地图 / 编辑步骤”，选地图后只显示该组步骤，可分页修改落点、工具和名称。也可以改地图名、整组启用/停用或删除；删除整组有单独确认。
- 导出和导入保留分组及启用状态；重复ID保留本机修改。路径仍为 `/storage/emulated/0/Download/像素助手记录/矿井示范.txt`。

分组边界由玩家指定，不会因为每挖一格画面变化就创建另一张地图。遇到未知状态仍暂停转补录；继续操作前请选“新建分组”或“继续已有分组”，避免不同地图追加进同一组。旧记录按其原始录制批次自动归组，不宣称能从历史单步数据还原完整地图的边界。

内部记录带分组ID与录制会话ID，确认回包迟到时仍能归入原组；已删除分组的迟到事件不会把分组重新创建出来。最多500个分组、总计8000步和16MB。单步保存、地图相对定位、对应回包、无进展暂停、范围道具完整视窗核对及库存限制继续保留。

## 录制入口与显示

新建、继续补录及复刻按钮会同时启动矿井功能，并检查运行文件是否匹配，失败时明确提示，不再只改变模式就提示录制成功。记录窗口打开时异步加载已有记录，随后随现有矿图轮询刷新总步数、当前补录分组和矿图连接状态。已有记录没有被清空。

## 庄园施肥

确认并修正了一个会导致庄园一直排不到的调度问题：旧版自动采矿在回包之后仍持有串行任务通道，并且每次主循环都先发送下一次采矿，导致后面的庄园检查无法执行。这能解释同时持续挖矿时肥料不使用的情况；不能仅凭代码确定用户手机上所有未施肥情况都由此引起。

新版在每次匹配的采矿回包后释放采矿占用。如果同时开启“每日自动”、庄园检查已到30秒周期且没有其他请求或任务批次占用，就把下一次机会交给庄园。庄园查询、施肥、确认、重新查询继续使用原有串行通道，正在等待回包的矿井或其他任务不会被打断。庄园批次结束后采矿可以继续。

原有按需用肥规则保留：小肥料30分钟、大肥料1小时，按生长剩余时间和当前库存选用；种植、采摘、收获以及使用肥料后重新查询。非本人庄园、非生长状态或没有库存不会消耗。日志继续输出实际施肥请求与库存、剩余时间的判断，便于核对真正使用与否。此修复要求“每日自动”开启，并不会在关闭日常时擅自施肥。

## 检查与限制

49项本地回归通过。新组合检查实际执行生成的CIL，在MineWindow保持打开并开启自动采矿/每日自动时，验证匹配采矿回包后发送庄园查询、按库存发出一次肥料请求、等待确认、重新查询；同时验证矿井/庄园/其他任务回包等待期不会交叉发送新动作。

新增分组检查覆盖新地图与同图追加、全部启用分组匹配、整组停用/改名、0.53旧记录迁移、重启保存、会话归属及删除后的迟到事件。控制层覆盖分组编辑、删除保留其他组、录制按钮自动开启矿井及原有保存失败/部分事件/重复事件保护。原有肥料时间边界、6块地串行施肥、商店、派遣、堆栈和局部变量检查继续通过。

Java/D8、APK资源/源码/DEX运行指纹一致性及原证书签名检查通过。没有连接用户手机，实际地图覆盖率、字体显示和庄园库存/施肥结果仍需安装后验证，不能把本地模拟当作实机验收。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

源码包括离线工具链、原始文件、签名和升级夹具。构建：`bash build.sh`；回归：`python tools/run_checks43.py`。记录：`build/regression54-final.txt` 与 `build/v54final_*.log`。
'''
(out/'Check_0.54.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.54_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.54.md','Check_0.54.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.54.md']},ensure_ascii=False,indent=2))
