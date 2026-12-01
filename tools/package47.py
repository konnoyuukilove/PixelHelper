from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output47';out.mkdir(exist_ok=True)
rows=(p/'build/regression47-final.txt').read_text().splitlines();assert len(rows)==39 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.47.apk';shutil.copy2(p/'build/final47-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/ore49.py','tools/refine49.py','tools/calibration50.py','src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/MiningControl.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.47：矿格亮框标记修复

0.46标记界面确有错误：用列表最近吸附项CurSnapNearestItemIndex推算屏幕首行，并混入上下预加载的矿格，导致出现负行号、超出屏幕的行号。截图不能据此可靠标记资源。0.47移除该行列对照界面。

## 使用

1. 覆盖安装0.47，点击助手“首次准备 / 更新并启动游戏”，更新游戏补丁并重开游戏。
2. 打开矿井、开启矿井自动，在悬浮面板点“标记矿格种类”。
3. 面板会缩小，并让游戏自身的矿格选择框框出一种资源。等亮框出现后，看实际图案，点“亮框类别”选择金币小/中/大、魔石小/中/大、钻石、镐子、道具、宝箱、普通蛋、蓝蛋或金蛋。相同图案的多个矿格可以同时亮框。
4. 没看到亮框就点“下一种”，或滚动矿井寻找；不要猜位置、不要把别的图案当成当前目标。小面板标题可拖动，避免遮住地图。
5. 标完点“结束标记”。标记期间不会执行自动采矿，也会拦住手动选格和快速采矿，避免边标边挖；结束时先清空旧动作，再解除标记暂停。

为避免复用错位标记产生误采，0.46的矿格分类不再沿用，需按亮框重标一次。矿格分类完成后仍跨地图复用。洗练等级校准、洗练停止条件及其他已有开关保留。

## 实现

不再从缓存行号推算要标记的屏幕坐标。选中一个资源编号后，原版MineWindow.IsShowChoose直接比较当前原生矿格的ResType；匹配者使用原版Img_choose/xuan选择框。切换或结束标记时刷新原版已显示矿格，清除框选。原选择逻辑主体逐字节保留，未标记或矿井自动关闭时仍执行原逻辑。

标记请求由助手现有串行工作队列写入，所有游戏对象操作仍在原主线程进行；标记期间即使存在合法路线也不发36605。退出悬浮、重新启动悬浮、关闭矿井自动会清除标记。用于框选的文件、记录均使用助手已有目录和权限策略。

另修复预加载资源造成的识别阻塞：未标记且尚不可挖的图案不会立即挡住自动循环；等服务端将其标为可挖时才暂停要求识别。范围工具不会击中未识别图案或金蛋。已标记但尚不可挖的金蛋允许先开路，进入可挖状态后暂停提醒，不自动捕捉或跳过。

## 保留规则

金币矿只主动取大矿；魔石大矿优先，中矿看成本，小矿平时不追；每百层固定矿排的两类矿不限大小全取。钻石、镐子和工具优先，宝箱看成本，普通蛋和蓝蛋不作目标，金蛋可挖时暂停提醒。动态选路仍按当前地图的开路代价和收益逐步重算，并非未知地图全局最优证明。每次等待匹配回包后才继续，超时保持暂停。

快速洗练仍使用已校准的SS/SSS编号，保留所有锁定；新未锁定SSS或至少3条SS以上（含锁定）即停。没有本次新增的洗练行为变更。

## 验证与范围

39项本地回归通过，另有Java路线测试通过。新增生产IL模拟检查资源编号与原生选择框的绑定、多行同类图案、合法路线在标记期间仍被拒绝、切换/结束清框、负值/越界索引、手动互斥、关闭后回到原选择逻辑、原方法主体保留、旧分类隔离。Java测试覆盖预加载未知资源不误暂停、已知金蛋先开路、范围工具绕开未知图案。Java/D8编译与APK v1/v2/v3签名验证通过，仍使用旧证书，支持覆盖安装。

没有连接用户手机；亮框实际显示、具体页面和网络时序仍需实机确认。不能把本地模拟当作实机验证成功。如果没有亮框，先确认已应用0.47补丁并重开游戏，不要随便分类。

APK SHA-256：{h(apk.read_bytes())}
运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

源码内保留构建依赖、原版文件、历史夹具、签名材料和回归记录。构建bash build.sh；检查python tools/run_checks43.py。当前报告对应build/regression47-final.txt及build/planner47-final.log。
'''
(out/'Check_0.47.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v47.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.47_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.47.md','Check_0.47.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.47.md']},ensure_ascii=False,indent=2))
