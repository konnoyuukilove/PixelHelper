from pathlib import Path
import zipfile,hashlib,json,shutil,io,re
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output77';out.mkdir(exist_ok=True)
rows=(p/'build/regression77.txt').read_text().splitlines();assert len(rows)==75 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.77.apk';shutil.copy2(p/'build/final77-signed.apk',apk)
h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as embedded:
  for f in ['src/com/yuuki/egskip/OverlayService.java','src/com/yuuki/egskip/MiningControl.java','src/com/yuuki/egskip/MainActivity.java','src/com/yuuki/egskip/MineRoute56.java','tools/build_runtime.py','tools/refine49.py','tools/check_refine71.py','tools/check_scheduler72.py','tools/daily_runtime.py','tools/manor46.py','src/com/yuuki/egskip/RootOps.java','tools/daily_manor.py','tools/trace52.py','tools/check_fertilizer73.py','tools/check_smooth73.py','tools/mine_speed74.py','tools/check_mining74.py','tools/Playback74Test.java','tools/check_speed74.py','tools/Gold75Test.java','tools/check_gold75.py','tools/check_gold_native75.py','tools/ore49.py','tools/RangeGuard58Test.java','tools/DescentRoutingTest.java','tools/MinePlannerTest.java','tools/PlayerRoute56Test.java','tools/check_refine76.py','tools/check_root_host.py','tools/check_refine49.py','tools/check_record_control53.py','tools/check_mine77.py','tools/Playback77Test.java','tools/check_all77.py']:
   assert embedded.read(f)==(p/f).read_bytes(),f
report=f'''# 像素助手0.77：普通地图宠物品级导致复刻误停

## 本次真实故障

用户最新录制共4组415条。187038深度的当前快照与第4组第40/110步录制前状态重合108格，地形和资源仅一处不同：全局格1122300，录制为普通蛋9001，当前为蓝蛋9002，地面状态相同。它位于普通地图中，行号末尾49，而不是旧代码限定的99奖励行。

旧代码只在99行忽略宠物品级差异，导致该普通地图被错误判为“当前矿格状态没有对应录制步骤”。最后一笔格1122226的镐动作已确认成功，随后没有新计划，不是本次库存或金蛋暂停。

## 修复

固定宠物位置的普通蛋/蓝蛋随机品级不再作为普通地图的不同身份，保留地面状态核对；普通地图与奖励行的已手动捕捉空宠物格均可接回录制。普通矿格的资源、地形与挖掘进度仍严格核对，未知资源和不相符的地形不放行，不改录制落点、不自动绕路。

当前快照现恢复为第4组第40/110步：使用镐1026，格1122232，当前窗口索引105；它是最后成功格1122226的正下方，完全来自用户原录制动作。

金蛋9003统一暂停保持：无论是否在范围道具内、是否解锁或包着石头，只要在当前附近矿格中识别到就停止后续自动采矿，手动处理后重新检查。不会因为忽略普通蛋/蓝蛋的随机品级而放过金蛋。

## 暂停原因导出

新增独立的矿井规划状态文件，记录暂停/等待/已规划原因、快照nonce、深度、目标格与工具。规划状态随现有计划写入同一轮辅助命令，只在地图/设置变化或实际暂停时更新；同一已处理快照不重复写。

轻量自动导出、完整导出以及运行汇总都会包含“矿井规划状态.txt”，避免只看到原生“等待有效动作计划”而丢掉助手端具体暂停原因。诊断文件独立于游戏原生提醒输入，避免把自己的暂停原因重新读成必须永久暂停的命令。诊断写入失败不阻断采矿；原采矿计划写入失败仍保留原退出码。

## 验证

75项本地回归通过。新增566项JVM断言，使用本次真实上传的当前快照、完整快照、415条示范和原始确认事件：真实停点恢复原动作；397个非金蛋原状态逐条核对原目标和工具；18个金蛋原状态均暂停；137个真实普通/蓝蛋品级交换状态保持同一原动作；普通矿格变化、宠物地面进度改变、未知非宠物替换仍停止。原始事件中存在本次目标步骤的确认记录。

旧220状态、199连续平移状态、33次道具及其他地图/主线隔离检查保持；0.76洗练SS+/SSS数量选择和持久化、0.75金蛋保护、肥料及其他日常回归通过。实际主机shell验证轻量/完整导出包含助手端暂停原因和快照标识。最终APK签名与独立密钥反解校验通过。

没有连接用户手机实测；上述为本地JVM、生成原生字节码及实际主机shell检查。不会保证未录地图也能按原路线执行。

## 安装

覆盖安装0.77 → 首次准备 / 更新并启动游戏 → 进入矿井 → 按记录复刻。已有4组录制保留，不用重新录制。

APK SHA256：{h(apk.read_bytes())}

验证记录：build/regression77.txt、build/v77_*.log；本次用户数据回归样本位于tools/fixtures77。
'''

(out/'Check_0.77.md').write_text(report)
files={p/n for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']}
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','native64-expected65.txt','ad_audit68.json','ads68-*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
required=set()
for test in (p/'tools').glob('check*.py'):required.update(re.findall(r'runtime_v[0-9]+\.bytes',test.read_text()))
files={f for f in files if f.parent.name!='upgrade_fixtures' or f.name in required}
dst=out/'PixelHelper_0.77_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.writestr('START_HERE.txt',report);z.write(out/'Check_0.77.md','Check_0.77.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.77.md']},ensure_ascii=False,indent=2))
