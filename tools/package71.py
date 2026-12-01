from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output71';out.mkdir(exist_ok=True)
rows=(p/'build/regression71.txt').read_text().splitlines();assert len(rows)==66 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.71.apk';shutil.copy2(p/'build/final71-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.71：洗练保留属性与手动续跑

## 行为

在悬浮面板“英灵 → 保留属性（SS以上）”勾选所需属性。默认仅攻击、速度；其他属性即使SS/SSS，也不触发保留暂停。选项由游戏HeroAttributeTypeConfig完整配置及本地化文本提供，不靠固定槽位、截图或猜测属性ID。

任何勾选的未锁定属性达到校准的SS或更高品质，立即暂停供用户检查并手动锁定。已有锁保持不动，已锁定SS/SSS不再反复触发相同暂停。这里的“保留”是停下来让用户确认锁定，不会自动锁/解锁属性。此规则替代旧的“任意属性新SSS或三条SS以上停”，因此不想要的SSS不再阻挡洗练；勾选的SS会更早暂停，避免被覆盖。

暂停后直接点游戏“洗练”按钮一次：清除本次暂停，执行一次明确的手动洗练，等待对应英灵的回包，再按新结果判断继续或暂停。无需关开功能。快速洗练开关仍须开启；游戏自带自动洗练由辅助保持关闭。已移除阻挡游戏点击的辅助暂停对话框，保留单次Toast和震动提示。

匹配回包前不发第二次；快速连点不能重复消耗。仍检查当前页面、英灵身份、五条锁定状态以及按锁数计算的原生材料成本。材料不足、全部锁定时不发送请求、不自动购买。修改属性选择后重新判断，显式不选任何属性时不会因品质暂停。

## 实现与验证

原手动洗练按钮此前在辅助开启时直接被拦截；现接入单次手动续跑。自动发送和手动续跑共用检查与回包等待，手动许可只在真正发送时消耗一次。每次新结果提示含请求序号，不会因为一秒内重复命中而丢提醒。

完整属性表使用真实GetJsonConfig/Cast/Enumerable.ToArray泛型定义，闭合HeroAttributeTypeConfig，数组用ldlen/ldelem.ref访问。保留0.69对IEnumerable成员的保护；所有原MethodSpec的行号和定义保留，仅追加三条本次所需闭合泛型。沿用原签名。

66项本地回归通过，包含新增的攻击/速度SS暂停、未选减伤SSS继续、已锁三条不死循环、手动一次续跑、连点/错英灵回包保护、自定义/空白名单、设置修改、完整属性表及泛型签名检查。保留0.70的220步原状态及199步百层平移连续回放验证。另验证最终APK解密得到的运行程序集、CLR元数据、DEX资源指纹和签名。

未连接用户手机实测，以上是实际生成字节码/JVM与真实文件的本地回归。

## 安装

覆盖安装0.71后，必须点击“首次准备 / 更新并启动游戏”，替换游戏内洗练补丁。仅重开悬浮面板不能安装本版洗练逻辑；本版prepared_code升级为71。原矿井记录、分组、已有品质校准与其他设置保留。

进入众神祝福页面，开启快速洗练，在英灵页设置保留属性。若此前未做品质校准，仍需“校准SS / SSS等级”，读取游戏真实品质码，不假定固定数值。

APK SHA256：{h(apk.read_bytes())}

检查记录：build/regression71.txt、build/refine71-test.log、build/v71_*.log。'''

(out/'Check_0.71.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.71_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.71.md','Check_0.71.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.71.md']},ensure_ascii=False,indent=2))
