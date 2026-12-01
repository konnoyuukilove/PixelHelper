from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output67';out.mkdir(exist_ok=True)
rows=(p/'build/regression67.txt').read_text().splitlines();assert len(rows)==62 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.67.apk';shutil.copy2(p/'build/final67-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/scheduler67.py','tools/check_scheduler67.py','tools/daily_manor.py','tools/daily_runtime20.py','tools/adventure_runtime18.py','tools/reconcile28.py','tools/build_runtime.py','tools/check_fertilizer66.py','tools/check_crypto61.py','src/com/yuuki/egskip/ExecutionStatus.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/RootOps.java','src/com/yuuki/egskip/MineRoute56.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.67：庄园调度停滞、空阶段等待与日志堵塞

## 上传日志核对

上传的完整诊断实际为助手构建0.66，游戏补丁SHA为a7a7981a0bf880847fb643b43f3259cb18344b857f004dd98e39341b36b5d365，与0.66一致。轻量汇总中“助手0.56”是旧版硬编码文字，不能据此认为用户没更新，本版修正。

最后一次庄园查询16:06:54发出、16:06:55回包。16:09:33的运行判断中pending为空、庄园阶段6。代码存在可复现的通道错位：全局成熟检查farm20查询庄园并持有farm_data通道，但没有把庄园阶段从6（商店查询）衔接回生长检查。回包将调度转到庄园服务后，商店请求被自己的庄园通道阻挡，早退到end，直到180秒通道超时才恢复。本地用0.66真实生成IL复现无操作、worker_phase=6、serial_family=farm_data；修复后立即发送符合时间和库存条件的施肥请求。

上传的当前日志另有4次每日冒险奖励领取，其中3个相邻间隔不超过10秒。未取得当时每次完整次数响应，不能断言全部是失败；代码确实缺少回查无进展保护，本版补上。

上传崩溃记录的最新时间是11月11日19:23，不是11月13日此次停滞时刻。本版不把历史IL2CPP崩溃当作此次停滞的已证实原因，也不宣称修复了所有原生崩溃。

## 修正与加速

1. 所有farm_data查询发送时设置正确的后续庄园阶段；无在途请求时可恢复旧的错位租约。有请求在途时不切换、不补发消费。
2. 回包后的既有续跑中，最多连续跳过14个空服务槽，找到下一个可执行任务；有请求立即退出等待。没有新增循环定时器、工作线程访问游戏对象、修改原生一秒计数或缩短服务器等待超时。普通计时器维持原来单槽扫描。
3. 每日冒险领取后回查次数未变化，暂缓5分钟，转下一个任务；次数已变化则允许领取剩余次数。不会把无进展当成功或记每日完成。
4. 定时保存改成轻量快照：仅复制当前状态和有界日志，不每30秒扫描所有旧进程/崩溃记录及完整logcat，减少对矿井规划、洗练状态检查和开关共用执行队列的占用。手动完整导出保留。
5. 显示上次请求时间、最近定时到期；运行判断增加通道归属、开始时间、检查预算和各等待期限。修正汇总版本文字。
6. 保留0.66小肥25～35分钟、大肥55～65分钟、每轮最多1个且不替代规则；整片采摘/收获/补种重置所有受影响地块的防重复标记，不只第一块。其他仍生长地块不解除保护。

保留矿井与主线开关隔离、按录制路线回头拿上方目标、ACK串行、材料不足暂停及原有每日完成记账。网络响应、服务器限制及必要动画时间不由助手保证；没有实机速度倍率测量，不宣称所有功能固定提速多少倍。

## 安装

覆盖安装0.67，然后打开助手点击“首次准备 / 更新并启动游戏”，必须重新应用本次游戏补丁。已有设置与矿井记录保留，不用重录。更新准备会关闭并重开游戏。

## 验证范围

62项本地检查通过。新增生产IL测试先复现旧版停滞，后验证查询衔接、既有租约恢复、消费在途互斥、四种每日冒险的无进展/有进展处理、同轮空槽扫描找到商店、预算上限、普通计时器不加速、整片收种肥料标记重置。主机执行检查验证定时轻量导出不调用logcat，手动完整导出仍独立验证。

全量检查涵盖游戏补丁栈与异常区、签名/独立游戏密钥反解、完成记账与期限、商店、派遣、庄园/矿井串行、公平调度、路线录制复刻、主线开关、洗练与道具保护。最终APK原证书签名验证通过；独立游戏密钥反解APK内资源，逐字节核验DLL及CLR元数据和DEX指纹。尚未在用户手机实测。

APK SHA-256：{h(apk.read_bytes())}
运行资源SHA-256：{m['runtime']}
证书SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb
记录：build/scheduler67-before.log、build/scheduler67-after.log、build/regression67.txt、build/v67final_*.log、build/build67.log。
'''
(out/'Check_0.67.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.67_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.67.md','Check_0.67.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.67.md']},ensure_ascii=False,indent=2))
