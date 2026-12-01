from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output70';out.mkdir(exist_ok=True)
rows=(p/'build/regression70.txt').read_text().splitlines();assert len(rows)==11 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.70.apk';shutil.copy2(p/'build/final70-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z,zipfile.ZipFile(p.parents[1]/'output69/PixelHelper_0.69.apk') as old:
 assert z.read('assets/runtime.bytes')==old.read('assets/runtime.bytes'),'Java-only update must keep native resource identical'
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for n in ['MineRoute56','MineReplay','MinePlanner','MiningControl','OverlayService']:
   f='src/com/yuuki/egskip/'+n+'.java';assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.70：矿井按记录状态回放

这次直接使用用户导出的220步示范、476条原始事件、当前矿图和分段矿图复现与验证。两组分别100步和120步，第二组包含后续百层的13步补录。同一资源地图的完整路线与后续局部示范存在两处不同走法，不能在回放中任意混接。

## 已复现的旧问题

旧回放对220个真实操作前状态，只有125个选择原动作；86个暂停，9个改选其他动作。范围工具每次都从第一步重判，旧矿格离开快照后被当成道具结果不完整；旧代码还会计算未录制的补路。百层奖励的自动优先拾取也会改变录制顺序。

## 本次修改

生产复刻入口改为比较已录操作前的真实矿格状态，包含已挖空的格子，按百层平移原落点并使用原工具。匹配到合法工具操作前状态即可执行，无需用下一步快照猜测整次爆炸，也无需重新录制原220步。未知状态暂停，不自行补路或擅自花道具。只在道具关闭或库存不足且启用“改用镐补路”时允许替代路线，该选项本来就不是严格原样回放。

同一百层固定使用选中的示范片段；恢复时优先当前原段，其次选完整片段，避免完整路线被零散补录取代。工具空心落点、上方回头取镐/资源以及百层奖励原录制顺序均覆盖。仍保留高等级宠物与百层奖励保护。

维持原生SENT/ACK匹配确认，计划写出不会视为成功。ACK后立即有新状态就继续；尚未更新时短暂等待，持续不变则暂停，避免重复消费。镐用完等待恢复，不自动购买或转用炸药。

自动选路比较向下进度与耗镐：同效率选耗镐更少的路线，避免为更深目标先走两镐支路而跳过一镐下挖。完整石砖2镐、裂缝剩1镐、多资源集中及连续困难硬石路段才用道具的规则保留。

## 验证与限制

新回归655条断言通过：220个真实操作前状态均返回原工具与原落点；199个完整片段状态在百层平移后连续执行一致；覆盖33次炸药/地钻、空地炸药落点、回头拾取、断线恢复、重复回包/旧快照、镐和道具不足、禁用工具与一镐下挖对比。

用户这次当前快照186445层能够接上第二组第48步，用镐继续。11项相关本地检查全部通过，含生产MiningControl入口、旧路线、上方拾取、分组、标记、下挖、道具节约、范围保护、主线隔离。完整APK沿用原签名，独立密钥反解验证游戏资源、CLR元数据和DEX指纹通过。

这是JVM/字节码与真实文件回归，不是手机端实测，不能据此保证所有随机地图和实时回包均正常。原记录无对应状态会暂停，不会猜下一步。

## 使用

覆盖安装0.70，彻底退出并重新打开辅助，进入矿井，点击“矿井录制 / 复刻 / 编辑 → 按记录复刻（全部启用地图）”。无需重录，也无需把本次导出重新导入。

游戏运行资源与0.69逐字节相同；已完成0.69首次准备的设备无需重新打补丁。此前未完成0.69准备的仍需“首次准备 / 更新并启动游戏”。旧地图分组、步骤和设置保留。

APK SHA256：{h(apk.read_bytes())}

保留检查日志：build/regression70.txt与build/check_*-70.log。源码含本次原始示范作为回归夹具。
'''
(out/'Check_0.70.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.70_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.70.md','Check_0.70.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.70.md']},ensure_ascii=False,indent=2))
