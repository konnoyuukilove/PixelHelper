from pathlib import Path
import zipfile,hashlib,json,shutil,io
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output48';out.mkdir(exist_ok=True)
rows=(p/'build/regression48-final.txt').read_text().splitlines();assert len(rows)==41 and all(x.endswith(' 0') for x in rows),rows
apk=out/'PixelHelper_0.48.apk';shutil.copy2(p/'build/final48-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as src:
  for f in ['tools/shop51.py','tools/trace52.py','tools/check_array_types52.py','tools/check_repairs53.py','src/com/yuuki/egskip/MainActivity.java']:assert f in src.namelist(),f
report=f'''# 像素助手 0.48：商店、施肥与稳定性修复

## 安装

覆盖安装0.48后，必须点击“首次准备 / 更新并启动游戏”，替换游戏运行补丁并重开游戏。仅覆盖助手APK不会自动替换已运行的游戏补丁。继续开启“日常自动”。沿用原签名，保留原开关及矿格亮框标记/洗练校准。

## 商店购买

排位赛商店：按原生本地化商品名识别“孕育之种”，购买当日有限剩余数量；不再把每日上限硬编码为2。999无限量哨兵不纳入每日买满。

庄园商店：免费商品与金币商品按服务端剩余限购数购买。钻石付费商品仍不在这次庄园授权范围。按现有余额计算可买数量，不足时记录余额不足并等待60秒重试。缺失价格对象不当作免费。

修复两处阻塞：原先打开UnionShopWindow本身会阻止自动购买；原先孕育之种配置查询没有使用原生商品绑定所用的字符串键。现在使用原生配置查询路径。购买严格按查询、匹配商店回包、购买、匹配商品回包、重新查库存继续处理；不会收到购买响应就假记全部完成。

完成的商店按原生刷新时间复查，最长一小时；旧版商店完成记录隔离，避免挡住修复后的首次扫描。勇者秘境两种类别处理完后也等待一小时，避免原先约6秒重复查询。未完成及多次任务继续按实际状态处理。

## 施肥

小肥料按30分钟，大肥料按60分钟。整小时优先大肥，剩余部分优先小肥；没有小肥时允许大肥完成剩余生长时间。每次数量受库存限制，等匹配回包后重新查庄园，按最新剩余时间继续，不使用旧快照连发。批次上限从6步提升至36步，允许六块地完成多步收种施肥。

用户这次记录是剩249秒、小肥0、大肥1404：旧逻辑要求至少剩3600秒才用大肥，导致一直不用；新逻辑允许用一份大肥完成末段。需要说明：末段使用整份肥料会损耗多余加速时间，并非无损消耗策略。若已有小肥则优先用小肥完成短末段。

## 诊断窗口

“读取游戏运行诊断”和“查看运行日志”改为独立滚动窗口，顶部、底部、复制全部及关闭按钮固定，不再让长输出把主页按钮推到下方。保留完整内容复制及下载目录日志导出；诊断版本标签与实际0.48一致。

## 闪退排查与修复

收到的运行指纹94965d95ef92a6c80e9c23e16ffc904d19cb580c3327b380258df5f140f15b78对应0.46，19:23:11的UnityMain为原生SIGSEGV/SEGV_ACCERR，崩溃相对地址libil2cpp.so+0x1a0b1cc。与记录BuildID一致的原生库反汇编显示，此处正读取解释器引用数组的长度，数组操作数无效。

完整方法检查发现可复现的实际补丁错误：竞技场结算PeakJJCResultWindow.OnInit、十连SummonTenWindow.RefreshData替换SetUITimeout时弹出3项；原生静态方法只有2个参数。多出的pop会破坏表达式栈。现在改为只弹出两项，并返回正确的Int64零值。测试直接解密此前交付0.46运行文件，能复现两处方法栈错误；原版及本次修改后相应方法无此错误。

增加主线程调度重入保护；异常路径释放保护，嵌套进入不清除外层锁。新增最近任务和原生界面回调轨迹，供后续异常定位；轨迹写入失败被独立捕获，不影响原生回调与请求发送。仍执行串行任务，不通过多线程并发操作游戏对象。

这证明修复了真实栈破坏缺陷，但不能证明所有历史闪退都由同一原因造成，也不能保证已消除其他游戏原生崩溃。未连接用户手机，仍需更新补丁后实机复测；如再闪退，直接导出新的完整日志。

## 验证

41项本地回归全部通过；包含生成CIL/EH边界、已有功能、串行回包、库存限额、免费/金币范围、打开商店时购买、孕育之种多于2的有限额度、肥料边界及实际249秒场景、调度重入、可选诊断写入失败隔离。279个修改方法的完整方法栈/引用数组粗类型检查无标记错误；该检查不等价于完整CLR形式证明。Java矿井规划测试通过。Java/D8编译、APK v1/v2/v3签名与资源/DEX指纹一致性检查通过。

本地检查不等于手机运行验证。实机商店库存变化、界面显示、网络及游戏其他原生闪退仍需实际运行确认。已有挖矿、金蛋提醒、洗练三条SS以上停止规则及0.47亮框分类保留。

APK SHA-256：{h(apk.read_bytes())}
运行文件 SHA-256：{m['runtime']}
证书 SHA-256：0ffdba70aaba1a57ba775bfd2f011ab87c3a626ce280e20728ba5ec4a5582bdb

源码包含原版文件、构建依赖、签名材料、升级夹具及回归记录。构建：bash build.sh；检查：python3 tools/run_checks43.py。记录：build/regression48-final.txt、build/planner48-final.log、build/v48final_*.log。
'''
(out/'Check_0.48.md').write_text(report)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v48.bytes')
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.48_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.48.md','Check_0.48.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.48.md']},ensure_ascii=False,indent=2))
