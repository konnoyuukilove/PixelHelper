from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output52';out.mkdir(exist_ok=True)
rows=(p/'build/regression52-final.txt').read_text().splitlines();assert len(rows)==45 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.52.apk';shutil.copy2(p/'build/final52-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/check_tool_conservation57.py','tools/ToolConservationTest.java','src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MinePlanner.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MainActivity.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.52：镐优先与分类按钮对齐修复

## 这次错误与修正

0.51在工具评分中加入“推进层数”和爆炸范围内所有砖块的镐数，并允许纯下挖时使用工具。一个道具能覆盖许多普通砖时，得分经常高于用镐，导致持续消耗炸药/地钻。这不符合“主要用镐，多资源或困难路线才用道具”的要求。

0.52取消这种评分，不再把普通空白下挖距离、大片无关砖块或单个道具补给当作消耗稀有道具的理由。默认动作回到镐挖，保留普通砖1镐、完整石砖2镐、已标记裂缝石剩1镐的成本计算。

## 道具触发条件

道具仍受已有开关和库存限制，并须符合以下任一条件：

1. 多资源集中：至少3个确实需要开挖的目标，共至少3镐；或至少2个需要开挖的目标，共至少4镐。免费奖励不凑数，旁边的大量无关普通砖也不凑数。
2. 困难路线：当前最省镐路径本身至少8镐、包含至少3块仍需2镐的完整石砖；道具须覆盖当前开路动作、至少2块这种石砖和至少4镐的路线工作量，并覆盖该路线至少一半的镐数。

先确认资格，再比较工具可替代的实际目标和路线工作量。仅仅能“多推进几层”不会触发道具。一个石砖、已裂石砖、两个一镐即可拿到的奖励、单独捡一个道具，均不会因此消耗炸药或地钻。真正成片的困难石墙仍可使用工具；没有额外规定“所有情况都禁用工具”。

选中的免费奖励先直接拾取；镐库存为0时暂停等待恢复，不自动切换成持续烧道具。地面免费镐补给仍可以领取。选择道具时，状态显示“多资源集中”或“困难路线”，附目标数或路径镐数、一次道具和预计减少的操作次数。估算仍以真实回包校正。

沿用百层矿排保护、未知资源/需提醒资源保护、优先级、药水与蛋策略、对应回包和地图nonce校验。冲百层方向和逐笔等待匹配回包不变。已经发出的动作不会因升级或改设置被撤销；新策略作用于后续规划。

## 分类窗口对齐

放大图里顶部“宠物/其他”换行后下沉，是水平LinearLayout按文字基线对齐且各项高度不同造成的；宝箱最后一行按钮变宽，则与空白占位没有相同边距有关。

分组条取消基线对齐，统一按字体行高计算高度并居中，宠物使用短标题；两列资源卡片也取消基线对齐，并按相同字号/行数统一高度。空位与真实按钮使用一致的权重和左右边距，因此“宝箱·高级”的列宽与上一行一致。优先级长文字保留更多行，内容区仍可滚动。

界面已编译验证，没有连接用户手机，不能把这些布局约束当成实机视觉验收。

## 安装

本次只修辅助里的规划和界面，游戏运行补丁与已交付0.51逐字节相同。已完成0.51准备的用户覆盖安装后重开辅助及悬浮窗即可，不需重新标记或替换游戏补丁；未准备过的用户仍可点击“首次准备 / 更新并启动游戏”。

先前手动关闭的道具开关会保持关闭。需要条件使用时再打开“条件使用炸药 / 地钻（默认镐挖）”，不会自动替用户重新开启。

## 检查

45项本地回归通过。新增检查模拟连续10次普通砖矿图更新，在炸药/地钻库存各1000的情况下，10次都选择镐；同时验证单个拾取、两个便宜奖励、单个石砖、裂缝石、与当前路线无关的石头均不触发道具，多份昂贵奖励与确实困难的长石墙可以触发，免费拾取、无镐暂停和关闭工具开关均保留。原有分类、优先级、百层矿排、回包互斥、派遣及日常功能检查通过。

交付的加密运行补丁与0.51夹具字节完全相同；原279个修改方法检查仍通过。Java/D8、APK签名及资源/DEX指纹检查通过，使用原证书。实际消耗、界面显示和网络时序仍需更新后实机确认。

APK SHA-256：{h(apk.read_bytes())}
游戏运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

源码含构建依赖、原始文件、签名材料、升级夹具及回归记录。构建：bash build.sh；检查：python3 tools/run_checks43.py。记录：build/regression52-final.txt、build/v52final_*.log。
'''
(out/'Check_0.52.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.52_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.52.md','Check_0.52.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.52.md']},ensure_ascii=False,indent=2))
