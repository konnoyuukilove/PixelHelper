from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output56';out.mkdir(exist_ok=True)
rows=(p/'build/regression56-final.txt').read_text().splitlines();assert len(rows)==52 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.56.apk';shutil.copy2(p/'build/final56-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['src/com/yuuki/egskip/MineRoute56.java','tools/check_route56.py','tools/check_resume56.py','tools/fixtures56/player-record.txt','tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.56：百层矿图与相对路线复刻

## 安装与使用

覆盖安装，保留示范和分组；点击“首次准备 / 更新并启动游戏”，进入矿井，再点“按记录复刻”。未知地图选择“新地图：新建分组并记录”；同图补录选已有组，完成后再点复刻。普通镐为主要补路工具，范围道具仅按有充分依据的录制动作执行。

## 根据真实数据修正

上传示范包含141步，131次镐子与10次免费拾取。185800与185900首排墙及资源一致、解锁不同；可比较的102个静态格完全一致。185600与185800的576个可比格仅有1处已挖状态差异。因此不再把解锁状态和挖空位置当作地图身份。

以百层奖励行（全局行号余数99）作为边界，下面的新地图首排为余数0。原生GridID按六列换算成百层内行列，消除滚屏与局部列表索引偏移。首排提供候选，再核对客户端已接收的矿格；首排相同但后续不足以区分时暂停。完整观测最多2048格，仅在矿段、列表或重连变化时刷新；即时窗口覆盖上方六排和下方十二排，不每次重复扫描整段。

保留旧格式、分组和禁用状态。用真实185800示范在185900区间验证相对目标，构造百层奖励被取空的边界状态，旧整屏匹配失败而新版成功。重建185906中途状态时旧匹配器实际也能匹配：截图不运行不能全部归因于识别，还包括日志明确显示的超时锁。

显式点复刻会先关闭再开启矿井运行位，清除旧计划和旧观测并重连；仍等已在途请求收尾。暂停时继续发布手动操作后的新快照，不再静默变成录制模式。保持严格对应的GridID/Index回包确认，没有放宽为任意矿井回包。没有确认时不盲目重发。

旧录制窗口和过滤条件会遗漏一部分道具落点：游戏原生范围道具允许在未解锁、甚至空中心格使用。新版记录和执行校验允许这类真实动作，但镐子仍要求解锁；重新扫描手机保留的原始事件日志以恢复可还原记录。缺失真实事件或效果证据时暂停补录，不伪造一次爆破。已有路线中间缺动作时，以普通砖1次、石砖2次为成本，用镐补齐可达路径。当前地图已清掉的目标跳过，每次按新状态重新判断。

百层免费魔石优先收取；高等级宠物提示手动捕捉。范围道具前保护可见的百层魔石与高等级宠物，仍检查库存、工具开关和当前地图nonce。实际范围动作只恢复已记录行为，没有声称全局最优或服务器所有模板都已读取。

完整日志新增当前矿图、分段矿图、暂停原因。此前0.55负钻购买、庄园调度、商店和其他功能保留。不加入已取消的暗更检测。

## 验证与限制

52项本地检查全部通过，包括真实141步示范、其中启用地图70个操作前状态全部可执行、跨百层复刻、解锁变化、静态资源冲突拒绝、奖励优先、无进展暂停、范围落点、超时后发布观测和显式重连；原有庄园、商店、派遣、负钻购买、元数据、堆栈及局部变量检查通过。Java/D8、源码包与运行指纹一致性、原证书签名验证通过。

没有连接手机，不能声称已修好所有实机回包问题。未知地图、旧日志已丢失或原示范不完整仍可能需要补录；不自动消耗未录制的炸药/地钻以猜测通路。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：`bash build.sh`；检查：`python tools/run_checks43.py`。记录见`build/regression56-final.txt`与`build/v56final_*.log`。源码包括离线工具链、签名、升级夹具和实际示范回归夹具。
'''
(out/'Check_0.56.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.56_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.56.md','Check_0.56.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.56.md']},ensure_ascii=False,indent=2))
