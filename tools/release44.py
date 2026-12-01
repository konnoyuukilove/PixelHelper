from pathlib import Path
import zipfile,hashlib,json,io,shutil
p=Path(__file__).resolve().parents[1];r=p.parent
apk=p/'build/final42-signed.apk';h=lambda b:hashlib.sha256(b).hexdigest();m=json.loads((p/'runtime_manifest.json').read_text())
assert h((p/'assets/runtime.bytes').read_bytes())=='424c92a7a76caea58cbe571c48c7f08286b0a238a9c16b680dff183c81e7162e'
assert 'Execution status:' in (p/'build/check-status44.log').read_text() and 'Traceback' not in (p/'build/check-status44.log').read_text()
with zipfile.ZipFile(apk) as z:
 assert h(z.read('assets/runtime.bytes'))==m['runtime'] and m['runtime'].encode() in z.read('classes.dex')
 with zipfile.ZipFile(io.BytesIO(z.read('assets/developer_source.zip'))) as s:
  assert 'overlay_edge' in s.read('src/com/yuuki/egskip/OverlayService.java').decode()
  assert not any(n.endswith(('.p12','.jks','.keystore')) for n in s.namelist())
shutil.copy2(apk,r/'PixelHelper_0.42.apk')
v={'apk_sha256':h(apk.read_bytes()),'runtime_sha256':m['runtime'],'apk_bytes':apk.stat().st_size,'versionCode':42,'game_runtime_unchanged_from_v41':True,'device_ui_test':False}
(p/'build/package42-verification.json').write_text(json.dumps(v,indent=2))
report=f'''# 像素助手0.42：透明小浮标与边缘隐藏

收起后改为44dp×44dp透明浮标，移除大块底色及完整状态长句。仅显示小星标和“运行、等待、停止、异常、待启”等短状态；文字带轻微阴影，方便在不同游戏背景上辨认。展开后仍可查看完整执行状态及日志。

拖动到左右边缘24dp范围松手，自动收起为18dp×44dp窄边签。点击边签展开面板，也可直接把边签拖回屏幕中间恢复小浮标。展开面板也可拖到左右边缘收起。边缘模式保留有颜色的状态点。

只在点击松手且没有超过移动阈值时展开或收起；拖动不会同时触发点击。取消手势不切换面板。位置与左右隐藏状态保存，重启悬浮服务后恢复；屏幕尺寸改变后重新约束位置。展开时将面板移入屏幕，收起返回浮标原位置。隐藏使用实际18dp窗口，不依赖负坐标，因此不会残留一大块透明触摸区域。

展开面板外层改为半透明，功能按钮保留可读性。本版只修改助手界面和版本标记，游戏运行文件与0.41逐字节一致，不更改抢矿、派遣或其他日常逻辑。

验证：Java完整编译、D8、APK签名验证通过；内置游戏运行文件及DEX指纹一致性核对通过；原有状态格式、运行/停止/等待判定和轮询检查通过，相关源码检查已适配短状态显示。没有为本次可逆界面修改增加新的单元测试。没有连接Android手机或模拟器，实际透明度与触摸体验尚未设备验证。

覆盖安装后重新打开悬浮窗即可使用。此次界面修改不要求重新替换游戏运行文件。

versionCode42，版本0.42-transparent-edge。
APK大小：{v['apk_bytes']}字节。
APK SHA-256：`{v['apk_sha256']}`。
游戏运行文件SHA-256（沿用0.41）：`{v['runtime_sha256']}`。
'''
(r/'检查记录_0.42.md').write_text(report)
files=set()
for n in ['README.txt','AndroidManifest.xml','runtime_manifest.json','build.sh']:files.add(p/n)
for folder in ['src','tools','res','assets','signing','toolchain/python']:
 files.update(f for f in (p/folder).rglob('*') if f.is_file() and '__pycache__' not in f.parts and not f.name.startswith('.'))
for pattern in ['original.dll','xxtea.so','*.log','runtime_manifest_v*.json','upgrade-v27.bytes','upgrade_fixtures/*','static_assets/*','userlogs*/*','regression*.txt','root43-rerun.txt','package4*-verification.json','v40_source_*.py','crash35/*']:
 files.update(f for f in (p/'build').glob(pattern) if f.is_file())
for n in ['toolchain/ecj.jar','toolchain/android35.jar','toolchain/sdk/android-15/aapt','toolchain/sdk/android-15/zipalign','toolchain/sdk/android-15/lib/d8.jar','toolchain/sdk/android-15/lib/apksigner.jar','toolchain/sdk/android-15/lib64/libc++.so','toolchain/sdk/android-15/lib64/libc++.so.1']:files.add(p/n)
dst=r/'PixelAnimationHelper_0.42_maintenance_private.zip'
with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(files):z.write(f,Path('egskip')/f.relative_to(p))
 z.write(r/'检查记录_0.42.md','检查记录_0.42.md')
with zipfile.ZipFile(dst) as z:assert z.testzip() is None and 'egskip/signing/egskip-v09.p12' in z.namelist()
print(json.dumps(v,indent=2));print('maintenance_bytes',dst.stat().st_size)
