# 像素助手

像素游戏 Root 权限自动工具。当前源码版本：**1.07**。

## 项目内容

- `src/`：Android 悬浮窗、日常调度、矿井录制与复刻、Root 通信。
- `tools/`：运行程序集生成、打包、检查脚本与回归夹具。
- `res/`、`AndroidManifest.xml`：Android 应用资源和清单。
- `assets/`：构建与校验所需的原始、稳定和当前运行资源。
- `build/static_assets/`：运行程序集生成所需的四个模板，必须保留。
- `VERIFY_1.07.md`：当前改动及验证范围；`README.txt` 包含历史说明。

## 构建

在 Linux x86_64 上安装 Java、Python 3、GCC、curl 和 unzip，然后执行：

```bash
bash build.sh
```

脚本会自动下载缺少的 Android/Java 构建工具，并安装 `dnfile`、`dncil`。完成后生成 `PixelHelper_1.07.apk`。如果系统只有 `python3` 命令，请配置 `python` 指向 Python 3。

正式签名私钥不提交到公开仓库。默认构建会在 `signing/` 生成本地测试密钥；测试签名不能直接覆盖已安装的正式签名版本。已有私有密钥的维护者应在本地保留同一路径，避免更换签名。

## 当前复刻检查

构建完成后可执行：

```bash
python tools/check_all_replay107.py
python tools/check_replay107.py
python tools/check_control107.py
python tools/check_recovery106.py
```

这些检查覆盖四组 415 个已保存状态、匹配回包后持久推进、每一步后重启恢复、待确认请求日志、重连和道具后快照缺失。检查为本地模拟与编译校验，不能替代手机实测。

## 本次同步

此前仓库只保存了部分 Java 文件，构建脚本、运行资源与工具没有完整同步。现在采用解压后的项目文件维护源码，保留必要的 `.bytes` 输入；不把完整源码 ZIP 作为单个 Git 文件上传。工具链缓存、历史编译产物和签名私钥均不入库。
