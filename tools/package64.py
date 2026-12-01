from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output64';out.mkdir(exist_ok=True)
rows=(p/'build/regression64-final.txt').read_text().splitlines();assert len(rows)==59 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.64.apk';shutil.copy2(p/'build/final64-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/check_independent_mine64.py','tools/manor46.py','tools/mine_interlock63.py','tools/check_mine_main63.py','tools/check_mine_lock62.py','tools/check_crypto61.py','tools/daily_fixes60.py','tools/ore48.py','tools/ore49.py','tools/manor46.py','tools/check_record_control53.py','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/RootOps.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.64：矿井独立执行修复

覆盖安装后点击“首次准备 / 更新并启动游戏”，进入矿井点“按记录复刻”。保留记录、分组和设置，不卸载、不清数据。

## 本次确定并修正的阻塞

0.63由辅助新增的矿井守卫检查主线IsInBossBattle及main_flight，只要主线标志或历史请求时间非零，就阻止矿井发送。用户截图正停在这条分支。该跨任务依赖现已删除：已打开的MineWindow以自己的遮罩、动画、按压状态及采矿回包为准，不需要先等待主线成功，不清空、不伪造主线结果。

开关写入存在整份旧mask被回写的路径：矿井重连先读取旧mask，界面回调又能晚于后续操作保存整份旧值。现增加按功能位更新的同步入口，成功后在工作线程保存设置；矿井只改bit21，界面回调只读最新值，不再写回旧mask。设置主线OFF后开启矿井，以及主线ON后矿井重连，两种原设置都要保留。准备页面无独立开关控件时改读保存的设置，不再得到全零配置。

旧bit2失败重试入口可能在可见主线bit5关闭时改写游戏自身自动挑战。主场景自动重启及主线失败重试现在只受可见主线开关控制；矿井页面不会执行主线自动重启入口，旧隐藏位不再绕过主线OFF。

## 防止后台队列长期挡住矿井

保持正在发送的庄园请求及回包完整。一轮给庄园的机会包含查询和一个已确认动作，随后释放该租约给挖矿，避免一整批最多36个庄园动作持续占用。录制模式及其他任务在途保护保留；未改变施肥数量、购买策略或游戏数据。

## 本地验证

59项本地检查通过。新增生产IL执行用例覆盖：主线战斗标志真/假、历史时间为零/很久之前/当前/未来，矿井仍能发送第一镐，接收匹配回包并继续第二镐；游戏自动挑战字段保持OFF。旧隐藏重试位不能启用主线，明确主线ON仍可在矿井外工作。

实际Root控制脚本验证了主线OFF -> 开矿 -> 重连仍OFF，显式主线ON -> 重连仍ON；同时检查手机路径映射后的真实feature32文件及保存值。Java控制器验证矿井录制/复刻只改自身位，界面迟到回调不保存整份mask。庄园在途请求不被抢占，回包确认后可发采矿请求。

原有矿井遮罩、动画、按压、请求去重、ACK身份、超时及晚到回包保护继续检查。APK使用原证书；签名后从最终APK提取并以独立游戏密钥解密运行文件，与DLL逐字节一致，资源、DEX及嵌入源码一致性通过。

未连接用户手机。本地用例不是手机实测，不能据此承诺所有服务端超时都已经解决；本次针对截图明确阻塞分支、开关联动和队列占用修复。

APK SHA-256：{h(apk.read_bytes())}
运行资源 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

构建：bash build.sh；回归：python tools/run_checks43.py。记录build/build64.log、build/regression64-final.txt、build/v64final_*.log。
'''
(out/'Check_0.64.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.64_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.64.md','Check_0.64.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.64.md']},ensure_ascii=False,indent=2))
