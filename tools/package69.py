from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output69';out.mkdir(exist_ok=True)
rows=(p/'build/regression69.txt').read_text().splitlines();assert len(rows)==64 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.69.apk';shutil.copy2(p/'build/final69-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/scheduler67.py','tools/check_scheduler67.py','tools/ad_rewards68.py','tools/check_ad_rewards68.py','tools/audit_ad_sites68.py','tools/collection_contract69.py','tools/check_collection69.py','tools/check_daily.py','tools/daily_manor.py','tools/daily_runtime20.py','tools/adventure_runtime18.py','tools/reconcile28.py','tools/build_runtime.py','tools/check_fertilizer66.py','tools/check_crypto61.py','src/com/yuuki/egskip/ExecutionStatus.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/RootOps.java','src/com/yuuki/egskip/MineRoute56.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.69：修复0.68集合方法错误与无心跳

## 本次日志确认的原因

用户2026-11-14 06:13:46的新日志明确记录：

``System.MissingMethodException: MethodNotFind System.Collections.Generic.IEnumerable`1[ResourceTipsListConfig]::get_Count``

运行判断和最近动作仍停在11月13日16:56:50；11月14日的开关记录显示再次执行更新准备。截图显示“日常尚未启动／等待游戏心跳”。本次错误不应再归为用户没有更新或普通冷却等待。崩溃文件另外附带的11月11日tombstone属于历史记录，和本次MissingMethodException分开判断。

0.68新增广告扫描复用了列表访问辅助函数，但原生Expand.Cast<ResourceTipsListConfig>实际返回IEnumerable<ResourceTipsListConfig>。0.68给这个接口添加了不存在的get_Count和get_Item成员引用。实际发布的0.68文件中确实存在这两处错误引用；主计时方法可能在解析/编译阶段就失败，所以方法内的异常保护和心跳写入也来不及执行。更新准备会清空心跳/入口文件，但保留历史动作日志；因此会同时出现“等待游戏心跳”和旧16:56日志。

## 修复

使用已有System.Linq.Enumerable.ToArray<T>(IEnumerable<T>)定义，闭合为ResourceTipsListConfig数组。通过ldlen与ldelem.ref读取长度和元素，不再向IEnumerable添加列表方法。

新增一个MethodSpec，保留所有原始MethodSpec的行号、方法和实例化签名；引用真实存在的ToArray泛型定义，保留原始方法编号、主线程定时器及既有续跑方式。构建器只允许给真正的可索引列表补列表引用。

保留0.68的金币等资源广告、广告邮件、广告任务和召唤广告；保留0.67庄园调度、轻量日志、矿井与主线隔离；保留0.66小肥25～35分钟、大肥55～65分钟且每轮最多1个规则。

## 为什么此前检查漏掉

旧测试按get_Count这个方法名直接调用Python len，并把Cast结果转成列表，没有验证接收者接口是否定义该方法。这使旧版63项本地检查通过，仍未覆盖手机上的方法解析失败。此前“本地检查通过”不能说明本次运行正常。

这次新增检查直接解析发布的0.68资源，确认IEnumerable上确有Count/Item错误；固定版必须没有这类无效引用。广告执行模拟将Cast结果保留为没有len和索引的惰性迭代器，必须经过真实ToArray调用后才能使用数组操作，不再通过模拟器隐式转换绕过错误。

## 本地验证

64项完整本地检查通过，包括新接口检查、真实发布0.68失败样本、ToArray定义及类型实参签名、所有原始MethodSpec身份、数组访问指令、惰性迭代器，以及原有广告配额/冷却、旧回包保护、调度、庄园、派遣、矿井/路线、主线开关、洗练与字节码栈/元数据检查。

最终APK沿用原证书签名并通过验证；独立游戏密钥反解APK运行资源，逐字节核验DLL、长度、CLR元数据和DEX资源指纹。没有连接用户手机执行IL2CPP实测；安装后仍需观察当前心跳与新请求，不能把旧日志刷新视为运行成功。

## 安装与确认

覆盖安装0.69，点击“首次准备 / 更新并启动游戏”，以替换出错的0.68游戏补丁；只重开悬浮面板不能替换补丁。开启“每日自动”，留在游戏主界面。

确认“心跳”时间跟随当前时间变化，运行日志出现本次启动后的新请求。旧矿井记录和设置保留，不需要重新录制。如果仍无心跳，需要本次启动后的完整诊断与游戏入口，不用重发旧16:56记录。

APK SHA-256：{h(apk.read_bytes())}
运行资源SHA-256：{m['runtime']}
证书SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

验证记录：build/collection69.log、build/ads69.log、build/regression69.txt、build/v69final_*.log、build/build69.log。完整源码保留真实0.68失败样本作为升级与接口回归测试夹具，不是用于安装的运行文件。
'''
(out/'Check_0.69.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.69_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.69.md','Check_0.69.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.69.md']},ensure_ascii=False,indent=2))
