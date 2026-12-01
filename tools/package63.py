from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output63';out.mkdir(exist_ok=True)
rows=(p/'build/regression63-final.txt').read_text().splitlines();assert len(rows)==58 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.63.apk';shutil.copy2(p/'build/final63-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/mine_interlock63.py','tools/check_mine_main63.py','tools/check_mine_lock62.py','tools/check_crypto61.py','tools/daily_fixes60.py','tools/ore48.py','tools/ore49.py','tools/manor46.py','tools/check_record_control53.py','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/RootOps.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.63：矿井与主线互斥、采矿回包确认

## 使用

覆盖安装，点击“首次准备 / 更新并启动游戏”，进入矿井，选择“按记录复刻”。保留记录、分组和设置。无需卸载或清除数据。

## 确认的代码缺陷

旧版主线挑战入口只避让好友抢矿/部分战斗，遗漏了MineWindow及矿井宠物、科技等弹窗；主场景定时器会在矿井页面仍尝试主线挑战。现在对主动轮询、最终主线请求入口、主线补结算和好友抢矿战斗的发起检查增加矿井保护。采矿请求在途时同样阻止新主线；矿井等待已经发出的主线请求确认或战斗结束。离开矿井、采矿确认结束后，原主线开关可继续工作，不修改用户开关。相关功能全部关闭且无采矿在途时保留游戏原生行为。

旧版Java复刻在写入mine-plan.txt后立即调用issued，把“已规划”当成已发请求；随后nonce变化即被当作回包，可能在没有实际采矿时误报“回包后矿格未变化”。现在只有原生发送及精确匹配GridId/Index的采矿回包才产生动作凭据，凭据包含nonce、阶段、索引、矿格ID和工具。Java核对全部字段，只在匹配ACK后执行进度检查。SENT、错误nonce、错误落点、手动采矿都不能确认复刻计划。

凭据先记录于游戏内存，再在有异常保护的主场景定时器导出mine-receipt63.txt；不在原生回包回调中增加文件写入，避免可选诊断影响原有回包处理。导出的完整日志包含该动作凭据。

## 保留的保护和限制

采矿仍逐笔等待确认。未确认不会强行重复消耗；真正超时和确认后矿格未变化时仍暂停。TIMEOUT凭据只释放本地发送等待，并保留晚到ACK的身份校验，不假装成功；原生暂停提示继续阻止重试，手动采矿确认恢复后可重新规划。这次没有证据可以断定用户全部超时来自主线冲突，也没有取消这些保护或把失败回包伪造成成功。

本版不改变路线和道具优先级，也不通过增加线程或高频定时器提速。0.62的显式录制、暂停及停止按钮继续保留。

## 验证

58项本地回归检查通过，涉及矿井/宠物等窗口阻止主线、离开矿井恢复、主线在途阻止采矿并在ACK后恢复、计划写入不是ACK、SENT不是ACK、错误凭据不能确认、未确认时矿图刷新不误判、手动采矿不确认旧计划、回调无新增文件写入，以及原有录制/路线/日常功能。

对关闭相关功能时的原生行为补充了检查，调整后重跑受影响的主线、互斥、元数据和堆栈检查。签名后的最终APK以独立游戏密钥反解运行文件，与生成DLL逐字节比对，并校验CLR、资源、DEX指纹、原证书和内嵌源码一致性。

没有连接用户手机，不能声称已经在设备上解决全部超时；若仍暂停，应查看新版本完整日志中的矿井动作确认及执行状态，而不是只依据提示文字猜原因。

APK SHA-256：{h(apk.read_bytes())}
运行资源 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；回归：python tools/run_checks43.py。检查记录build/build63.log、build/regression63-final.txt、build/v63final_*.log。
'''
(out/'Check_0.63.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.63_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.63.md','Check_0.63.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.63.md']},ensure_ascii=False,indent=2))
