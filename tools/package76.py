from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output76';out.mkdir(exist_ok=True)
rows=(p/'build/regression76.txt').read_text().splitlines();assert len(rows)==74 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.76.apk';shutil.copy2(p/'build/final76-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py','tools/check_scheduler72.py','tools/daily_runtime.py','tools/manor46.py','src/com/yuuki/egskip/RootOps.java','tools/daily_manor.py','tools/trace52.py','tools/check_fertilizer73.py','tools/check_smooth73.py','tools/mine_speed74.py','tools/check_mining74.py','tools/Playback74Test.java','tools/check_speed74.py','tools/Gold75Test.java','tools/check_gold75.py','tools/check_gold_native75.py','tools/ore49.py','tools/RangeGuard58Test.java','tools/DescentRoutingTest.java','tools/MinePlannerTest.java','tools/PlayerRoute56Test.java','tools/check_refine76.py','tools/check_root_host.py','tools/check_refine49.py','tools/check_record_control53.py']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.76：可选择洗练SS/SSS暂停条数

## 新入口与默认规则

悬浮面板“英灵” → “暂停条件 · SS/SSS条数”。升级后默认恢复“3条SS及以上暂停”：SSS也计入SS及以上数量，默认包含已锁定属性。达到条件时停止后续洗练，保留当前结果，不自动改变属性锁，不购买材料。

两个数量条件可分别选关闭或1～5条：①SS及以上达到N条；②SSS达到N条。两者任一达到就暂停。例如SS及以上3条、SSS2条表示：任意3条SS/SSS，或者仅有2条SSS，即暂停。可关闭SS计数，只按SSS计数；也可关闭SSS独立条件，只按SS及以上统计。

## 与属性选择配合

暂停规则有三种，避免条件被互相覆盖：

- 按品质数量：只检查上述数量，统计所有属性；不因单条攻击/速度SS提前暂停。
- 按保留属性：保留之前的勾选属性功能，仅在未锁定的勾选属性出现SS及以上时暂停，数量不参与。
- 数量或属性任一满足：数量或上述属性条件任一个成立就暂停。

原有攻击、速度及自定义保留属性选择保留。数量是否包含已锁定属性可勾选；属性条件仍只检查未锁定项。数量模式不允许把两个数量条件都关闭。

## 暂停与继续

保存新条件立即重新检查，不用反复关闭再打开洗练。普通暂停保持当前结果不再发送请求；手动点游戏里的洗练按钮可明确执行一次，期间仍有单笔回包和双击保护。新结果仍满足所选条件时会再次暂停。若计入已锁定属性且已锁定部分已满足数量，每次手动洗练后再次暂停属于所选规则；可取消计入锁定项或提高条数。

设置在助手偏好中持久保存，并通过原子替换写给游戏；启动与切换功能时按已保存设置恢复。默认不会影响矿井和主线开关。原有SS/SSS等级校准仍保留，未校准时不消耗材料。

## 验证与范围

74项本地回归通过。新增98组实际生成CLR字节码的数量/品质/模式/锁定范围/配置场景，覆盖1～5阈值的上下边界、SSS计入SS+、独立SSS阈值、双阈值任一满足、默认3条、属性模式、组合模式、改变暂停条件后继续、手动单次续跑及双击/回包保护、原锁不变、不同实际品质编码。主机真实shell验证默认与自定义四字段规则原子保存、权限和重启配置恢复。旧属性专用回归改为显式选择属性模式继续验证原行为。

保留0.75所有金蛋统一暂停及手动处理续跑、0.74矿井边界与快速续跑、肥料及其他日常回归。最终APK沿用原签名，独立游戏密钥反解验证运行程序集与DEX指纹。

没有连接用户手机或实测手机界面。暂停保留当前游戏结果，不代表自动为属性上锁。

## 安装

覆盖安装0.76 → 首次准备 / 更新并启动游戏 → 英灵 → 暂停条件 · SS/SSS条数。已有地图记录、属性选择和其他设置保留。

APK SHA256：{h(apk.read_bytes())}

验证记录：build/regression76.txt及build/v76_*.log。
'''

(out/'Check_0.76.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.76_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.76.md','Check_0.76.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.76.md']},ensure_ascii=False,indent=2))
