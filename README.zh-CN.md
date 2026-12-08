# EO1HD Save Editor

**Etrian Odyssey HD**（PC / Steam）存档编辑器。

[Español](README.es.md) · [English](README.md) · [日本語](README.ja.md) · **简体中文** · [한국어](README.ko.md)

> **非官方项目。** 与 ATLUS 及 SEGA 无任何关联，也未获其认可。
> “Etrian Odyssey”为其各自权利人的商标。

## 下载

可执行文件位于 **[Releases](../../releases/latest)** 页面。

| 文件 | 用途 |
|---|---|
| **`EO1HD_SaveEditor_portable.zip`** | **只需一次下载**：编辑器与提取器 |

**无需**克隆仓库、使用命令行，也**不需要**从 *Packages* 下载。这里的源代码是给
想修改或用 Python 运行的人准备的（见[使用方法](#使用方法)）。

## 功能

- 解密并重新加密游戏存档（AES-128-CBC）。
- 编辑金币、公会名称、角色姓名与职业。
- 编辑 HP、TP 与五项能力值。
- 修改等级时**自动重算** HP/TP/能力值与技能点。
- **装备编辑器**：可从背包更换武器和三个护甲栏位，并对比更换前后的属性。
- 公会仓库编辑器（60 格）与物品图鉴。
- 使用游戏立绘的角色预览。
- **技能标签页**：各职业技能树（含名称与说明）、每行加减按钮、前置技能锁定、
  降低等级时自动削减多余技能点。
- **界面支持西班牙语、英语、日语、简体中文和韩语**，可即时切换。

## 运行要求

- Python 3.10+（从源码运行）。
- **正版**游戏：本工具仅读写**你自己的**存档文件。

## 使用方法


### 使用便携版（推荐）

1. 下载并解压 **`EO1HD_SaveEditor_portable.zip`**（所有文件在同一处）。
2. 运行其中的 **`EO1HD_Extractor.exe`**：
   - 会自动检测游戏文件夹（若没有，请用「浏览…」选择）；
   - 点击**「全部提取」**，等待一到两分钟。
3. 打开 **`EO1HD_SaveEditor.exe`**。

```
EO1HD_SaveEditor.exe        编辑器
EO1HD_Extractor.exe         生成数据（只需第一次）
_internal\                  仅编辑器附带
textlabels\  portraits\     由提取器生成
itemnames.py skillnames.py classnames.py itemstats.py classequip.py skilltree.py
```

如果缺少数据，编辑器会在启动时提示，并提供**「打开提取器」**按钮。也可以用
提取器上的各个按钮只重做某一步。

### 从源代码运行（进阶）

**环境要求**

- **Python 3.10+**，带 Tcl/Tk（Windows 安装包自带）。
- 编辑器本身**无需额外库**。
- 仅提取数据需要：`pip install UnityPy`。

**需要的文件**（前 4 个必需；只复制一个会报 `ModuleNotFoundError`）

| 文件 | 作用 |
|---|---|
| `eo1_editor.py` | 核心：加密、存档、装备、等级、命令行 |
| `i18n.py` | 5 种语言的界面文本 |
| `levelup_data.py` | 成长表（缺少则无法重算等级） |
| `eo1_editor_gui.py` | 编辑器窗口 |
| `herramientas/` | 可选：提取游戏数据 |

**获取并运行**

```bash
git clone https://github.com/erickfar/eo1-save-editor.git
cd eo1-save-editor

python eo1_editor.py                 # 帮助与存档格式
python eo1_editor.py list  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py gold  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py bag   "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"

python eo1_editor_gui.py             # 窗口（自动查找存档）
```

**从命令行生成数据**（可选）。在**仓库根目录**按顺序执行：

```bash
pip install UnityPy
python herramientas/dump_textlabels.py
python herramientas/gen_itemnames.py
python herramientas/gen_skillnames.py
python herramientas/gen_classnames.py
python herramientas/gen_itemstats.py
python herramientas/gen_classequip.py
python herramientas/extract_portraits.py
python herramientas/gen_skilltree_wiki.py   # 需要 wiki_<class>.txt
```

**常见错误**

| 提示 | 解决 |
|---|---|
| `No module named 'i18n'` | 一并复制 `i18n.py` |
| `No module named 'levelup_data'` | 一并复制 `levelup_data.py` |
| `No module named 'UnityPy'` | `pip install UnityPy`（仅工具） |
| `No module named 'tkinter'` | 重装带 Tcl/Tk 的 Python |
| `no encuentro los nombres de objetos` | 先运行 `gen_itemnames.py` |
| `no encuentro textlabels\...` | 先运行 `dump_textlabels.py` |

界面默认在 `%APPDATA%\SEGA\EOHD\Steam\<steamid>\` 查找存档。
## 关于游戏数据的重要说明

本仓库和发布的程序都**不包含**任何归 ATLUS/SEGA 所有的素材。Release 中的 ZIP **只有程序**。

- 不含立绘或插画；
- 不含游戏文本（物品名称、说明）；
- 不含提取的母表数据；
- 不含可执行文件转储。

即使缺少可选的 `portraits/` 或 `itemnames.py`，程序仍可正常运行，
只是不显示物品名称与立绘。

你可以从自己的游戏安装中**为个人使用**生成这些数据（参见 `herramientas/`）。
这些文件已在 `.gitignore` 中排除，不得公开发布。

## 关于加密密钥

代码中包含游戏用于加密存档的密钥。它是游戏内部机密，并非防拷贝系统。
若你发布分支版本，建议改为让用户自行输入密钥。

## 许可证

原创代码采用 MIT 许可证，详见 `LICENSE`。该许可证不涵盖 ATLUS/SEGA 的任何素材。
