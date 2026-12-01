from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output55';out.mkdir(exist_ok=True)
rows=(p/'build/regression55-final.txt').read_text().splitlines();assert len(rows)==50 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.55.apk';shutil.copy2(p/'build/final55-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.55：公会市集钻石负价购买

## 安装与使用

覆盖安装，保留记录；随后点击“首次准备 / 更新并启动游戏”。本次更新了游戏内逻辑，需要替换运行文件并重开游戏。购买属于“每日自动”，需保持该开关开启。

规则：服务器当前货币为钻石（1001）、有符号现价严格小于0、未购买、商品未过期、商品列表非空且服务器商品日期有效时，使用游戏原生购买请求。截图中的现价-20符合价格条件；仍以实际最新服务器状态为准。0价、正价和其他货币不自动购买。

## 问题与修正

旧实现只有查询和个人砍价，缺少购买命令；个人Bargained=1时还会将该功能记为当天已完成，之后不再检查是否可以买。因此其他成员把价格砍到负数后，也不会购买。

新版将个人砍价与市集购买分别处理。个人已砍价、商品尚未购买时，继续等待价格变化；未到负价时每5分钟检查一次，收到新的市集数据后提前重新判断。已买且个人砍价也完成后，等待服务器刷新时间，不持续查询。

使用现有C2M_BuyGuildBargainItemRequest_35767，请求携带真实CurDay和有符号CurPrice，例如-20。价格直接取原生Int32字段，不转成UInt32/UInt64，也不从界面OCR或累计砍价数字自行推算。原生35764处理器会把剩余刷新秒数转换为绝对时间，过期判断按该绝对时间处理。

购买仍走既有串行任务通道，一次只发一个请求。收到对应35768后记录该商品日期已确认购买，并重新查询状态；确认过的同一日期不会因为后续旧快照显示未购买而再次购买。超时先重新查询，不直接重放旧请求。砍价回包不会清除正在等待的购买，其他任务回包也不会被误当作购买确认。游戏原生购买成功处理、Bought状态更新和通知界面刷新保持原样。

市集界面已打开时也可处理服务器购买；不需要自动跳转页面。日志包含“购买负钻砍价商品”及核对的日期/现价，砍价仍单独显示“公会砍价”。

## 验证

50项本地检查全部通过。新增检查实际执行生成的CIL，覆盖：-20、-1及Int32负数；0和正数拒绝；其他货币、已买、过期、无商品、无效日期、旧缓存拒绝；市集界面打开时购买；旧版当天已砍价标记不会挡住购买；砍价→重新查询→购买；请求等待互斥、对应购买回包、购买后查询、同日重复防护；五分钟等待、超时先查询、手动新数据与无关请求隔离。

原有地图分组、记录保存、采矿、庄园施肥、商店、派遣、元数据、堆栈与局部变量检查通过。旧公会检查中“已砍价即停止”的断言按新要求改为继续查询购买状态。新测试的时间推进也隔离了原有挂机/庄园定时任务，避免把它们的正常调度误当购买错误。

Java/D8、源码与资源/DEX运行指纹一致性、原证书签名检查通过。没有连接用户手机，无法声称截图这笔已经买入；实际奖励和实机时序需安装后核对。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：`bash build.sh`；回归：`python tools/run_checks43.py`。源码包括离线工具链、原始文件、签名与升级夹具。记录：`build/regression55-final.txt`、`build/v55final_*.log`。
'''
(out/'Check_0.55.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.55_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.55.md','Check_0.55.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.55.md']},ensure_ascii=False,indent=2))
