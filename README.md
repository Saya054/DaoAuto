# DaoAuto 自动化导账工具

DaoAuto 是一个基于 PyAutoGUI 与 OpenCV 的桌面自动化项目，用于将用友 U8/T3、金蝶 KIS、T+ 等财务系统的账套数据自动完成「恢复 → 采集 → 转换 → 归档」流程。项目提供 PyQt5 图形界面（`MainUI.py`），结合数据库脚本与文件操作工具，以减少导账业务中的重复劳动。

> ⚠️ 本工具依赖 Windows 桌面环境及标准分辨率截图模板，当前不支持无图形界面或远程桌面会话环境。

## 预览

<img width="1378" height="1817" alt="图片2" src="https://github.com/user-attachments/assets/eaa906e6-e7af-46bd-a4d7-17e27d6d96b5" />

## 功能特性

- **可视化启动器**：基于 `PyQt5` 与 `qfluentwidgets` 的主界面，支持开始、日志、配置、自助报表等操作。
- **全流程自动化**：`AutoDBrestore.py`、`AutoDao.py`、`AutoChange.py` 分别负责数据库恢复、业务系统采集、数据转换，主流程由 `mainFunc.py` 调度。
- **健壮的运行监控**：后台线程安全解析 `temp/process.txt`，在进度写入 “完成” 后自动退出，避免 CPU 空转。
- **细粒度结果追踪**：运行日志写入 `logs/`，SQLite 数据库 `report.db` 中记录任务、状态与错误码（新增 `Error8` 用于标记转换失败）。
- **安全的结果查询**：报表界面 `ReportUI.py` 对查询字段做白名单校验并使用参数化 SQL，防止注入风险。
- **可扩展配置**：通过 `config.ini`、`modekey.json`、`imgpath.json` 自定义模式、模板与输出目录，支持首启自动生成默认配置。

## 目录结构速览

| 路径 | 说明 |
| ---- | ---- |
| `MainUI.py` | 图形界面入口，负责启动线程、刷新状态与托盘通知 |
| `mainFunc.py` | 主流程调度，串联恢复、采集、转换、归档步骤 |
| `AutoDao.py` / `AutoChange.py` | 基于 PyAutoGUI 的桌面自动化脚本 |
| `AutoDBrestore.py` | SQL Server 数据恢复逻辑 |
| `TsDBdriver.py` | SQL Server 操作封装，兼容 `pyodbc` 与 `pymssql` |
| `basicFunc.py` / `FileFunctions.py` | 文件、路径、压缩、进程等通用工具 |
| `ReportDbfunc.py` | `report.db` 的读写封装，含安全查询与错误码映射 |
| `tests/` | Pytest 覆盖报告模块核心能力的回归测试 |
| `config.ini`, `modekey.json`, `imgpath.json` | 运行时配置与模板路径 |
| `logs/`, `output/`, `backup/`, `temp/` | 运行时生成的日志、输出、备份、进度目录 |

## 环境要求

- Windows 10 及以上，保持 100% 缩放或与模板一致的分辨率（建议 1920×1080）。
- Python 3.8 及以上。
- 本地 SQL Server（用于恢复 `.bak`），并准备好待处理的备份文件。
- 具备管理员权限以便访问文件、管理相关进程。

## 依赖安装

建议使用虚拟环境管理依赖：

```powershell
python -m venv venv
venv\Scripts\activate

pip install --upgrade pip
pip install pyautogui opencv-python pyperclip psutil pyodbc pymssql PyQt5 qfluentwidgets pillow pywin32 pytest
```

> PyAutoGUI 的 `confidence` 参数需依赖 `opencv-python`; 若使用 `pyodbc` 连接 SQL Server，请确保操作系统已安装合适的 ODBC 驱动（如 Microsoft ODBC Driver 18 for SQL Server）。

## 首次运行步骤

1. 克隆仓库并切换到项目目录。
2. 准备运行时依赖与截图素材：将 `modekey.json`、`imgpath.json` 更新为当前机器上模板图片的绝对路径。
3. 根据实际环境调整 `config.ini`（详见下节配置说明）。
4. 运行界面入口：

   ```powershell
   python MainUI.py
   ```

