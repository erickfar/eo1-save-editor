# EO1HD Save Editor

**Etrian Odyssey HD**（PC / Steam）用のセーブエディタです。

[Español](README.es.md) · [English](README.md) · **日本語** · [简体中文](README.zh-CN.md) · [한국어](README.ko.md)

> **非公式プロジェクトです。** ATLUS および SEGA とは一切関係がなく、承認も受けていません。
> 「Etrian Odyssey」は各権利者の商標です。

## ダウンロード

実行ファイルは **[Releases](../../releases/latest)** ページにあります。

| ファイル | 用途 |
|---|---|
| **`EO1HD_SaveEditor_portable.zip`** | **ダウンロードは 1 つだけ**: エディタと抽出器 |

リポジトリの clone、コマンドライン、*Packages* からのダウンロードは**不要**です。
ここのソースコードは、改造したい人・Python で動かしたい人向けです（[使い方](#使い方)）。

## 機能

- セーブデータの復号と再暗号化（AES-128-CBC）。
- 所持金、ギルド名、キャラクター名・クラスの編集。
- HP・TP・5 つの能力値の編集。
- レベルの変更時に HP/TP/能力値とスキルポイントを**再計算**。
- **装備エディタ**: 所持品から武器と3つの防具スロットを変更でき、変更前後の
  ステータスを比較できます。
- ギルドの倉庫（60 スロット）の編集とアイテム一覧。
- ゲームの立ち絵を使ったキャラクタープレビュー。
- **スキルタブ**: 各クラスのスキルツリー（名前と説明つき）、行ごとの増減ボタン、
  前提スキルのロック、レベルを下げたときの余剰ポイント自動調整。
- **スペイン語・英語・日本語・簡体字中国語・韓国語の UI**（その場で切り替え可能）。

## 動作環境

- Python 3.10 以上（ソースから実行する場合）。
- **正規に購入した**ゲーム本体。本ツールは**自分自身の**セーブデータのみを
  読み書きします。

## 使い方


### ポータブル版を使う場合（通常）

1. **`EO1HD_SaveEditor_portable.zip`** をダウンロードして展開します（すべて同じ場所）。
2. 中の **`EO1HD_Extractor.exe`** を実行します。
   - ゲームのフォルダは自動で検出されます（見つからない場合は「参照…」で選択）。
   - **「すべて抽出」** を押して 1〜2 分待ちます。
3. **`EO1HD_SaveEditor.exe`** を開きます。

```
EO1HD_SaveEditor.exe        エディタ
EO1HD_Extractor.exe         データ生成（初回のみ）
_internal\                  エディタのみに付属
textlabels\  portraits\     エクストラクタが作成
itemnames.py skillnames.py classnames.py itemstats.py classequip.py skilltree.py
```

データが足りない場合、エディタが起動時に知らせて **「エクストラクタを開く」**
を表示します。エクストラクタの各ボタンで一部だけ再実行することもできます。

### ソースから実行する場合（上級者向け）

**必要なもの**

- **Python 3.10 以上**（Tcl/Tk 付き。Windows のインストーラに含まれます）。
- エディタ本体に追加ライブラリは**不要**です。
- データ抽出のみ: `pip install UnityPy`。

**必要なファイル**（最初の 4 つは必須。1 つだけコピーすると `ModuleNotFoundError`）

| ファイル | 役割 |
|---|---|
| `eo1_editor.py` | 本体（暗号化・セーブ・装備・レベル・コマンドライン） |
| `i18n.py` | 5 言語の UI テキスト |
| `levelup_data.py` | 成長テーブル（無いとレベル再計算ができません） |
| `eo1_editor_gui.py` | エディタのウィンドウ |
| `herramientas/` | 任意: ゲームデータの抽出 |

**取得と実行**

```bash
git clone https://github.com/erickfar/eo1-save-editor.git
cd eo1-save-editor

python eo1_editor.py                 # ヘルプとセーブ形式
python eo1_editor.py list  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py gold  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py bag   "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"

python eo1_editor_gui.py             # ウィンドウ（セーブは自動検出）
```

**コンソールからデータを生成**（任意）。リポジトリの**ルート**で順に実行:

```bash
pip install UnityPy
python herramientas/dump_textlabels.py
python herramientas/gen_itemnames.py
python herramientas/gen_skillnames.py
python herramientas/gen_classnames.py
python herramientas/gen_itemstats.py
python herramientas/gen_classequip.py
python herramientas/extract_portraits.py
python herramientas/gen_skilltree_wiki.py   # wiki_<class>.txt が必要
```

**よくあるエラー**

| メッセージ | 対処 |
|---|---|
| `No module named 'i18n'` | `i18n.py` もコピー |
| `No module named 'levelup_data'` | `levelup_data.py` もコピー |
| `No module named 'UnityPy'` | `pip install UnityPy`（ツールのみ） |
| `No module named 'tkinter'` | Tcl/Tk 付きで Python を再インストール |
| `no encuentro los nombres de objetos` | 先に `gen_itemnames.py` |
| `no encuentro textlabels\...` | 先に `dump_textlabels.py` |

GUI は既定で `%APPDATA%\SEGA\EOHD\Steam\<steamid>\` のセーブを探します。
## ゲームデータに関する重要なお知らせ

本リポジトリにも公開している実行ファイルにも、ATLUS/SEGA が権利を持つ素材は
**一切含まれていません**。Release の ZIP は**プログラムのみ**です。

- 立ち絵・イラスト
- ゲーム内テキスト（アイテム名、説明文）
- 抽出したマスターテーブル
- 実行ファイルのダンプ

オプションの `portraits/` や `itemnames.py` が無くてもアプリは動作します
（アイテム名や立ち絵が表示されないだけです）。

これらのデータは、ご自身のゲーム環境から**個人利用の範囲で**生成できます
（`herramientas/` を参照）。`.gitignore` で除外されており、公開してはいけません。

## 暗号化キーについて

本コードにはゲームがセーブを暗号化する際のキーが含まれています。これはゲーム内部の
秘密情報であり、コピーガードではありません。フォークを公開する場合は、ユーザー自身に
キーを入力してもらう方式を検討してください。

## ライセンス

オリジナルコードは MIT ライセンスです。`LICENSE` を参照してください。
このライセンスは ATLUS/SEGA の素材には適用されません。
