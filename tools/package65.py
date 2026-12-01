from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output65';out.mkdir(exist_ok=True)
rows=(p/'build/regression65-targeted.txt').read_text().splitlines();assert len(rows)==6 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.65.apk';shutil.copy2(p/'build/final65-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
assert h((p/'assets/runtime.bytes').read_bytes())==(p/'build/native64-expected65.txt').read_text().strip(),'native runtime unexpectedly changed'
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['src/com/yuuki/egskip/MineRoute56.java','tools/check_backtrack65.py','tools/Backtrack65Test.java','tools/check_independent_mine64.py','tools/manor46.py','tools/mine_interlock63.py','tools/check_mine_main63.py','tools/check_mine_lock62.py','tools/check_crypto61.py','tools/daily_fixes60.py','tools/ore48.py','tools/ore49.py','tools/manor46.py','tools/check_record_control53.py','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/RootOps.java','README.txt']:
   assert src.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手 0.65：已录的上方目标不再按深度跳过

## 修正

旧版MineRoute56.choose在遍历录制步骤时，只要目标行高于当前深度两排，就直接continue。即使记录中明确有这个目标，当前格仍有镐或道具，也会跳过，继续后面的向下步骤。

删除了这条按深度跳过的判断。仍按录制步骤顺序处理目标；已挖空且无资源的非范围目标可以跳过，正在等ACK、缺镐、范围道具保护及原有地图识别逻辑保留。没有增加新的自动寻宝或自动改路线规则。

这项修正适用于确实存在于所选录制路线中的动作。如果某次手动操作曾被旧版漏存，或自动匹配选择了另一条同类地图路线，仅凭一张截图无法补齐。本版不把用户手动拿过和助手成功保存混为一谈，也不凭图生成不存在的记录。

## 导出核对数据

“矿井录制 / 复刻 / 编辑” -> “导出全部地图到下载目录”：仍导出下载/像素助手记录/矿井示范.txt；如果游戏原始事件存在，还会只读导出最近32MB为矿井原始事件.log。导出不改变已保存步数、导入游标、地图分组或游戏源日志。原始事件文件可能从一帧中间开始，核对时需按完整事件帧处理。

核对具体地图的漏拿问题，需要实际导出的记录和原始事件，区分已录步骤被跳过、旧版漏存或同类地图路线选错。

## 验证

先运行新增回归用例，旧代码在上方第三排的目标处错误选择下方位置38而失败；删除判断后用例通过。用例覆盖185906深度下上方2至6排的镐、道具及免费拾取，录制炸药/地钻、等待ACK、确认收取后才转向下方，以及镐不足时暂停。

六项针对性检查通过：新增回头拾取用例、真实141步旧记录及70个启用前态、控制器录制/复刻/ACK/超时、范围奖励保护、地图分组和恢复/补路。补充显式原始事件导出检查，确保不改记录和游标。未为这一行Java判断变化重复运行未改动的所有原生功能测试。

最终APK原证书签名及独立游戏密钥反解校验通过；游戏运行文件SHA与0.64完全相同，prepared_code保留64。已完成0.64准备的用户覆盖安装并重开悬浮面板即可；从更早版本更新的用户仍须首次准备。原记录保留，不要求重录。

未在用户手机实测，当前尚未拿到用户这次实际的导出记录，因此不能承诺截图里每个漏拿目标都属于同一种原因。

APK SHA-256：{h(apk.read_bytes())}
游戏运行资源 SHA-256（与0.64相同）：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

检查记录：build/backtrack65-before.log、build/backtrack65-after.log、build/regression65-targeted.txt、build/v65target_*.log、build/export65.log、build/build65.log。
'''
(out/'Check_0.65.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.65_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.65.md','Check_0.65.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.65.md']},ensure_ascii=False,indent=2))
