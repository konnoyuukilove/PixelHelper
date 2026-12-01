from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output49';out.mkdir(exist_ok=True)
rows=(p/'build/regression49-final.txt').read_text().splitlines();assert len(rows)==42 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.49.apk';shutil.copy2(p/'build/final49-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/dispatch_daily23.py','tools/latency32.py','tools/check_dispatch54.py','tools/check_array_types52.py','src/com/yuuki/egskip/MainActivity.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.49：派遣加速修复

## 原因

截图中02:56:25发出加速，02:56:40超时，随后批次进入等待。检查游戏原生协议后发现，0.48错误地把35815（M2C_UpdateTavernLvResponse，酒馆等级/经验/剩余次数更新）当作加速确认。加速使用35814请求，实际任务状态经35810（M2C_UpdateTaskResponse）更新，并没有对应的独立加速确认包。因而任务已完成，也可能等到15秒超时。

本地直接解密此前交付的0.48运行文件，复现“35814加速 → 35810目标任务完成 → 无35815 → 等待并超时”。同一组状态在0.49会发出35813领取请求。

## 本次修改

- 35810原生处理完成后，按待处理的任务ID读取原生任务状态。只有目标确认为完成状态2，才确认本次加速并继续领取。
- 35815只保留原生等级、经验和次数更新，不再解除加速等待。原生派遣页面的原有次数回调保留。
- 无关任务完成、目标仍进行中、缺少目标都不会作为加速成功，也不会因此再次扣钻。
- 补充加速完成回包日志；仍严格串行，领取后等待原生删除回包再继续。

保留：已完成任务优先领取；可派遣数量≥10且有进行中任务才加速；只派卷轴；达到自定义保留数量停止新派遣，仍可领取完成任务。刷新、派出、领取继续使用原来的匹配确认与数据核对。真实没有目标状态更新时仍按15秒超时及60秒退避后重新查询处理，不盲目重发付费操作。本次没有扩大钻石使用范围。

0.48的商店买满、按需施肥、独立诊断窗口与竞技场/十连栈错误修复保留；挖矿亮框分类和洗练停止规则保留。

## 安装

覆盖安装后点击“首次准备 / 更新并启动游戏”，重开游戏，保持“日常自动”开启。仅安装APK不会替换游戏中已加载的旧运行补丁。沿用原签名，无需卸载清数据。

## 检查

42项本地回归通过。新增检查直接比较0.48旧运行文件和当前生产CIL，覆盖无35815时完成领取、无关/未完成更新拒绝、迟到目标完成、10次边界、保留数量及原生任务更新通知保留。原有派遣顺序、两种回包到达顺序、异常恢复和真实超时退避继续通过。279个修改方法完整方法栈/引用数组粗类型扫描无标记错误。Java/D8编译、APK签名及资源/DEX指纹检查通过。

没有连接用户手机；截图不足以证明所有网络异常都由该问题造成。修复了可复现的确认包映射错误，实机结果仍需更新补丁后确认。

APK SHA-256：{h(apk.read_bytes())}
运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

完整源码含构建依赖、原始文件、签名材料、升级夹具及测试记录。构建：bash build.sh；检查：python3 tools/run_checks43.py。记录：build/regression49-final.txt、build/v49final_*.log。
'''
(out/'Check_0.49.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v49.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.49_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.49.md','Check_0.49.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.49.md']},ensure_ascii=False,indent=2))
