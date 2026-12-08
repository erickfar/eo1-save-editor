# EO1HD Save Editor

Save editor for **Etrian Odyssey HD** (PC / Steam).

[Español](README.es.md) · **English** · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [한국어](README.ko.md)

> **Unofficial project.** Not affiliated with, associated with, or endorsed by ATLUS or SEGA.
> "Etrian Odyssey" is a trademark of its respective owners.

## Download

The executables are on the **[Releases](../../releases/latest)** page:

| File | What it is |
|---|---|
| **`EO1HD_SaveEditor_portable.zip`** | **a single download**: the editor **and** the data extractor |

The ZIP contains `EO1HD_SaveEditor.exe` (the editor) and `EO1HD_Extractor.exe`
(the extractor). Nothing else to download.

You **do not** need to clone the repository, use the command line, or download
anything from *Packages*. The source code here is for anyone who wants to modify
it or run it with Python (see [Usage](#usage)).

## Features

- Decrypts and re-encrypts the game's save files (AES-128-CBC).
- Edit gold, guild name, character names and classes.
- Edit HP, TP and the five attributes.
- Change the level **recalculating** HP/TP/attributes and skill points.
- **Skills tab**: each class's tree with names and descriptions, add/remove points
  (buttons on every skill), prerequisite locks, and automatic trim of excess points when you
  lower the level.
- **Equipment editor**: change each character's weapon and three armor slots from the inventory, with a before/after stat comparison.
- Guild storage editor (60 slots) with an item catalogue.
- Character preview with the game portrait.
- **Interface in Spanish, English, Japanese, Simplified Chinese and Korean**, switchable
  on the fly.

## Requirements

- Python 3.10+ (to run from source).
- A **legitimate** copy of the game: the tool only reads and writes **your own**
  save files.

## Usage

### If you use the portable executable (the usual way)

1. Download and unzip **`EO1HD_SaveEditor_portable.zip`** (everything stays together).
2. Run **`EO1HD_Extractor.exe`**, which is already inside:
   - it detects the game folder by itself (otherwise pick it with *Browse…*),
   - press **"Extract everything"** and wait a minute or two.
3. Run **`EO1HD_SaveEditor.exe`**.

The folder will look like this:

```
EO1HD_SaveEditor.exe        the editor
EO1HD_Extractor.exe         generates the data (only needed the first time)
_internal\                  ships with the editor only
textlabels\  portraits\     created by the extractor
itemnames.py skillnames.py classnames.py itemstats.py classequip.py skilltree.py
```

If some data is missing, the editor tells you when it opens and offers
**"Open the extractor"**. You can also repeat a single step with the extractor
buttons (*Texts*, *Names*, *Equipment per class*, *Skill tree*, *Portraits*).

### If you prefer to run it from source

```bash
python eo1_editor.py list  "<path>/EOHD_game01.bin"
python eo1_editor.py gold  "<path>/EOHD_game01.bin>"
python eo1_editor.py bag   "<path>/EOHD_game01.bin"

python eo1_editor_gui.py            # graphical interface
```

By default the interface looks for saves in
`%APPDATA%\SEGA\EOHD\Steam\<steamid>\`.

## Important notice about game data

Neither this repository nor the published executables include any asset owned by
ATLUS/SEGA:

- no portraits or illustrations,
- no game text (item names, descriptions),
- no extracted master tables,
- no executable dumps.

The Release ZIPs contain **only the program**. If you run the editor without the
optional `portraits/` or `itemnames.py` files, the application still works: it
simply shows no item names or portraits.

You may generate that data **for personal use** from your own game installation
with the **extractor** (`EO1HD_Extractor.exe`, included in the package): a small
window where you pick the
game folder and press *Extract everything*. You can also run the scripts in
`herramientas/` by hand (the extractor is just a window that runs them). Those files
are excluded in `.gitignore` and must not be published.

## Encryption key

The code contains the key the game uses to encrypt its saves. It is an internal game
secret, not a copy-protection system. If you publish a fork, consider asking the user
to enter the key themselves.

## License

MIT for the original code. See `LICENSE`.

This license covers **only the source code of this project**. It does not grant any
rights over Etrian Odyssey, its artwork, its text, its audio or any other asset owned
by ATLUS / SEGA. No such asset is distributed with this repository.
