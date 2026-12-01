from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output72';out.mkdir(exist_ok=True)
rows=(p/'build/regression72.txt').read_text().splitlines();assert len(rows)==67 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.72.apk';shutil.copy2(p/'build/final72-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py','tools/check_scheduler72.py','tools/daily_runtime.py','tools/manor46.py','src/com/yuuki/egskip/RootOps.java']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.72：修复心跳正常、所有日常任务不执行

## 本次诊断确认

用户11月15日06:52的新诊断：游戏运行指纹2eff476a293a8492e006a83ecff0c8cef7c3a1fa7fa3ed9a87e82572e05972a0与0.71预期相同；日常开关ON；主场景定时器已进入，心跳1794696730（11月15日06:52:10）仍更新。但最后发送/回包均停在1794615081（11月14日08:11:21），busy67=1，pending为空、serial_owner67为空。

诊断开头“助手构建0.69”是RootOps中的旧硬编码，并不能说明用户安装旧版本。所附11月7日至11日崩溃记录属于历史记录，不能用于解释这次11月15日的无动作。

## 原因与修复

调度重入标志scheduler_busy52保存在持久状态中。该标志一旦残留为1，下一次启动仍继承1；调度每次最前面就跳过核心处理，但外部心跳/诊断继续刷新。因此表现为开关开启、心跳正常、全部任务停止。日志直接确认残留状态；无法仅凭这些日志确定最初中断发生在哪条指令。

修复在MainScene.OnInit时只清除旧调度忙碌标志。每次成功进入的调度区域增加真实CLR finally，正常退出和异常展开都会释放标志。真正的嵌套调用直接跳过拥有者区域，连finally也跳过，防止内层误清外层标志而重复发请求。异常处理先释放标志，再做异常文本转换与诊断。

不清空待确认RPC、每日已领记录、服务器冷却和任务进度。恢复后继续按原超时/回包逻辑处理，不靠重置账本重跑付费操作。保留0.71洗练属性选择与手动续跑、0.70矿井原步骤回放。

诊断构建号改为由AndroidManifest版本同步生成，避免后续继续显示0.69。

## 验证

新增测试直接反解实际发布的0.71运行文件，输入用户的残留状态：复现无请求、busy保持1、心跳继续更新。对0.72运行同样状态，主场景启动后busy清为0，随后恢复发送请求；待确认RPC和账本保留；真正的重入仍不发第二次请求；finally异常表、无非法ret、释放顺序及堆栈校验通过。

67项完整本地回归通过，包括新调度回归、洗练选择与手动续跑、220个矿井原状态和199步连续百层平移、广告、庄园、派遣、任务账本、主线隔离、元数据与完整方法栈检查。最终APK沿用原证书，独立游戏密钥反解后逐字节核对运行程序集、CLR元数据与DEX资源指纹。

未在用户手机实测；恢复请求的结论来自实际发布旧文件和用户状态的本地模拟，不能代替安装后真机确认。

## 安装

覆盖安装0.72，必须点击“首次准备 / 更新并启动游戏”，替换游戏内调度代码并重新进入主场景。保留原日常开关和其他设置，无需重录矿井或清空数据。

确认安装后的诊断显示构建0.72、busy不再长期为1，运行日志出现本次启动后的新请求/回包。仅看心跳更新时间不足以确认任务恢复。

APK SHA256：{h(apk.read_bytes())}

回归记录：build/regression72.txt、build/v72_*.log；真实残留状态：tools/fixtures72；实际0.71失败夹具：build/upgrade_fixtures/runtime_v71.bytes。'''

(out/'Check_0.72.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.72_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.72.md','Check_0.72.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.72.md']},ensure_ascii=False,indent=2))