5. 点击界面中的【开始】，工具会自动执行：
   - 初始化目录、模板、SQLite 数据库与进度文件 (`InitAuto_Ai`)
   - 读取配置，判断模式与数据源 (`Check_Config`)
   - 恢复 `.bak` → 采集数据 → 转换输出 → 归档备份 (`Chase_Change_Data`)
   - 写入执行进度与结果记录

## 配置文件说明

### `config.ini`

| Section | 关键项 | 说明 |
| ------- | ------ | ---- |
| `DBConfig` | `driver`, `host`, `user`, `password` | 连接 SQL Server 的驱动与凭据（支持 `pymssql driver` 或 `{SQL Server}`） |
| `DaoYeConfig` | `loginuser`, `loginpwd` | 倒爷客户端登录账号与密码 |
| `JsonConfig` | `modekeypath`, `imgpath` | 指向 `modekey.json` 与 `imgpath.json` 的绝对路径 |
| `FileConfig` | `outputpath`, `datapath`, `temppath`, `daooutpath`, `changepath`, `outbakpath` | 采集输出、原始数据、临时目录、倒爷配置、转换归档与备份路径 |
| `ModeConfig` | `mode1`...`modeN` | 需要处理的模式列表（顺序即执行顺序） |

若检测不到配置文件，程序会根据 `initData.py` 生成默认模板，可在界面【设置】中进一步调整。对于 `daooutpath` 指向的外部配置，系统会容错缺失的 `[ver]/path` 字段。

### `modekey.json`

定义各模式在原始数据目录中的匹配关键词、目录层级与关注的文件类型。例如：

```json
{
  "U8_T3": {
    "keypath": "用友",
    "pathlevel": "issue",
    "isAll": "False",
    "datatype": ["BA_", "BAK", "ba_", "mdf"]
  }
}
```

### `imgpath.json`

为每个模式定义 PyAutoGUI 所需的截图模板路径。请确保模板与实际显示分辨率/缩放一致、清晰且无遮挡。`Change` 节点用于数据转换程序（`AutoChange`）。

## 运行流程概览

1. **初始化**：`InitAuto_Ai` 创建所需目录、模板、进度文件及 `report.db`。
2. **配置解析**：`Check_Config` 读取数据库、模式、文件路径等配置信息。
3. **账套恢复**：`DBRestorer` 根据模式与 `.bak` 信息执行 SQL 脚本恢复数据库。
4. **自动采集**：`DaoAutoModel` 操控倒爷客户端，输出 AUD/ZIP 数据。
5. **自动转换**：`ChangeAutoModel` 处理采集结果，生成转换后的账套并归档，失败时写入 `Error8`。
6. **结果写入**：进度写入 `temp/process.txt`（线程在完成后自动结束），结果写入 `report.db` 的 `Result` 表，可在 `ReportUI.py` 中按任务/状态安全查询。

## 日志与结果

- `logs/`：每日生成 `YYYY-MM-DD.log`，记录关键步骤与异常。
- `report.db`：SQLite 数据库，包含 `Task`、`Issue`、`Account`、`Result` 等表，新增安全查询逻辑并扩充错误码映射。
- `output/`：倒爷采集后的 AUD/AUG 临时目录，转换成功后会被清理。
- `backup/`：转换成功的压缩包归档路径。
- `temp/process.txt`：进度线程读取的状态文件（安全解析与退出）。

## 测试

```powershell
pytest tests/test_report_dbfunc.py
```

目前测试覆盖了报告模块 `Exec` 与参数化查询的回归安全性，可根据需要添加更多场景。

## 常见注意事项

- 运行自动化时请保持待操控窗口可见，避免鼠标/键盘干扰。
- 屏幕缩放比例需与模板一致，或使用系统 100% 缩放。
- 程序需要访问 SQL Server 并终止相关进程，建议以管理员身份运行。
- 配置文件包含明文凭据，部署时请严格按照企业安全规范管理。

## 贡献与交流

欢迎提交 Issue 或 Pull Request，一起完善项目文档、提升稳定性与容错能力。如发现自动化模板或数据库处理存在边缘场景，可在日志与报告中记录后反馈，我们会优先跟进。
