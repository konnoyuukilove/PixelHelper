from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output61';out.mkdir(exist_ok=True)
rows=(p/'build/regression61-final.txt').read_text().splitlines();assert len(rows)==56 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.61.apk';shutil.copy2(p/'build/final61-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/check_crypto61.py','tools/daily_fixes60.py','tools/check_scheduler60.py','tools/scheduler58.py','tools/check_scheduler58.py','tools/check_range58.py','tools/RangeGuard58Test.java','src/com/yuuki/egskip/RootPipe57.java','tools/check_pipe57.py','src/com/yuuki/egskip/MineRoute56.java','tools/check_route56.py','tools/check_resume56.py','tools/fixtures56/player-record.txt','tools/bargain55.py','tools/check_bargain55.py','tools/record53.py','tools/check_groups54.py','tools/check_mining_manor54.py','tools/check_record53.py','tools/check_record_control53.py','src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/OverlayService.java']:assert f in src.namelist(),f
  for f in ['src/com/yuuki/egskip/MineReplay.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/RootOps.java','tools/record53.py','README.txt']:assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.61：修复打包加密，增加最终APK反解验证

## 安装

覆盖安装后，务必点击“首次准备 / 更新并启动游戏”，替换手机上的坏运行文件。仅安装助手APK不够。保留记录、分组和设置，不卸载、不清数据。

## 已确认的错误

build_runtime.py原来用全局key变量保存XXTEA密钥。新增调度键名时使用for key循环，将它覆盖成最后一个键名cool58_phantom_data31。ctypes接受了该字符串的宽字符指针，C加密函数拿到的前16字节不再是游戏密钥。

实测0.57检查点用游戏密钥解出MZ程序集；0.58和0.60加密文件的哈希虽与清单一致，却不能以游戏密钥解出有效程序集。使用错误的循环字符串作宽字符密钥，可以从0.60坏文件恢复MZ头，直接复现了变量覆盖造成的错误。

之前的逻辑、元数据和堆栈检查使用build/runtime.dll，校验了打包前程序集；资源哈希检查只能证明文件没有被改动，不能证明游戏能解密它。因此之前通过的检查没有覆盖这个错误。

## 修正与新增保护

循环变量改名；加解密分别使用独立命名、明确16字节的密钥缓冲区。加密后在写入资源前，立即使用独立游戏密钥反解，要求与完整程序集及末尾长度逐字节一致。

签名后的最终APK再执行check_crypto61.py：从APK读取assets/runtime.bytes，使用独立游戏密钥解密，验证长度、MZ/CLR元数据、与生成DLL的全部字节、资源SHA和DEX指纹。稳定0.57文件作为已知有效向量；合成旧宽字符密钥错误作为必须拒绝的负向用例。当前本地留存的坏0.58/0.60样本也必须被拒绝。该检查加入build.sh，失败将阻止构建成功结束。

本次未加密的游戏DLL与0.60逐字节相同，SHA-256均为a1a57450ccfab6873a4b8fcf83a943f1341138667bfbc10ef67c1cd140b4f2bf。本次只修正打包，不增加新的游戏内调度。

## 功能与验证

保留0.60的商店、猫灵等待、超时队列释放、重复查询与范围提示修复。0.58的高频循环定时器仍不启用。

56项本地检查通过，并完成最终APK游戏密钥解密验证。原证书签名、源码/资源/DEX一致性检查通过。未连接手机，不能声称已在用户设备确认进入游戏；如果仍卡住，请导出这次完整启动日志，不再只依据画面猜测。

APK SHA-256：{h(apk.read_bytes())}
正确加密运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；回归：python tools/run_checks43.py。检查记录build/build61.log、build/regression61-final.txt、build/v61final_*.log。APK单独提供，源码包不重复附带APK。
'''
(out/'Check_0.61.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
import re
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.61_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.61.md','Check_0.61.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.61.md']},ensure_ascii=False,indent=2))
