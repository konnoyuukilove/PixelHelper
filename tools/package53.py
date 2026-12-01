from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output53';out.mkdir(exist_ok=True)
rows=(p/'build/regression53-final.txt').read_text().splitlines();assert len(rows)==47 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.53.apk';shutil.copy2(p/'build/final53-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/record53.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.53：手动示范、可编辑记录与矿井复刻

覆盖安装后，先点击“首次准备 / 更新并启动游戏”。这次新增游戏内请求观察与回包记录，需要替换运行补丁并重启游戏。

## 使用方法

1. 开启矿井功能。进入 战斗 → 矿井录制 / 复刻 / 编辑，选“手动记录 / 继续补录”，然后收起面板操作游戏。
2. 手动选择工具、点击矿格并往下挖。每笔操作收到对应回包后，保存操作前的矿图、格子和真实工具ID。单纯切换工具、滑动、没有发送采矿请求的点击不会录入。
3. 示范结束后点“按记录复刻”。识别当前地图状态并按相对格子重新定位，不照搬手机像素坐标，也不保留手动操作的停顿。每笔回包后立即进入下一轮规划，原有主线程和输入互斥仍保留。
4. 遇到未知地图、格子状态不匹配、道具不足、道具开关关闭或回包后矿图没有变化，会暂停提醒并转为手动补录。手动补完后再点击“按记录复刻”。不会自动切到旧选路消耗道具。
5. “编辑已录步骤”可分页浏览，修改名称、启用状态、道具、格子落点，也可以删除。打开编辑先暂停复刻；修改影响后续匹配，不能撤回已经发送的动作。
6. 导出/导入位于同一入口。文件路径：`/storage/emulated/0/Download/像素助手记录/矿井示范.txt`。导入先校验完整内容再合并，重复ID保留本机编辑。

## 行为与边界

默认模式改为手动记录。“切回原有选路”保留0.52镐优先算法供明确选择，复刻模式不会回退调用它。复刻忠实执行示范过的镐、免费拾取、地钻或炸药动作；范围道具仍受原道具开关和当前库存限制。

矿图匹配忽略绝对层数、格子ID及库存差异，以相对视窗的地形、资源ID和解锁状态识别。普通操作核对视窗7行；炸药/地钻额外核对完整采样范围（上方2行、下方12行，边界裁剪）。目标必须仍存在并解锁；范围道具记录不同的隐藏邻格时不会盲目复用。地图不够相似就补录，不宣称所有未知地图都能套用一次示范。

记录库是“地图状态→动作”：石砖第一下与第二下分开保存，不靠固定延时双击；同一状态有多条启用记录时优先使用最新一条。它不证明手动路线在所有地图中全局最优，速度与收益取决于示范路线、游戏动画锁和服务器回包。

录制只观察矿井采矿请求，不记录其他界面操作。需要捕捉宠物等额外界面操作时仍由玩家处理；之后补录或继续复刻。原有游戏漏蛋确认开关仍可在辅助设置中选择。

## 保存及故障处理

记录在辅助私有目录原子写入，替换前保留`.bak`；每份限制8000步和16MB。必须导出后再卸载应用。原始确认事件分块读取，完整帧才推进游标；先保存成功再更新游标，重复事件按ID去重，半截帧留到下一轮。保存失败不修改内存记录或消费进度，并提示错误。

游戏内录制辅助方法有独立异常边界，文件故障不阻断游戏原来的采矿发送和领奖。只接受对应目标与索引的回包，自动发出的动作不混入手动示范；关闭功能后的对应迟到回包仍可完成已开始记录。

## 验证

47项本地检查全部通过。新增检查实际执行生成的CIL，验证手动模式阻止旧计划、即时采样、真实工具与目标、错误回包不保存、迟到/重复回包、自动请求排除、文件错误隔离及辅助方法的局部变量、堆栈和异常边界。

Java检查覆盖不同深度的目标重定位、陌生资源/解锁不一致拒绝、范围道具隐藏视窗保护、库存和道具开关、回包无进展停止、石砖第二下、编辑/停用/删除、新示范优先、部分事件、重复和损坏导入、UTF-8保存、备份和重启恢复。控制层检查验证未知状态切补录并提醒、无旧算法回退、运行模式写入失败、保存失败不丢事件游标。其余日常、商店、肥料、派遣和旧挖矿回归通过。

使用原证书构建，Java/D8和APK签名检查通过。没有连接用户手机：地图匹配覆盖率、真机显示、服务器错误表现及实际速度仍需安装验证，不能把本地模拟当作实机验收。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

源码含离线依赖、原始文件、签名和升级夹具。构建：`bash build.sh`；检查：`python tools/run_checks43.py`。记录：`build/regression53-final.txt` 与 `build/v53final_*.log`。
'''
(out/'Check_0.53.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.53_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.53.md','Check_0.53.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.53.md']},ensure_ascii=False,indent=2))
