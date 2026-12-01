from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output68';out.mkdir(exist_ok=True)
rows=(p/'build/regression68.txt').read_text().splitlines();assert len(rows)==63 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.68.apk';shutil.copy2(p/'build/final68-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/scheduler67.py','tools/check_scheduler67.py','tools/ad_rewards68.py','tools/check_ad_rewards68.py','tools/audit_ad_sites68.py','tools/daily_manor.py','tools/daily_runtime20.py','tools/adventure_runtime18.py','tools/reconcile28.py','tools/build_runtime.py','tools/check_fertilizer66.py','tools/check_crypto61.py','src/com/yuuki/egskip/ExecutionStatus.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/RootOps.java','src/com/yuuki/egskip/MineRoute56.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.68：广告奖励入口补齐

## 新增

金币截图入口是资源获取途径中的广告项。旧版只查询矿井镐、矿洞精力和试炼凭证等固定资源，遗漏金币等资源。

现在使用原生ResourceTipsListConfig枚举资源，不再猜资源ID清单。逐项请求原生36901查询，读取Type=2广告途径，依据BuyTime/MaxBuyTime和Param2冷却判断，通过原生36903、Type=2领取。只使用原生VIP免广告卡权益，不请求Type=1付费途径，不使用截图左边的金币包或任何背包道具。

每个资源按角色保存到期时间：冷却多久就等多久；次数用完停到真实服务器每日刷新点；没有可信服务器刷新时钟则一小时复查。回包有进展才继续刷新剩余次数；无进展、超时保守退避，不连发领取。不把响应ItemIdList当成当前资源ID——该列表实际上是可使用的背包道具（金币截图左侧一项），所以金币包存在不会误挡广告领取。

新增广告邮件：仅领取State=0、IsAd=1、有附件且未过期的邮件；正在手动打开邮箱时暂停后台操作。不会重复领取已收邮件。

新增任务页原生AdTask标记的未完成广告任务：每日任务使用原生32020，主线任务使用原生32007；普通未达成任务不当成广告任务。每任务持久保存尝试期限，未确认状态变化不连续重领。

新增召唤广告续领：单独查询当前报价，只领取原生SingleSummonType=1的广告档；0免费档保留现有日常流程，2券/钻石档不由广告流程消费。结果实际包含英雄才计入召唤次数。

全部加入现有“每日自动”，无需新增开关。有在途请求时不穿插其他领取，手动资源/邮件/召唤页面让出操作。保留0.67庄园通道修复、轻量自动日志、矿井与主线隔离，以及0.66肥料时间匹配规则。

## 当前客户端广告入口核对

以当前original.dll字节为依据，扫描SDK.ShowAd与OpenCommonADExchangeWindow所有直接调用，共21处，18处为奖励调用。18处映射如下：

- 快速挂机：现有免广告快速挂机。
- 资源获取：新增配置驱动扫描（含金币、钻石及配置中的其他资源）；原有镐、矿洞精力、试炼凭证专用流程继续保留，避免重复分配。
- 商城补给与钻石广告商品、金币兑换：保留现有原生报价与库存/冷却规则。
- 每日冒险、塔及通用广告兑换：保留现有次数与免广告权益检查。
- 庄园肥料与建筑加速：保留现有广告流程，和背包施肥分开。
- 邮件广告、每日/主线广告任务：本次新增。
- 召唤三个页面的广告入口：本次新增按广告报价自动领取。

另3处是召唤池刷新、首次赠送英雄换人、解谜提示，均不是直接奖励领取，不自动替用户操作。此核对针对这份已适配客户端；未知新活动、未来新增服务器玩法不宣称已覆盖。

## 本地验证

63项完整本地检查通过。新增生产IL用例覆盖：金币及新资源配置发现、连续3次领取后停止、54秒冷却（53秒不领、54秒恢复）、跨进程保存、背包道具列表不误判资源、付费/无免广告卡/手动页面排除、回包进展与类型校验、广告邮件状态、AdTask标记限制、召唤广告报价限制。原调度修复用例已更新为先确认新广告查询，再继续商店的串行顺序。

自动广告调用审计记录保存为build/ad_audit68.json，绑定确切original.dll SHA；21个调用点全部有分类。回归含字节码栈/异常区与元数据、完成记账/超时、派遣、商店、庄园/矿井串行和公平调度、路线复刻、主线开关、洗练与道具保护。

最终APK原证书签名验证通过；独立游戏密钥反解运行资源后，逐字节核验DLL、长度、CLR元数据及DEX指纹。尚未在用户手机实测，不能保证未知活动和未来游戏版本无需再次适配。

## 安装

覆盖安装0.68，打开助手点击“首次准备 / 更新并启动游戏”，然后开启“每日自动”。本次修改了游戏补丁，必须重新准备。设置和矿井记录保留，不用重录。没有免广告卡权益时不自动付费、不消耗免广告券替代。

APK SHA-256：{h(apk.read_bytes())}
运行资源SHA-256：{m['runtime']}
证书SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb
检查记录：build/ads68-check.log、build/ad_audit68.json、build/ad_audit68.log、build/regression68.txt、build/v68final_*.log、build/build68.log。
'''
(out/'Check_0.68.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.68_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.68.md','Check_0.68.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.68.md']},ensure_ascii=False,indent=2))
