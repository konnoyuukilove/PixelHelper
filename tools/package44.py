from pathlib import Path
import zipfile,hashlib,json,shutil
p=Path(__file__).resolve().parents[1];out=p.parents[1]/'output';out.mkdir(exist_ok=True)
checks=(p/'build/regression44-final.txt').read_text().splitlines();assert len(checks)==36 and all(x.endswith(' 0') for x in checks)
assert 'V44 live-PID recording' in (p/'build/root44-final.txt').read_text()
apk=out/'PixelHelper_0.44.apk';shutil.copy2(p/'build/final44-signed.apk',apk)
m=json.loads((p/'runtime_manifest.json').read_text());h=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(__import__('io').BytesIO(z.read('assets/developer_source.zip'))) as src:
  assert 'tools/serial47.py' in src.namelist() and 'last-alive-game-pids' in src.read('src/com/yuuki/egskip/RootOps.java').decode()
report=f'''# 像素助手0.44：串行批次、庄园续接与异常记录

## 依据与修正

本次用户日志明确显示已加载0.43指纹，日常与普通战斗跳过开启；有庄园查询回包但没有对应施肥请求，也没有庄园商店查询/购买请求。旧实现存在庄园回包未优先续接、快照过期后直接跳过该批、其他任务与独立派遣交叉发请求的问题。本版修复这些可确认的调度缺口；没有声称已经在用户账号上施肥或购物成功。

自动任务改为同一时间一个任务批次：查询、执行、真实回包确认、继续处理该批剩余次数和奖励、收尾，再换下一项。派遣保留原协议上下文用于关联回包，但不再与另一个日常同时发请求；抢矿请求也不再被停放后另发新任务。Unity对象操作仍在游戏原生主线程定时器上进行，不新增操作游戏对象的后台线程。

已确认完成的每日项保留按真实服务器刷新点、角色分别保存的完成记录，重启后仍跳过；低频未确认项默认一小时复查，实际广告冷却/资源到期时间仍按回包计算。每日冒险四类无可执行次数后按固定一小时端点复查，重复经过循环不会延后该端点。庄园、派遣、矿场、金币等一天内多次到期的内容继续按到期或实际刷新唤醒。未确认、无资源、超时均不记成完成。

庄园查询、施肥、收获、猫灵及商店回包返回后优先续接所属步骤，避免数据被其他日常拖到过期。过期庄园快照重新查询，保留该批次；六块地逐块施肥，每次等待38404后重新查询，不根据发送动作假扣库存或假记成功。跨任务的活动快捷入口不会插入正在执行的庄园批次。庄园调度的额外服务机会只在批次之间生效。30分钟小肥优先、整单位匹配剩余时间、库存上限及他人庄园保护保留。

庄园/排位商店继续保留0.43的实际刷新复查和旧全日完成记录隔离；查询、筛选、购买、回包确认、重查库存按同一批连续执行。仍只购买原来授权范围内的免费/金币商品与排位每日种子，不扩大钻石购买范围。0.43诸神伤害结算页自动关闭、0.42透明小浮标和拖边隐藏均保留。

## 日志与闪退边界

新增庄园步骤、串行批次、施肥库存/地块/肥料/实际数量/剩余时间、商店判断、最后一次调度异常。原MainScene定时器两个Int32局部变量保持原位，复用现有合法签名增加第三个String用于保存异常，已做全体生成方法的局部变量与栈检查。

这次上传的闪退堆栈日期在11月7日至9日，最新为11月9日20:20；没有11月10日本次退出的新堆栈。因此本次闪退的原生根因仍未确认，不能宣布已彻底修复。已修复异常导出按进程无序输出可能挤掉新记录的问题，保留历次进程ID，增加仅本游戏最新原生退出记录回退；悬浮状态轮询检测进程退出/更换后自动保存一次异常，不必等重启游戏再导出。新异常仍需以真实设备记录判断。

这次用户日志也提供了匹配的37308 Success=1与随后矿位3/3，说明至少一次原版一键上阵抢矿补位已在用户游戏中得到确认；不是本环境连接用户手机得到的实测。

## 验证与安装

36项本地检查通过，包括六地施肥回包链、过期快照重查、购物查询/购买/重查链、串行等待排他、每日完成跨重启、固定小时端点、派遣推送先后序、超时/异常恢复、原版抢矿关联、元数据/栈/局部变量验证。并行和停放请求的旧测试已按用户要求更新为串行行为验证，没有通过停用检查掩盖失败。Root主机额外重跑通过：游戏PID事前记录、退出后自动抓取、仅游戏异常过滤和空缓冲保留旧记录。Java/D8编译、原签名验证、APK内置运行文件与DEX指纹一致性核对通过。所有模拟检查均不等同于手机真实运行。

覆盖安装APK → 助手重新应用游戏补丁 → 重启游戏 → 开启日常自动。不能只安装助手而继续使用内存中的旧游戏DLL。

版本：0.44-manor-recovery，versionCode44。
APK SHA-256：{h(apk.read_bytes())}
运行文件SHA-256：{m['runtime']}

## 继续维护

构建入口 egskip/build.sh；Linux下先 chmod +x toolchain/sdk/android-15/aapt toolchain/sdk/android-15/zipalign，再 bash build.sh。
回归入口 python tools/run_checks43.py，当前包含36项；单独Root主机检查为 python tools/check_root_host.py。
串行入口tools/serial47.py，庄园入口tools/daily_manor.py与tools/manor46.py，日志/异常导出src/com/yuuki/egskip/RootOps.java。
源码包含构建依赖、原版运行文件、静态模板、历史回归夹具、签名材料、用户本次日志和最终检查记录。签名材料用于继续覆盖安装，不要公开分享。历史检查日志保留用于追溯，最终结果以build/regression44-final.txt和build/root44-final.txt为准。
'''
(out/'Check_0.44.md').write_text(report)
logdir=p/'build/userlogs44';logdir.mkdir(exist_ok=True)
for f in (p.parents[1]/'upload').iterdir():
 if f.suffix in {'.txt','.log'}:shutil.copy2(f,logdir/f.name)
shutil.copy2(p/'assets/runtime.bytes',p/'build/upgrade_fixtures/runtime_v44.bytes')
files=set()
for name in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/name)
for folder in ['src','tools','res','assets','signing','toolchain']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','runtime.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','regression*.txt','root44-final.txt','check-serial47.log','v40_source_*.py','userlogs44/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
dst=out/'PixelHelper_0.44_Complete_Source.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(apk,apk.name);z.writestr('START_HERE.txt',report);z.write(out/'Check_0.44.md','Check_0.44.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None
print(json.dumps({f.name:{'bytes':f.stat().st_size,'sha256':h(f.read_bytes())} for f in [apk,dst,out/'Check_0.44.md']},ensure_ascii=False,indent=2))
