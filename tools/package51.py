from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output51';out.mkdir(exist_ok=True)
rows=(p/'build/regression51-final.txt').read_text().splitlines();assert len(rows)==44 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.51.apk';shutil.copy2(p/'build/final51-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/ore49.py','tools/check_descent56.py','tools/DescentRoutingTest.java','src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MainActivity.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.51：冲百层、砖块成本与可选采集策略

## 更新与入口

覆盖安装0.51后点击“首次准备 / 更新并启动游戏”，更新游戏补丁并重开游戏。旧资源标记和洗练校准保留。

战斗 → 标记矿格种类：道具里新增强化石；地形里新增“裂缝石·剩1镐”和“完整石砖·2镐”。普通砖GroundType=1、石砖GroundType=2直接读取原生数据，分别算1、2镐。裂缝图案不是奖励矿：初次按游戏实际亮框确认这个资源图案后，将其标为裂缝石；以后同类图案按剩余1镐计算。若此前误标成魔晶等，可用“下一种”找到它重新选择地形类别。旧编号0—19不变，新类别只追加。

## 冲百层的选路

默认开启“冲百层：优先下挖”。每次用当前可见矿图计算路径成本：普通砖1、完整石砖2、已经敲裂的石砖剩1；比较直挖和绕路的总镐数，收到真实更新后重新计算，不把原来的两镐成本一直套在裂缝石上。把裂缝地形当作必须敲掉的地块，不会用免费拾取请求把它当奖励捡。

路线优先处理设为最高优先的资源及百层矿排，再按可见地图的低成本路线下挖；普通可选奖励不会让它一直横向追矿。范围工具比较覆盖资源、预计省镐和推进层数，在纯石墙能显著推进时也可以使用，不再要求必须先覆盖两份奖励。若百层矿排还有矿石未收完，避免用直钻直接越过去。所有动作仍等待上一笔匹配回包，并按新矿图重算。

这是有限可见地图上的逐步决策与道具收益估算，不是未知地图全局最优证明；道具实际效果以服务端回包校正。最高优先资源如果暂不可达，可能要求手动开路，可降低其优先级继续冲层。

## 原来不能选的选项

药水、普通蛋、蓝蛋、金蛋和其他/忽略类现在均可在“采矿优先级”选择：不追/跳过、低优先（两镐内）、普通（四镐内）、优先、最高优先、提醒并暂停。旧的通用宝箱也有单独设置，不强迫立即重新分级。地形只用于剩余镐数识别，不作为奖励优先级。

默认保留药水跳过、普通蛋和蓝蛋不追、金蛋提醒。药水为跳过时仍绕开且不被范围工具覆盖；如果用户明确提高其优先级，则允许采集。蛋设为提醒会保护它、暂停并通知；设为采集会发送原生挖掘/拾取请求，保留原生奖励和后续捕捉流程；若原版捕捉页面仍需手动操作，仍须实际处理，辅助不伪造捕捉成功。蛋设为跳过后不再因辅助的固定金蛋规则阻止下挖，范围工具可能经过或舍弃这类资源。

百层矿排仍按用户原要求把各等级金币矿和魔石矿全取。非百层“不追/跳过”表示不专门追该奖励，必要开路可能顺带获得；药水跳过的绕开保护例外如上。

## 提示与模式开关

战斗 → 下挖 / 道具 / 提示设置：三个开关分别控制冲百层模式、自动使用炸药/钻头、屏蔽游戏漏蛋确认，默认开启。关闭冲层可回到资源收益模式；关闭自动道具则只用镐或免费拾取。

原版每次挖格与快速采矿都调用MineData.IsMissEgg，它会检查蓝蛋/金蛋并反复弹出MINE_TIP_15。0.51新增独立的屏蔽标志，不再只依赖矿井自动开关；辅助有功能开启且屏蔽设置打开时，手动挖格同样不再被这项确认阻断。取消屏蔽可恢复原版判断，关闭辅助全部功能会清除标志；原方法主体与两处调用者都保留。

游戏漏蛋确认与辅助“提醒并暂停”是两个独立设置：前者负责反复确认弹窗，后者由你逐类决定是否提醒。辅助提醒继续震动和浮标提示；已标记全部待确认图案、或手动处理后的地图/回包更新后重新规划续挖。保留0.50的125ms完成后检测、去掉回包后额外1秒等待和对应迟到回包恢复，不并发连发工具。

## 验证与限制

44项本地回归通过。新增Java测试覆盖普通砖1镐、石砖2镐、裂缝剩1镐、直挖/绕路比较、纯石墙使用工具下挖、关闭工具、强化石、药水和各级蛋的采集/跳过/提醒、百层矿排与直钻限制。生成CIL测试证明屏蔽标志在矿井自动关闭时仍有效；无标志时回到原生判断，两处原生提示调用者仍调用同一方法。Root主机测试覆盖默认标志、开关设置及全部关闭清理。

279个修改方法完整方法栈/引用数组粗类型检查无标记错误。Java/D8编译、APK v1/v2/v3签名与资源/DEX指纹一致性通过，使用原证书。完整源码内含构建依赖、原版文件、签名材料、升级夹具和测试记录。

未连接用户手机。实际显示、蛋后续捕捉流程、网络时序和下挖速度仍需更新后实机确认。不能把本地模拟当成已完成实机验证。

APK SHA-256：{h(apk.read_bytes())}
运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；检查：python3 tools/run_checks43.py。记录：build/regression51-final.txt、build/v51final_*.log。
'''
(out/'Check_0.51.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v51.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.51_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.51.md','Check_0.51.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.51.md']},ensure_ascii=False,indent=2))
