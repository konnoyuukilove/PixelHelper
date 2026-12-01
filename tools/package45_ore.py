from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output45'
rows=(p/'build/regression45-final.txt').read_text().splitlines();assert len(rows)==37 and all(x.endswith(' 0') for x in rows)
apk=out/'PixelHelper_0.45.apk';shutil.copy2(p/'build/final45-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  assert 'tools/ore48.py' in src.namelist() and '矿井自动挖掘' in src.read('src/com/yuuki/egskip/OverlayService.java').decode()
report=f'''# 像素助手0.45：矿井自动挖掘

基于0.44增加独立开关“矿井自动挖掘”（bit21 / feature2097152），默认关闭。它对应用户截图的矿井挖格子玩法，与好友矿洞抢占不是同一个功能。

## 使用

覆盖安装0.45 → 助手重新应用/更新游戏补丁 → 重启游戏 → 打开矿井页面 → 悬浮窗“战斗 → 挖矿”开启“矿井自动挖掘”。保持矿井页面打开。切走页面暂停，回到页面可继续。无需开启日常自动；日常若已有批次未完成，先等那个批次结束。

只使用已有镐子1026及原版裸露资源免费拾取分支（ToolId=0），优先可达的宠物蛋、可达矿石，再挖最深处可达普通地块。只选择服务端标记Unlocked=1的格子；空格、未知特殊地块不处理。镐子不足时等待原生恢复推送后续挖，不买镐子，不用炸药、钻头，不自动升级矿井科技，不自动选择宠物互动选项。

矿井初始化/动画/快速采矿动画、用户拖动选格、其他自动批次或请求尚未结束时不发新采矿请求。一次只发送一个原版36605请求，只有36606回包的格子编号和位置都匹配才释放等待；奖励、地图更新、物品数量都由原版处理。发生15秒回包超时后锁定暂停，防止不确定结果下重复扣工具；关掉再开启该开关会改变重试标记，再次尝试。若原版提示有未收集的宠物蛋且当前没有可达宠物蛋，暂停向下挖掘，避免自动忽略丢蛋警告。

没有自动打开矿井或在切走矿井后后台继续挖格子的实现。页面内实际格子选择以已有服务端数据为准，不承诺最优路线或收益。

## 实现与保留

新增tools/ore48.py，入口挂在原MainScene定时器的日常开关判断之前。独立开关OFF时不会采矿；既有日常、庄园、商店、派遣、三槽好友矿洞、透明悬浮和拖边隐藏均保留。矿井采矿沿用0.44串行批次互斥，不新增操作游戏对象的后台线程。新回包前缀只记录匹配状态，原36606方法主体逐字节保留。只将MineWindow原有三个忙碌状态字段的可访问性改为程序集内部可读，字段标识、类型和存储位置不变。

开关加入助手首页和悬浮分组、偏好保存、Root标志和可读权限、重新开启重试标记。开启旧运行文件时沿用指纹拒绝逻辑，须先更新补丁。悬浮状态会注明独立矿井开关已开启；这只是开关状态，不把它伪装成已挖成功，实际请求/回包看执行日志。

0.44尚未确认的新闪退根因仍未凭空宣布修好；退出异常保存继续保留。

## 验证

37项本地回归通过。新增检查覆盖逐格串行、匹配/错误回包、蛋与矿石优先、原版免费拾取分支、锁定/空/特殊地块、镐子耗尽、关闭/切页/拖动/动画保护、现有任务优先、超时锁定、重新开启重试，以及原奖励处理方法未改。Root主机检查覆盖新bit21开关的掩码/权限和重试标记。Java/D8编译、APK签名、运行文件与DEX指纹一致性核对通过。没有连接用户手机或游戏服务器；实际挖矿效果、原生动画与网络时序需设备验证，不能把本地IL模拟当成实机成功。

版本0.45-auto-mining，versionCode45。
APK SHA-256：{h(apk.read_bytes())}
运行文件SHA-256：{m['runtime']}

构建：egskip目录 chmod +x toolchain/sdk/android-15/aapt toolchain/sdk/android-15/zipalign，然后 bash build.sh。
检查：python tools/run_checks43.py（37项），新增python tools/check_ore48.py。
源码包保留构建依赖、原版文件、历史回归夹具、签名材料和验证记录；不要公开分享签名材料。最终结果以build/regression45-final.txt、build/status45-final.log及build/package45-final.log为准。
'''
(out/'Check_0.45.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v45.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','root44-final.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.45_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.45.md','Check_0.45.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.45.md']},ensure_ascii=False,indent=2))
