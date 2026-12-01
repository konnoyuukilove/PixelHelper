from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output46';out.mkdir(exist_ok=True)
rows=(p/'build/regression46-cached-final.txt').read_text().splitlines();assert len(rows)==38 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.46.apk';shutil.copy2(p/'build/final46-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/ore49.py','tools/refine49.py','src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/MiningControl.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.46 使用与验证

覆盖安装 APK 后，点击“首次准备 / 更新并启动游戏”，让游戏重新加载补丁。两个新功能默认不替你开启。

## 第一次设置

矿井：悬浮面板 → 战斗 → 开启“矿井自动挖掘” → 进入矿井 → “标记矿格种类”。保持矿井画面不滚动，按显示的行列把矿格标为金币小/中/大、魔石小/中/大、钻石、镐子、道具、宝箱、普通蛋、蓝蛋或金蛋。相同编号只标一次，后续不同地图复用；发现新编号会暂停提示。标错可再次修改。现有文件缺少资源编号与图像品质的对照，因此没有猜测默认编号。

洗练：先关闭游戏自带自动洗练，在英灵的众神祝福页面开启助手“快速洗练”。首次点击“校准SS / SSS等级”，从当前五条属性中各选一条实际显示SS、SSS的条目。校准前不会花材料；你的截图中已有这两类属性。校准后全英雄复用。

## 挖矿规则

金币矿只主动选大矿；魔石矿大矿必拿，中矿在预计开路代价不超过2镐时考虑，小矿平时不主动追。每百层固定矿排（以原生绝对矿格行号的第100、200等行为准）金币矿、魔石矿不限大小全部列为必拿目标。钻石、镐子、工具优先；镐奖励按最低1个估计。宝箱在代价不超过2镐时考虑。普通蛋、蓝蛋不作为目标且不为其开路；金蛋先停下，悬浮提示并振动，留给你手动捕捉。无法到达的必拿目标会等待手动开路。

对当前服务端地图逐目标计算最少开路代价，再按目标权重、代价和临近离开地图的紧迫性选择下一步。普通土块估1镐、第二类地块估2镐；真实地图每次回包后重新读取。范围工具按原版预览形状比较覆盖目标与省镐收益，至少覆盖两个所需目标、或可拿到工具，并预计省至少3镐时才考虑使用。只用已有镐子、炸药/钻头，无购买工具流程。

这是当前已知地图的动态成本与收益策略，不是未知整张随机地图的全局最优证明；也没有把少量截图直接当成已验证地图模板。百层矿排的行号对应、原版工具实际覆盖和坐标映射仍需手机运行验证。范围工具可能顺带获得路径或范围内的小矿，但不会把小矿当作平时单独追逐目标。

一次只执行一个原生36605请求，匹配36606的格子及位置后再继续。手动挖矿请求也被观察，返回前不会被自动挖矿抢发；等待时阻止第二次手动选格与快速采矿。每张地图的路线带独立标记，旧路线、错格子、错位置、非法工具均拒绝。路线文件原子写入，读取一次后校验；地图必须带完整结束标记，截断地图不执行。离开矿井、手势选格、原版动画或其他自动批次未结束时不发新请求。15秒无回包暂停，关闭再开启后才能重试。

只在开启矿井自动时跳过原版“未捕捉宠物蛋，是否继续”统一警告；独立金蛋暂停提醒保留。关闭矿井自动后原警告恢复。

## 洗练规则

保留所有现有锁定，不修改锁定，不替你购买材料。使用原版按锁定条数计算的两种材料消耗表。出现任意未锁定SSS及以上，或者五条中至少3条达到SS及以上（包含已锁定），立即锁住自动循环并提示；首次开启已经满足条件也会立即停。锁定的单条旧SSS不会独立触发“新SSS”条件，但计入3条SS总数。

使用你校准的原生品质编号，避免把“当前洗练等级允许的最高品质”误当SSS。一次发一个38304，只有38305回包英雄匹配才继续。回包更新属性后下一次检查，移除原生固定一秒自动续洗等待；通过原生UI计时回调约25毫秒后再检查，实际速度仍受网络与原生计时器调度限制。离开页面、材料不足、全锁定、英雄数据不匹配、超时或其他自动批次占用时暂停。提示和停止状态会显示在悬浮面板；超时后关开重试。原生奖励和属性数据处理保留。

## 其他

移除重复的“幻灵召唤动画”独立选项，清理旧bit13开关。日常内已有的幻灵自动任务保留。原有庄园、商店、串行日常、派遣、好友矿洞三槽等实现继续保留；没有在本次凭空宣布此前偶发闪退已全部定位修复。

## 验证

38项本地回归通过，另有Java路线规划测试通过。包含生成的生产IL执行模拟、回包匹配、错误回包、超时、旧路线拒绝、裸露奖励免费拾取、资源等级与百层例外、手动互斥、SSS/三SS保护、缺校准不扣材料、不同原生品质编号、权限与开关迁移、元数据及栈和局部变量检查。Java/D8编译与APK v1/v2/v3签名验证通过，证书与旧版相同。APK内运行文件、DEX指纹与内附源码一致。

未连接你的手机或游戏服务器，这些是本地验证，不代表已经完成实机验证。首次请确认矿格标记位置与显示资源一致，洗练等级按实际属性校准。

APK SHA-256：{h(apk.read_bytes())}
运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：egskip目录执行bash build.sh。验证：python tools/run_checks43.py；Java路线测试见tools/MinePlannerTest.java。源码保留离线构建依赖、原版文件、历史升级夹具、签名材料和验证记录。
'''
(out/'Check_0.46.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v46.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.46_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.46.md','Check_0.46.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.46.md']},ensure_ascii=False,indent=2))
