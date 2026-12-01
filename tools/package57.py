from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output57';out.mkdir(exist_ok=True)
rows=(p/'build/regression57-final.txt').read_text().splitlines();assert len(rows)==53 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.57.apk';shutil.copy2(p/'build/final57-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['src/com/yuuki/egskip/RootPipe57.java','tools/check_pipe57.py','src/com/yuuki/egskip/MineRoute56.java','tools/check_route56.py','tools/check_resume56.py','tools/fixtures56/player-record.txt','tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.57：复刻速度、误报和缺道具处理

覆盖安装，点“首次准备 / 更新并启动游戏”，进入矿井后点“按记录复刻”。旧示范和分组保留。游戏内运行逻辑延续0.56，本次优化助手侧连接、规划和提醒。

## 速度

将矿井专用Root连接改为复用一个进程，每条命令仍串行执行、独立子shell，并保留命令返回码。命令使用随机开始/结束边界隔离输出；连接4秒超时会断开并报告，不自动重发未知结果的操作。无换行输出、标准错误和命令exit不会污染下一条命令；服务销毁时关闭连接。其他管理、准备、日志命令沿用原有路径。

轮询空隙由125ms减到25ms，减少助手每步额外等待。游戏请求仍一次一笔，必须等对应GridID/Index确认，不通过并发连发提速。游戏原生动画/滚屏锁与服务器延迟仍存在；没有实机测速，不能保证固定倍速。

## 道具后误报

原先百层坐标校验暂时不成立时，会退回旧整屏匹配并立即弹“未录过”；道具造成滚屏过渡后下一帧又恢复，形成边运行边震动。现在有百层模板时遇到坐标过渡会等待稳定，不退回旧匹配；真正未知/资源冲突需持续1.5秒才弹一次提示。中途恢复会清除待提醒。无进展、超时、库存不足仍保留安全暂停。暂停后保持复刻模式，不切为记录。

设置新增“挖矿暂停时震动提醒”，默认开启；可关闭矿井震动，不影响洗练暂停提示。

## 工具与镐不足

设置新增“道具禁用或不足时，改用镐补路”，默认开启。关闭范围道具或缺少某种录制道具时，跳过该范围动作，将后续录制镐落点作为目标，以普通砖1次、完整石砖2次的成本计算可达镐路线，每笔回包后重算。不会随意改用另一种范围道具。后续没有镐路线或无法到达时明确提示补录。

关闭这个补路选项，则按原示范所需工具暂停等待。镐用完时保持开关与矿井页面，库存恢复会生成新快照并自动重算继续；不自动花钻买镐。可免费收取的奖励优先照常处理。镐与道具都无库存时只能等待自然恢复或手动补充。

“收起”继续运行；“关闭全部”停止，重新开启并点复刻后再运行。已在途请求仍等待确认，关闭开关不能撤回已经发送的请求。

## 验证

53项本地检查通过。新增连接测试覆盖进程复用、无尾换行分帧、stderr与非零返回码、子shell退出隔离、超时不重发和重连。真实141步示范中启用地图的70个操作前状态均能规划；新增道具坐标过渡不报未知、范围道具关闭后改用镐、镐用完暂停与恢复后继续的检查。控制器验证瞬时未知不提醒、持续未知提醒、无进展立即停止与旧记录持久化。原有庄园、商店、负钻购买、派遣、矿井回包互斥、元数据和堆栈检查保留。

Java/D8、原签名、运行文件指纹与打包源码一致性检查通过。尚未连接用户手机，无法保证所有实机网络时序均已验证；若未录制完整的后续镐路线，关闭道具后可能需要补录。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：`bash build.sh`；回归：`python tools/run_checks43.py`。检查结果`build/regression57-final.txt`与`build/v57final_*.log`。源码附离线工具链、签名与真实示范夹具。
'''
(out/'Check_0.57.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.57_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.57.md','Check_0.57.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.57.md']},ensure_ascii=False,indent=2))
