from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output50';out.mkdir(exist_ok=True)
rows=(p/'build/regression50-final.txt').read_text().splitlines();assert len(rows)==43 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.50.apk';shutil.copy2(p/'build/final50-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/ore48.py','tools/check_mining55.py','tools/MiningCategoriesTest.java','src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MainActivity.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.50：矿格分类、采矿优先级与快速续挖

## 安装和入口

覆盖安装后点击“首次准备 / 更新并启动游戏”，替换本次游戏运行补丁并重开游戏。战斗分组的挖矿下面有“标记矿格种类”和新增的“采矿优先级”。沿用原签名、旧资源标记和已校准的洗练等级，不需要卸载清数据。

## 分类窗口

去掉没有明确边界的原生长列表，改为固定分组按钮：矿石、道具、宝箱、宠物/其他。分组内两列显示；内容区按屏幕高度限制并可滚动，保留可见滚动条；切换分组回到顶部，取消按钮在内容区外。未连接手机，不能声称已完成实机视觉确认。

矿石新增“魔晶”，与魔石矿小/中/大分开。道具新增“加速药水”。宝箱新增低级、中级、高级三类。分类编号只在末尾追加，原0—14编号不变，旧标记不会被解释为其他物品；旧的通用宝箱仍按原规则工作，也可重新标为三个等级。

只给游戏中实际亮框的图案选类别。当前这批待标记图案全部确认后自动结束标记、清理旧动作并恢复规划；还未标完则跳到下一个未标记类型。仍有“结束标记”可提前退出。以后遇到新图案仍会暂停要求确认，不猜测资源种类。

## 优先级和药水

采矿优先级可以逐类调整：不主动拿、低优先（两镐内）、普通（四镐内）、优先、最高优先；支持恢复默认，设置跨启动保存。优先级与实际开路成本共同参与路线选择，不是无视成本的绝对排序。低/普通的镐数限制按当前可见路线估算。已经发出的动作仍需等待匹配回包，新设置用于后续路线。

默认仍沿用大金币矿、大魔石矿、钻石、镐子和道具优先；新增魔晶默认优先。魔石中矿、三个等级宝箱默认看成本，同样成本下高级宝箱权重较高。不主动拿只表示不作为目标，必要开路可能顺带获得这类普通资源；百层固定矿排仍按用户原规则把各等级金币矿和魔石矿全取。

加速药水按用户最新要求固定不拿：不作为目标，不经过药水格开路，范围工具也禁止覆盖药水格；即使有旧/异常优先级设置也不能把药水设为目标。必须把药水图案标成“加速药水”，不要标成普通道具或忽略。普通蛋、蓝蛋继续不作为目标；金蛋固定暂停提醒，不能通过优先级覆盖这项保护。

## 速度、提醒和自动继续

去掉匹配采矿回包后额外固定1秒等待。助手规划与通知从慢状态刷新中拆出：一次读取/处理完成后125ms再检测，仍只保留一个待处理工作，不堆积轮询队列，也不并发操作游戏对象。常规状态显示保持较低频率，挖矿期间后台诊断导出最长120秒一次，游戏自身动作日志继续记录。实际速度仍受网络回包、游戏计时器、动画/输入锁及工具库存限制，不承诺固定每秒挖掘次数。

遇到未标记资源、金蛋或必须手动开路时，震动、短提示和浮标状态及时提醒；矿井提醒不再弹出必须先关闭的模态对话框挡住游戏。提醒按资源/目标去重，不因同一个图案的计数变化反复震动。检测到处理后的地图变化即重新规划，不要求反复关开开关。

真正15秒没有匹配回包时暂停，不盲目重发耗工具请求，并写出独立采矿提醒。错误/无关迟到回包不能恢复；对应目标的迟到回包可以解除暂停并重新读图。用户明确进行的一次手动采矿成功回包也可恢复，仍先处理该回包再继续。旧地图nonce失效，新计划必须对应最新地图，防止重复操作。

## 验证与边界

43项本地回归通过，含新增生产CIL检查及两套Java路线测试。覆盖旧类别编号兼容、所有分组类别可达、魔晶/三级宝箱、优先级改变目标、百层矿排例外、药水不开路及不被范围工具覆盖、金蛋手动处理/未知资源标记后的继续；另验证同一秒匹配回包后可执行下一份新计划、超时不重发、错误迟到回包拒绝、正确迟到回包和手动成功后的恢复。

279个修改方法的完整方法栈/引用数组粗类型扫描无标记错误；Java/D8编译、APK签名、资源与DEX指纹一致性检查通过。此前派遣0.49修复、商店/施肥/诊断/洗练等已有功能回归保留。

没有连接用户手机。界面在用户字体缩放下的实际显示、实际采矿速度和游戏网络时序仍需更新后实机确认；可见局部地图的逐步选路不是未知地图全局最优证明。

APK SHA-256：{h(apk.read_bytes())}
运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

源码包含构建依赖、原版文件、签名材料、升级夹具和回归记录。构建：bash build.sh；检查：python3 tools/run_checks43.py。记录：build/regression50-final.txt、build/v50final_*.log。
'''
(out/'Check_0.50.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v50.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.50_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.50.md','Check_0.50.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.50.md']},ensure_ascii=False,indent=2))
