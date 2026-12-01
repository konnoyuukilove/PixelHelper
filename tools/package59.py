from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output59';out.mkdir(exist_ok=True)
rows=(p/'build/regression59-final.txt').read_text().splitlines();assert len(rows)==8 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.59.apk';shutil.copy2(p/'build/final59-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/select_stable59.py','tools/check_recovery59.py','tools/run_checks59.py','tools/scheduler58.py','tools/check_scheduler58.py','tools/check_range58.py','tools/RangeGuard58Test.java','src/com/yuuki/egskip/RootPipe57.java','tools/check_pipe57.py','src/com/yuuki/egskip/MineRoute56.java','tools/check_route56.py','tools/check_resume56.py','tools/fixtures56/player-record.txt','tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.59：启动应急回退

## 安装与对照

覆盖安装，点“首次准备 / 更新并启动游戏”，把游戏内0.58运行文件实际替换为稳定检查点。仅安装APK不够。保留录制、分组、设置和游戏数据。

本版内置运行文件与此前0.57使用的文件逐字节一致，SHA-256为a7e4bea53a2c8578d739308231efc685aa32eb0924fa81be90dc24e2f1a0a053。替换白名单包含0.58指纹，能够从0.58回退。

如果仍卡在“检查资源更新”，先点“恢复原版并关闭游戏”，再手动启动作对照，不清除游戏数据。随后用“读取游戏运行诊断”和“保存完整日志到下载目录”导出本次日志。资源检查界面的截图本身不能证明0.58调度已执行，也不能排除资源、网络或其他启动问题；没有本次设备日志，不能确定根因。

## 范围与取舍

0.58新增的游戏侧快速定时器及日常调度逻辑整体暂时撤回，不在本次继续叠加加速。Java侧的矿图记录、分组、范围提示修正和连接处理保留。0.58中的猫灵等待、队列冷却等游戏内改动也随运行文件回退；不要把历史说明当作本恢复版继续启用这些新逻辑的承诺。

默认build.sh调用select_stable59.py选取固定检查点并核对哈希，避免应急包再次生成不同的游戏补丁。原始文件与恢复原版功能保留。源码中的scheduler58.py仅用于保留撤回改动的诊断资料，默认构建不加载它。

## 检查

8项恢复检查通过：APK运行负载与0.57逐字节相同、0.58替换指纹、DEX及内置源码一致性、元数据与堆栈、真实主机脚本准备/恢复、141步示范中的70个启用状态规划、范围提示、录制持久化与连接超时处理。旧版所有测试不等于本版实机测试；使用python tools/run_checks59.py作为恢复检查入口。

原证书签名通过。未连接用户手机，不能声称已经成功进入截图对应的游戏实例。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；检查：python tools/run_checks59.py。检查记录build/regression59-final.txt、build/v59final_*.log。
'''
(out/'Check_0.59.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
# Omit historical encrypted copies unused by the included checks.
import re
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.59_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.59.md','Check_0.59.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.59.md']},ensure_ascii=False,indent=2))
