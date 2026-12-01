from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=Path('/workspace/scratch/0923d2efb722/output62');out.mkdir(exist_ok=True)
rows=(p/'build/regression62-final.txt').read_text().splitlines();assert len(rows)==57 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.62.apk';shutil.copy2(p/'build/final62-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/check_mine_lock62.py','tools/check_crypto61.py','tools/daily_fixes60.py','tools/ore48.py','tools/ore49.py','tools/manor46.py','tools/check_record_control53.py','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/RootOps.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.62：矿井永久等待修复

覆盖安装后点击“首次准备 / 更新并启动游戏”。进入矿井后，复刻模式点“按记录复刻”。保留原有录制、地图分组及设置，无需卸载或清除数据。

## 已确认的阻塞

游戏MineWindow.LockScreen创建计时器并保存_timerIdLock。UnlockScreen隐藏Btn_listMask、移除计时器，但不清零_timerIdLock；超时回调同样只隐藏遮罩。辅助原先把非零计时器编号当成仍在锁屏，会导致后续采矿、矿图发布永久被阻止。实测原生方法反汇编确认此行为。

现在直接读取Btn_listMask.activeSelf判断真实遮罩。仍保留控件初始化、快速采矿动画、手动按压及单个在途采矿请求保护，不改写游戏计时器字段。

矿图在矿井请求回包确认后发布，先于日常任务队列所有权检查。日常任务忙时仍可观察地图，但不会抢占其在途请求。已有采矿请求未确认时不发布扣库存后的中间快照，不改变nonce，不重复发送道具。

## 状态显示

新增mine-execution62.txt原生执行反馈，与现有矿图在同一读取批次获取。区分计划已写入、镐子/炸药/地钻/拾取实际发送、等待对应回包，以及遮罩、动画、手动按压、控件初始化、日常任务收尾等阻塞状态。

不再因矿图为空直接要求重新应用补丁。普通等待不会新增振动提醒。日志导出包含矿井执行状态。该反馈仅用于显示，不触发动作或改变路线。

## 录制步数异常

旧版编辑步骤和编辑地图会自动切换为手动录制，现改为独立暂停模式。新增停止录制/暂停复刻，默认不录制，首次升级暂停遗留录制。只有主动开始或继续补录才捕获新动作；复刻与暂停时不会后台导入事件导致步数上涨，未导入事件保留，继续补录时恢复。已有记录不清空。

## 验证与范围

57项本地回归检查通过。新增真实非零残留计时器场景，验证镐子、炸药、地钻发送、正确回包后继续下一格；真实遮罩、动画、手动按压和初始化仍不消耗；外部任务所有权只阻止发送、不阻止观察；在途请求不发布中间nonce。新增Java反馈解析、过期和损坏状态忽略验证。

签名后最终APK提取runtime.bytes，以独立游戏密钥解密，逐字节比对生成DLL及CLR元数据；资源、DEX指纹、嵌入源码及原证书签名验证通过。继续保留0.61的打包加密保护，不启用高频游戏定时器。

这是针对本次矿井等待及状态误报的修复，未改动其他日常功能策略。未连接用户手机，尚不能确认设备实际运行结果。

APK SHA-256：{h(apk.read_bytes())}
运行资源 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；回归：python tools/run_checks43.py。日志build/build62.log、build/regression62-final.txt、build/v62final_*.log。源码包包括离线工具链；APK单独提供。
'''
(out/'Check_0.62.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.62_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.62.md','Check_0.62.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.62.md']},ensure_ascii=False,indent=2))
