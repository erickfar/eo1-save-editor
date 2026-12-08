# -*- coding: utf-8 -*-
"""Textos de la interfaz en varios idiomas.

Cada clave puede ser:
  - una cadena (igual en todos los idiomas), o
  - un dict {"es": ..., "en": ..., "ja": ..., "zh": ..., "ko": ...}

Si falta la traducción de un idioma se usa el inglés y, en su defecto, el español.
"""

LANGS = [
    ("es", "Español"),
    ("en", "English"),
    ("ja", "日本語"),
    ("zh", "简体中文"),
    ("ko", "한국어"),
]
DEFAULT = "es"

T = {
    # ---------------------------------------------------------------- ventana
    "app_title": {
        "es": "Etrian Odyssey HD — Editor de guardado",
        "en": "Etrian Odyssey HD — Save Editor",
        "ja": "Etrian Odyssey HD — セーブエディタ",
        "zh": "Etrian Odyssey HD — 存档编辑器",
        "ko": "Etrian Odyssey HD — 세이브 에디터",
    },
    "app_header": {
        "es": "Etrian Odyssey HD · Editor de guardado",
        "en": "Etrian Odyssey HD · Save Editor",
        "ja": "Etrian Odyssey HD · セーブエディタ",
        "zh": "Etrian Odyssey HD · 存档编辑器",
        "ko": "Etrian Odyssey HD · 세이브 에디터",
    },
    "language": {"es": "Idioma:", "en": "Language:", "ja": "言語:", "zh": "语言:", "ko": "언어:"},
    "file": {"es": "Archivo:", "en": "File:", "ja": "ファイル:", "zh": "文件:", "ko": "파일:"},
    "open": {"es": "Abrir…", "en": "Open…", "ja": "開く…", "zh": "打开…", "ko": "열기…"},
    "detect": {"es": "Detectar", "en": "Detect", "ja": "自動検出", "zh": "自动检测", "ko": "자동 감지"},
    "start_hint": {
        "es": "Abre un archivo para empezar.",
        "en": "Open a file to start.",
        "ja": "ファイルを開いてください。",
        "zh": "请打开一个文件。",
        "ko": "파일을 열어 주세요.",
    },
    "info_line": {
        "es": "{size} bytes descifrados  ·  guardado: {when}  ·  formato v{ver}",
        "en": "{size} bytes decrypted  ·  saved: {when}  ·  format v{ver}",
        "ja": "{size} バイト復号済み  ·  保存日時: {when}  ·  形式 v{ver}",
        "zh": "已解密 {size} 字节  ·  保存时间: {when}  ·  格式 v{ver}",
        "ko": "{size} 바이트 복호화됨  ·  저장: {when}  ·  형식 v{ver}",
    },
    "no_saves": {
        "es": "No se encontraron saves en %APPDATA%\\SEGA\\EOHD",
        "en": "No saves found in %APPDATA%\\SEGA\\EOHD",
        "ja": "%APPDATA%\\SEGA\\EOHD にセーブが見つかりません",
        "zh": "在 %APPDATA%\\SEGA\\EOHD 中未找到存档",
        "ko": "%APPDATA%\\SEGA\\EOHD 에서 세이브를 찾을 수 없습니다",
    },

    # ---------------------------------------------------------------- oro/gremio
    "gold": {"es": "Oro:", "en": "Gold:", "ja": "所持金:", "zh": "金币:", "ko": "골드:"},
    "apply_gold": {"es": "Aplicar oro", "en": "Apply gold", "ja": "所持金を適用", "zh": "应用金币", "ko": "골드 적용"},
    "guild": {"es": "Gremio:", "en": "Guild:", "ja": "ギルド:", "zh": "公会:", "ko": "길드:"},
    "apply_guild": {"es": "Cambiar nombre de gremio", "en": "Change guild name", "ja": "ギルド名を変更", "zh": "更改公会名称", "ko": "길드 이름 변경"},
    "gold_bad": {
        "es": "Introduce un número entre 0 y 9.999.999",
        "en": "Enter a number between 0 and 9,999,999",
        "ja": "0 ～ 9,999,999 の数値を入力してください",
        "zh": "请输入 0 到 9,999,999 之间的数字",
        "ko": "0 ~ 9,999,999 사이의 숫자를 입력하세요",
    },
    "gold_set": {
        "es": "Oro = {g} en memoria — pulsa Guardar",
        "en": "Gold = {g} in memory — press Save",
        "ja": "所持金 = {g}（メモリ上）— 保存を押してください",
        "zh": "金币 = {g}（内存中）— 请按保存",
        "ko": "골드 = {g} (메모리) — 저장을 누르세요",
    },
    "guild_set": {
        "es": "Gremio = «{name}» en memoria — pulsa Guardar",
        "en": "Guild = \"{name}\" in memory — press Save",
        "ja": "ギルド = 「{name}」（メモリ上）— 保存を押してください",
        "zh": "公会 = “{name}”（内存中）— 请按保存",
        "ko": "길드 = \"{name}\" (메모리) — 저장을 누르세요",
    },

    # ---------------------------------------------------------------- tabla
    "col_num": "#",
    "col_name": {"es": "Nombre", "en": "Name", "ja": "名前", "zh": "姓名", "ko": "이름"},
    "col_class": {"es": "Cl", "en": "Cl", "ja": "職", "zh": "职", "ko": "직"},
    "col_level": {"es": "Nivel", "en": "Level", "ja": "レベル", "zh": "等级", "ko": "레벨"},
    "col_hp": {"es": "PV", "en": "HP", "ja": "HP", "zh": "HP", "ko": "HP"},
    "col_tp": {"es": "PT", "en": "TP", "ja": "TP", "zh": "TP", "ko": "TP"},
    "STR": "STR", "VIT": "VIT", "AGI": "AGI", "LUC": "LUC", "TEC": "TEC",

    # ---------------------------------------------------------------- formulario
    "form_title": {
        "es": " Editar personaje ",
        "en": " Edit character ",
        "ja": " キャラクター編集 ",
        "zh": " 编辑角色 ",
        "ko": " 캐릭터 편집 ",
    },
    "f_name": {"es": "Nombre", "en": "Name", "ja": "名前", "zh": "姓名", "ko": "이름"},
    "f_level": {"es": "Nivel", "en": "Level", "ja": "レベル", "zh": "等级", "ko": "레벨"},
    "f_exp": "EXP",
    "f_hp": {"es": "PV", "en": "HP", "ja": "HP", "zh": "HP", "ko": "HP"},
    "f_hpmax": {"es": "PV máx", "en": "HP max", "ja": "HP 最大", "zh": "HP 上限", "ko": "HP 최대"},
    "f_tp": {"es": "PT", "en": "TP", "ja": "TP", "zh": "TP", "ko": "TP"},
    "f_tpmax": {"es": "PT máx", "en": "TP max", "ja": "TP 最大", "zh": "TP 上限", "ko": "TP 최대"},
    "f_sp": {"es": "Pts. hab.", "en": "Skill pts", "ja": "SP", "zh": "技能点", "ko": "스킬 포인트"},
    "exp_for_level": {
        "es": "EXP del nivel",
        "en": "EXP for level",
        "ja": "レベルの EXP",
        "zh": "该等级 EXP",
        "ko": "레벨 EXP",
    },
    "recalc": {
        "es": "Ajustar PV/PT/stats al cambiar el nivel",
        "en": "Adjust HP/TP/stats when changing level",
        "ja": "レベル変更時に HP/TP/能力値を再計算",
        "zh": "修改等级时自动调整 HP/TP/能力值",
        "ko": "레벨 변경 시 HP/TP/능력치 자동 조정",
    },
    "apply_char": {
        "es": "Aplicar cambios",
        "en": "Apply changes",
        "ja": "変更を適用",
        "zh": "应用修改",
        "ko": "변경 적용",
    },
    "press_save": {
        "es": " — pulsa Guardar",
        "en": " — press Save",
        "ja": " — 保存を押してください",
        "zh": " — 请按保存",
        "ko": " — 저장을 누르세요",
    },

    # ---------------------------------------------------------------- vista previa
    "preview": {"es": "Vista previa", "en": "Preview", "ja": "プレビュー", "zh": "预览", "ko": "미리보기"},
    "change_portrait": {
        "es": "Cambiar retrato…",
        "en": "Change portrait…",
        "ja": "立ち絵を変更…",
        "zh": "更换立绘…",
        "ko": "일러스트 변경…",
    },
    "select_char": {
        "es": "Selecciona un personaje",
        "en": "Select a character",
        "ja": "キャラクターを選択",
        "zh": "请选择角色",
        "ko": "캐릭터를 선택하세요",
    },
    "preview_sub": {
        "es": "Nivel {lvl}   ·   Clase {cls}",
        "en": "Level {lvl}   ·   Class {cls}",
        "ja": "レベル {lvl}   ·   クラス {cls}",
        "zh": "等级 {lvl}   ·   职业 {cls}",
        "ko": "레벨 {lvl}   ·   클래스 {cls}",
    },
    "preview_hp": {
        "es": "PV {hp} / {hpm}",
        "en": "HP {hp} / {hpm}",
        "ja": "HP {hp} / {hpm}",
        "zh": "HP {hp} / {hpm}",
        "ko": "HP {hp} / {hpm}",
    },
    "lv_short": {
        "es": "Nv. {lvl}",
        "en": "Lv. {lvl}",
        "ja": "Lv. {lvl}",
        "zh": "Lv. {lvl}",
        "ko": "Lv. {lvl}",
    },

    # ---------------------------------------------------------------- barra inferior
    "save": {
        "es": "💾 Guardar en el archivo",
        "en": "💾 Save to file",
        "ja": "💾 ファイルに保存",
        "zh": "💾 保存到文件",
        "ko": "💾 파일에 저장",
    },
    "reload": {"es": "Recargar", "en": "Reload", "ja": "再読み込み", "zh": "重新载入", "ko": "다시 불러오기"},
    "bag_btn": {"es": "🎒 Inventario", "en": "🎒 Inventory", "ja": "🎒 倉庫", "zh": "🎒 仓库", "ko": "🎒 창고"},
    "status_ready": {"es": "Listo", "en": "Ready", "ja": "準備完了", "zh": "就绪", "ko": "준비 완료"},
    "status_quick": {
        "es": "⚠ game00 = guardado rápido: el juego lo borra al cargar el save normal",
        "en": "⚠ game00 = quick save: the game deletes it when you load a normal save",
        "ja": "⚠ game00 = クイックセーブ: 通常セーブを読み込むと削除されます",
        "zh": "⚠ game00 = 快速存档：读取普通存档时游戏会删除它",
        "ko": "⚠ game00 = 빠른 저장: 일반 세이브를 불러오면 삭제됩니다",
    },

    # ---------------------------------------------------------------- diálogos
    "choose_title": {
        "es": "Selecciona un guardado",
        "en": "Select a save",
        "ja": "セーブを選択",
        "zh": "选择存档",
        "ko": "세이브 선택",
    },
    "choose_found": {
        "es": "Guardados encontrados:",
        "en": "Saves found:",
        "ja": "見つかったセーブ:",
        "zh": "找到的存档:",
        "ko": "찾은 세이브:",
    },
    "choose_line": {
        "es": "{file}   ·   {guild}   ·   {gold} oro",
        "en": "{file}   ·   {guild}   ·   {gold} gold",
        "ja": "{file}   ·   {guild}   ·   {gold} ゴールド",
        "zh": "{file}   ·   {guild}   ·   {gold} 金币",
        "ko": "{file}   ·   {guild}   ·   {gold} 골드",
    },
    "unreadable": {"es": "(ilegible)", "en": "(unreadable)", "ja": "(読み取り不可)", "zh": "(无法读取)", "ko": "(읽을 수 없음)"},
    "open2": {"es": "Abrir", "en": "Open", "ja": "開く", "zh": "打开", "ko": "열기"},
    "open_title": {"es": "Abrir guardado", "en": "Open save", "ja": "セーブを開く", "zh": "打开存档", "ko": "세이브 열기"},
    "open_filter": {
        "es": "Guardado EO1 HD",
        "en": "EO1 HD save",
        "ja": "EO1 HD セーブ",
        "zh": "EO1 HD 存档",
        "ko": "EO1 HD 세이브",
    },
    "open_filter_all": {"es": "Todos", "en": "All files", "ja": "すべて", "zh": "全部文件", "ko": "모든 파일"},
    "err_decrypt": {
        "es": "No se pudo descifrar:\n{e}",
        "en": "Could not decrypt:\n{e}",
        "ja": "復号できませんでした:\n{e}",
        "zh": "无法解密:\n{e}",
        "ko": "복호화할 수 없습니다:\n{e}",
    },

    # ---------------------------------------------------------------- retratos
    "t_portrait": {"es": "Retrato", "en": "Portrait", "ja": "立ち絵", "zh": "立绘", "ko": "일러스트"},
    "pick_char_first": {
        "es": "Selecciona un personaje primero.",
        "en": "Select a character first.",
        "ja": "先にキャラクターを選択してください。",
        "zh": "请先选择角色。",
        "ko": "먼저 캐릭터를 선택하세요.",
    },
    "no_portraits_dir": {
        "es": "No se encuentra la carpeta 'portraits'.",
        "en": "The 'portraits' folder was not found.",
        "ja": "'portraits' フォルダが見つかりません。",
        "zh": "找不到 'portraits' 文件夹。",
        "ko": "'portraits' 폴더를 찾을 수 없습니다.",
    },
    "portrait_of": {
        "es": "Retrato de {name}",
        "en": "Portrait of {name}",
        "ja": "{name} の立ち絵",
        "zh": "{name} 的立绘",
        "ko": "{name}의 일러스트",
    },
    "portrait_choose": {
        "es": "Elige el retrato de {name}",
        "en": "Choose the portrait for {name}",
        "ja": "{name} の立ち絵を選択",
        "zh": "选择 {name} 的立绘",
        "ko": "{name}의 일러스트를 선택하세요",
    },
    "portrait_remove": {
        "es": "Quitar retrato",
        "en": "Remove portrait",
        "ja": "立ち絵を削除",
        "zh": "移除立绘",
        "ko": "일러스트 제거",
    },

    # ---------------------------------------------------------------- edición
    "t_edit": {"es": "Editar", "en": "Edit", "ja": "編集", "zh": "编辑", "ko": "편집"},
    "pick_char_table": {
        "es": "Selecciona un personaje de la tabla.",
        "en": "Select a character from the table.",
        "ja": "表からキャラクターを選択してください。",
        "zh": "请从表格中选择角色。",
        "ko": "표에서 캐릭터를 선택하세요.",
    },
    "err_name_empty": {
        "es": "El nombre no puede estar vacío",
        "en": "The name cannot be empty",
        "ja": "名前を空にすることはできません",
        "zh": "姓名不能为空",
        "ko": "이름은 비워 둘 수 없습니다",
    },
    "err_name_long": {
        "es": "El nombre admite como máximo 8 caracteres",
        "en": "The name allows at most 8 characters",
        "ja": "名前は最大 8 文字です",
        "zh": "姓名最多 8 个字符",
        "ko": "이름은 최대 8자입니다",
    },
    "err_not_number": {
        "es": "{label}: valor no numérico",
        "en": "{label}: not a number",
        "ja": "{label}: 数値ではありません",
        "zh": "{label}: 不是数字",
        "ko": "{label}: 숫자가 아닙니다",
    },
    "err_range": {
        "es": "{label}: debe estar entre {lo} y {hi}",
        "en": "{label}: must be between {lo} and {hi}",
        "ja": "{label}: {lo} ～ {hi} の範囲で入力してください",
        "zh": "{label}: 必须在 {lo} 到 {hi} 之间",
        "ko": "{label}: {lo} ~ {hi} 사이여야 합니다",
    },
    "t_invalid": {
        "es": "Valor inválido",
        "en": "Invalid value",
        "ja": "無効な値",
        "zh": "无效的值",
        "ko": "잘못된 값",
    },
    "status_level": {
        "es": "{name} → nivel {lvl}  (PV{d0:+d} PT{d1:+d} STR{d2:+d} VIT{d3:+d} AGI{d4:+d} LUC{d5:+d} TEC{d6:+d})",
        "en": "{name} → level {lvl}  (HP{d0:+d} TP{d1:+d} STR{d2:+d} VIT{d3:+d} AGI{d4:+d} LUC{d5:+d} TEC{d6:+d})",
        "ja": "{name} → レベル {lvl}  (HP{d0:+d} TP{d1:+d} STR{d2:+d} VIT{d3:+d} AGI{d4:+d} LUC{d5:+d} TEC{d6:+d})",
        "zh": "{name} → 等级 {lvl}  (HP{d0:+d} TP{d1:+d} STR{d2:+d} VIT{d3:+d} AGI{d4:+d} LUC{d5:+d} TEC{d6:+d})",
        "ko": "{name} → 레벨 {lvl}  (HP{d0:+d} TP{d1:+d} STR{d2:+d} VIT{d3:+d} AGI{d4:+d} LUC{d5:+d} TEC{d6:+d})",
    },
    "status_updated": {
        "es": "{name} actualizado",
        "en": "{name} updated",
        "ja": "{name} を更新しました",
        "zh": "{name} 已更新",
        "ko": "{name} 업데이트됨",
    },
    "skills_trimmed": {
        "es": "  ·  {n} puntos de habilidad retirados",
        "en": "  ·  {n} skill points removed",
        "ja": "  ·  スキルポイント {n} を削除",
        "zh": "  ·  已移除 {n} 个技能点",
        "ko": "  ·  스킬 포인트 {n} 제거",
    },
    "recalc_hint": {
        "es": "Los stats se ajustarán del todo al subir de nivel.",
        "en": "Stats will fully adjust on the next level up.",
        "ja": "次にレベルアップしたときに能力値が完全に再計算されます。",
        "zh": "下次升级时能力值会完全重算。",
        "ko": "다음 레벨업 시 능력치가 완전히 재계산됩니다.",
    },

    # ---------------------------------------------------------------- inventario
    "bag_title": {
        "es": "Inventario del gremio",
        "en": "Guild inventory",
        "ja": "ギルド倉庫",
        "zh": "公会仓库",
        "ko": "길드 창고",
    },
    "bag_slots": {
        "es": "Bolsa (60 ranuras)",
        "en": "Storage (60 slots)",
        "ja": "倉庫（60 スロット）",
        "zh": "仓库（60 格）",
        "ko": "창고 (60칸)",
    },
    "bag_id": "ID",
    "bag_item": {"es": "Objeto", "en": "Item", "ja": "アイテム", "zh": "物品", "ko": "아이템"},
    "bag_set": {"es": "Cambiar", "en": "Change", "ja": "変更", "zh": "更改", "ko": "변경"},
    "bag_clear": {"es": "Vaciar", "en": "Clear", "ja": "空にする", "zh": "清空", "ko": "비우기"},
    "bag_catalog": {
        "es": "Catálogo de objetos",
        "en": "Item catalogue",
        "ja": "アイテム一覧",
        "zh": "物品目录",
        "ko": "아이템 목록",
    },
    "bag_catalog_hint": {
        "es": "Escribe para filtrar y doble clic para añadir a la primera ranura libre.",
        "en": "Type to filter and double-click to add to the first free slot.",
        "ja": "入力で絞り込み、ダブルクリックで空きスロットに追加します。",
        "zh": "输入以筛选，双击添加到第一个空槽。",
        "ko": "입력하여 필터링하고 더블 클릭하면 빈 칸에 추가됩니다.",
    },
    "bag_add_sel": {
        "es": "Añadir seleccionado a hueco",
        "en": "Add selected to slot",
        "ja": "選択したアイテムを追加",
        "zh": "将所选添加到空格",
        "ko": "선택 항목을 빈 칸에 추가",
    },
    "bag_hint": {
        "es": "Los cambios se aplican en memoria; pulsa Guardar en el editor al terminar.",
        "en": "Changes are applied in memory; press Save in the editor when done.",
        "ja": "変更はメモリ上に適用されます。最後にエディタで保存を押してください。",
        "zh": "修改仅在内存中生效；完成后请在编辑器中按保存。",
        "ko": "변경은 메모리에만 적용됩니다. 마지막에 편집기에서 저장을 누르세요.",
    },
    "bag_count": {
        "es": "{used} / {total} ocupadas · {kinds} tipos distintos",
        "en": "{used} / {total} used · {kinds} different types",
        "ja": "{used} / {total} 使用中 · {kinds} 種類",
        "zh": "已用 {used} / {total} · {kinds} 种",
        "ko": "{used} / {total} 사용 중 · {kinds} 종류",
    },
    "bag_pick_slot": {
        "es": "Selecciona una ranura.",
        "en": "Select a slot.",
        "ja": "スロットを選択してください。",
        "zh": "请选择一个槽位。",
        "ko": "칸을 선택하세요.",
    },
    "bag_bad_id": {
        "es": "ID no válido (0..65535). Usa 0 para vaciar.",
        "en": "Invalid ID (0..65535). Use 0 to clear.",
        "ja": "無効な ID (0..65535)。0 で空になります。",
        "zh": "无效 ID (0..65535)。使用 0 清空。",
        "ko": "잘못된 ID (0..65535). 0을 사용하면 비웁니다.",
    },
    "bag_pick_item": {
        "es": "Selecciona un objeto del catálogo.",
        "en": "Select an item from the catalogue.",
        "ja": "一覧からアイテムを選択してください。",
        "zh": "请从目录中选择物品。",
        "ko": "목록에서 아이템을 선택하세요.",
    },
    "bag_added": {
        "es": "Añadido «{name}» en la ranura {n}",
        "en": "Added \"{name}\" to slot {n}",
        "ja": "「{name}」をスロット {n} に追加しました",
        "zh": "已将“{name}”添加到槽位 {n}",
        "ko": "\"{name}\"을(를) {n}번 칸에 추가했습니다",
    },
    "bag_full": {
        "es": "La bolsa está llena (60/60). Vacía alguna ranura primero.",
        "en": "Storage is full (60/60). Clear a slot first.",
        "ja": "倉庫がいっぱいです (60/60)。先にスロットを空けてください。",
        "zh": "仓库已满 (60/60)。请先清空一个槽位。",
        "ko": "창고가 가득 찼습니다 (60/60). 먼저 칸을 비우세요.",
    },
    "bag_bad_id2": {
        "es": "ID no válido (1..65535).",
        "en": "Invalid ID (1..65535).",
        "ja": "無効な ID (1..65535)。",
        "zh": "无效 ID (1..65535)。",
        "ko": "잘못된 ID (1..65535).",
    },
    "bag_full2": {
        "es": "La bolsa está llena (60/60).",
        "en": "Storage is full (60/60).",
        "ja": "倉庫がいっぱいです (60/60)。",
        "zh": "仓库已满 (60/60)。",
        "ko": "창고가 가득 찼습니다 (60/60).",
    },

    # ---------------------------------------------------------------- EXP
    "exp_bad": {
        "es": "El nivel no es válido.",
        "en": "The level is not valid.",
        "ja": "レベルが無効です。",
        "zh": "等级无效。",
        "ko": "레벨이 올바르지 않습니다.",
    },
    "exp_range": {
        "es": "El nivel debe estar entre 1 y {n}.",
        "en": "The level must be between 1 and {n}.",
        "ja": "レベルは 1 ～ {n} の範囲で入力してください。",
        "zh": "等级必须在 1 到 {n} 之间。",
        "ko": "레벨은 1 ~ {n} 사이여야 합니다.",
    },
    "exp_status": {
        "es": "EXP del nivel {lv} = {exp} (faltarán {falta} para el {next})",
        "en": "EXP for level {lv} = {exp} ({falta} left for level {next})",
        "ja": "レベル {lv} の EXP = {exp}（レベル {next} まで {falta}）",
        "zh": "等级 {lv} 的 EXP = {exp}（到 {next} 级还差 {falta}）",
        "ko": "레벨 {lv} EXP = {exp} (레벨 {next}까지 {falta})",
    },

    # ---------------------------------------------------------------- guardado
    "t_saved": {"es": "Guardado", "en": "Saved", "ja": "保存", "zh": "已保存", "ko": "저장됨"},
    "save_no_perm": {
        "es": "Sin permisos para escribir.\nCierra el juego si está abierto.",
        "en": "No permission to write.\nClose the game if it is running.",
        "ja": "書き込み権限がありません。\nゲームが起動中なら終了してください。",
        "zh": "没有写入权限。\n如果游戏正在运行，请关闭它。",
        "ko": "쓰기 권한이 없습니다.\n게임이 실행 중이면 종료하세요.",
    },
    "save_status": {
        "es": "Guardado ✔  (copia: {bak})",
        "en": "Saved ✔  (backup: {bak})",
        "ja": "保存しました ✔  (バックアップ: {bak})",
        "zh": "已保存 ✔  (备份: {bak})",
        "ko": "저장됨 ✔  (백업: {bak})",
    },
    "save_ok": {
        "es": "Cambios escritos y cifrados correctamente.\n\nBackup: {bak}",
        "en": "Changes written and encrypted successfully.\n\nBackup: {bak}",
        "ja": "変更を書き込み、暗号化しました。\n\nバックアップ: {bak}",
        "zh": "修改已写入并加密。\n\n备份: {bak}",
        "ko": "변경 사항을 쓰고 암호화했습니다.\n\n백업: {bak}",
    },
    "t_error": {"es": "Error", "en": "Error", "ja": "エラー", "zh": "错误", "ko": "오류"},

    # ---------------------------------------------------------------- pestañas
    "tab_chars": {
        "es": "Personajes", "en": "Characters", "ja": "キャラクター",
        "zh": "角色", "ko": "캐릭터",
    },
    "tab_skills": {
        "es": "Habilidades", "en": "Skills", "ja": "スキル",
        "zh": "技能", "ko": "스킬",
    },
    "sk_char": {
        "es": "Personaje:", "en": "Character:", "ja": "キャラクター:",
        "zh": "角色:", "ko": "캐릭터:",
    },
    "sk_num": {"es": "Nº", "en": "No.", "ja": "No.", "zh": "序号", "ko": "번호"},
    "sk_name": {"es": "Habilidad", "en": "Skill", "ja": "スキル", "zh": "技能", "ko": "스킬"},
    "sk_level": {"es": "Nivel", "en": "Level", "ja": "レベル", "zh": "等级", "ko": "레벨"},
    "sk_desc": {
        "es": "Descripción", "en": "Description", "ja": "説明",
        "zh": "说明", "ko": "설명",
    },
    "sk_points": {
        "es": "{spent} gastados · {free} libres de {earned}",
        "en": "{spent} spent · {free} free of {earned}",
        "ja": "{spent} 使用 · {earned} 中 {free} 残り",
        "zh": "已用 {spent} · 共 {earned}，剩余 {free}",
        "ko": "{spent} 사용 · {earned} 중 {free} 남음",
    },
    "sk_pick": {
        "es": "Selecciona una habilidad del árbol.",
        "en": "Select a skill from the tree.",
        "ja": "ツリーからスキルを選択してください。",
        "zh": "请从技能树中选择技能。",
        "ko": "트리에서 스킬을 선택하세요.",
    },
    "sk_lv": {
        "es": "Nv.",
        "en": "Lv.",
        "ja": "Lv.",
        "zh": "等级",
        "ko": "Lv.",
    },
    # ---------------------------------------------------------------- datos
    "data_title": {
        "es": "Faltan datos del juego",
        "en": "Game data missing",
        "ja": "ゲームデータがありません",
        "zh": "缺少游戏数据",
        "ko": "게임 데이터가 없습니다",
    },
    "data_text": {
        "es": ("El editor funciona, pero sin nombres de objetos ni retratos.\n\n"
               "Para generarlos:\n"
               "1. Coloca EO1HD_Extractor.exe en esta misma carpeta.\n"
               "2. Ejecútalo y pulsa «Extraer todo».\n"
               "3. Vuelve a abrir el editor."),
        "en": ("The editor works, but without item names or portraits.\n\n"
               "To generate them:\n"
               "1. Put EO1HD_Extractor.exe in this same folder.\n"
               "2. Run it and press \"Extract everything\".\n"
               "3. Open the editor again."),
        "ja": ("エディタは動きますが、アイテム名と立ち絵が表示されません。\n\n"
               "生成するには:\n"
               "1. EO1HD_Extractor.exe をこのフォルダに置きます。\n"
               "2. 実行して「すべて抽出」を押します。\n"
               "3. エディタを開き直します。"),
        "zh": ("编辑器可以运行，但没有物品名称和立绘。\n\n"
               "生成方法：\n"
               "1. 将 EO1HD_Extractor.exe 放到此文件夹。\n"
               "2. 运行并点击“全部提取”。\n"
               "3. 重新打开编辑器。"),
        "ko": ("편집기는 작동하지만 아이템 이름과 일러스트가 없습니다.\n\n"
               "생성하려면:\n"
               "1. EO1HD_Extractor.exe 를 이 폴더에 둡니다.\n"
               "2. 실행하고 \"모두 추출\"을 누릅니다.\n"
               "3. 편집기를 다시 엽니다."),
    },
    "data_run": {
        "es": "Abrir el extractor",
        "en": "Open the extractor",
        "ja": "エクストラクタを開く",
        "zh": "打开提取器",
        "ko": "추출기 열기",
    },
    "data_skip": {
        "es": "Continuar sin datos",
        "en": "Continue without data",
        "ja": "データなしで続ける",
        "zh": "不提取，继续",
        "ko": "데이터 없이 계속",
    },
    "data_running": {
        "es": "Extractor abierto: los datos se cargarán al terminar.",
        "en": "Extractor running: the data will load when it finishes.",
        "ja": "抽出器を実行中です。終了するとデータが読み込まれます。",
        "zh": "提取器运行中，完成后会自动加载数据。",
        "ko": "추출기 실행 중입니다. 끝나면 데이터가 로드됩니다.",
    },
    "data_reloaded": {
        "es": "Datos del juego cargados.",
        "en": "Game data loaded.",
        "ja": "ゲームデータを読み込みました。",
        "zh": "游戏数据已加载。",
        "ko": "게임 데이터를 불러왔습니다.",
    },
    "data_items": {
        "es": "nombres de objetos", "en": "item names",
        "ja": "アイテム名", "zh": "物品名称", "ko": "아이템 이름",
    },
    "data_skills": {
        "es": "habilidades", "en": "skills",
        "ja": "スキル", "zh": "技能", "ko": "스킬",
    },
    "data_faces": {
        "es": "retratos", "en": "portraits",
        "ja": "立ち絵", "zh": "立绘", "ko": "일러스트",
    },
    "data_missing_list": {
        "es": "Falta: {lista}.",
        "en": "Missing: {lista}.",
        "ja": "不足: {lista}",
        "zh": "缺少：{lista}",
        "ko": "없음: {lista}",
    },
    "data_found_list": {
        "es": "Ya cargado: {lista}.",
        "en": "Already loaded: {lista}.",
        "ja": "読み込み済み: {lista}",
        "zh": "已加载：{lista}",
        "ko": "이미 로드됨: {lista}",
    },
    "data_reload": {
        "es": "Recargar datos", "en": "Reload data",
        "ja": "データを再読み込み", "zh": "重新加载数据", "ko": "데이터 다시 불러오기",
    },
    "data_still_missing": {
        "es": "Sigue faltando: {lista}.\n\nComprueba que el extractor terminó sin errores.",
        "en": "Still missing: {lista}.\n\nCheck that the extractor finished without errors.",
        "ja": "まだ不足しています: {lista}\n\n抽出器がエラーなく終了したか確認してください。",
        "zh": "仍然缺少：{lista}\n\n请确认提取器已无错误地完成。",
        "ko": "아직 없음: {lista}\n\n추출기가 오류 없이 끝났는지 확인하세요.",
    },
    "data_no_faces": {
        "es": "Faltan los retratos (opcional): ejecuta el extractor para verlos.",
        "en": "Portraits missing (optional): run the extractor to get them.",
        "ja": "立ち絵がありません（任意）：抽出器を実行してください。",
        "zh": "缺少立绘（可选）：运行提取器即可获取。",
        "ko": "일러스트 없음(선택): 추출기를 실행하세요.",
    },
    "data_ok_status": {
        "es": "Datos del juego cargados: {n} objetos.",
        "en": "Game data loaded: {n} items.",
        "ja": "ゲームデータ読み込み済み: {n} アイテム",
        "zh": "游戏数据已加载：{n} 个物品",
        "ko": "게임 데이터 로드됨: {n}개 아이템",
    },
    # ---------------------------------------------------------------- extractor
    "ext_title": {
        "es": "EO1 HD · Extractor de datos",
        "en": "EO1 HD · Data extractor",
        "ja": "EO1 HD · データ抽出器",
        "zh": "EO1 HD · 数据提取器",
        "ko": "EO1 HD · 데이터 추출기",
    },
    "ext_heading": {
        "es": "Extractor de datos para el editor",
        "en": "Data extractor for the editor",
        "ja": "エディタ用データ抽出器",
        "zh": "编辑器数据提取器",
        "ko": "편집기용 데이터 추출기",
    },
    "ext_sub": {
        "es": "Genera los archivos que el editor necesita a partir de tu instalación del juego.",
        "en": "Builds the files the editor needs from your game installation.",
        "ja": "ゲームのインストールから、エディタが必要とするファイルを生成します。",
        "zh": "从你的游戏安装中生成编辑器所需的文件。",
        "ko": "게임 설치 폴더에서 편집기에 필요한 파일을 생성합니다.",
    },
    "ext_folder": {
        "es": "Carpeta del juego:", "en": "Game folder:",
        "ja": "ゲームのフォルダ:", "zh": "游戏文件夹：", "ko": "게임 폴더:",
    },
    "ext_browse": {
        "es": "Examinar…", "en": "Browse…",
        "ja": "参照…", "zh": "浏览…", "ko": "찾아보기…",
    },
    "ext_detect": {
        "es": "Detectar", "en": "Detect",
        "ja": "自動検出", "zh": "自动检测", "ko": "자동 찾기",
    },
    "ext_all": {
        "es": "Extraer todo", "en": "Extract everything",
        "ja": "すべて抽出", "zh": "全部提取", "ko": "모두 추출",
    },
    "ext_texts": {
        "es": "Textos", "en": "Texts", "ja": "テキスト", "zh": "文本", "ko": "텍스트",
    },
    "ext_faces": {
        "es": "Retratos", "en": "Portraits", "ja": "立ち絵", "zh": "立绘", "ko": "일러스트",
    },
    "ext_names": {
        "es": "Nombres", "en": "Names", "ja": "名称", "zh": "名称", "ko": "이름",
    },
    "ext_equip": {
        "es": "Equipo por clase", "en": "Equipment per class",
        "ja": "クラス別装備", "zh": "各职业装备", "ko": "직업별 장비",
    },
    "ext_tree": {
        "es": "Árbol de habilidades", "en": "Skill tree",
        "ja": "スキルツリー", "zh": "技能树", "ko": "스킬 트리",
    },
    "ext_lang": {
        "es": "Idioma:", "en": "Language:", "ja": "言語:", "zh": "语言：", "ko": "언어:",
    },
    "ext_footer": {
        "es": "Los archivos se guardan junto a este programa. Coloca el extractor en la misma carpeta que el editor.",
        "en": "Files are saved next to this program. Keep the extractor in the same folder as the editor.",
        "ja": "ファイルはこのプログラムの隣に保存されます。エディタと同じフォルダに置いてください。",
        "zh": "文件保存在此程序旁边。请把提取器放在编辑器同一个文件夹。",
        "ko": "파일은 이 프로그램 옆에 저장됩니다. 편집기와 같은 폴더에 두세요.",
    },
    "ext_ready": {
        "es": "Listo.", "en": "Ready.", "ja": "準備完了。", "zh": "就绪。", "ko": "준비됨.",
    },
    "ext_working": {
        "es": "Trabajando…", "en": "Working…",
        "ja": "処理中…", "zh": "处理中…", "ko": "작업 중…",
    },
    "ext_done": {
        "es": "Terminado.", "en": "Finished.", "ja": "完了。", "zh": "完成。", "ko": "완료.",
    },
    "ext_error": {
        "es": "Error (ver el registro).", "en": "Error (see the log).",
        "ja": "エラー（ログを参照）。", "zh": "错误（请查看日志）。", "ko": "오류(로그 참조).",
    },
    "ext_need_folder": {
        "es": "Falta la carpeta", "en": "Folder missing",
        "ja": "フォルダがありません", "zh": "缺少文件夹", "ko": "폴더 없음",
    },
    "ext_need_folder_text": {
        "es": "Indica la carpeta donde está instalado EOHD.",
        "en": "Select the folder where EOHD is installed.",
        "ja": "EOHD のインストール先フォルダを指定してください。",
        "zh": "请选择 EOHD 安装所在的文件夹。",
        "ko": "EOHD 가 설치된 폴더를 지정하세요.",
    },
    "ext_log_texts": {
        "es": "Extrayendo textos del juego…", "en": "Extracting game texts…",
        "ja": "ゲームのテキストを抽出中…", "zh": "正在提取游戏文本…", "ko": "게임 텍스트 추출 중…",
    },
    "ext_log_faces": {
        "es": "Extrayendo retratos…", "en": "Extracting portraits…",
        "ja": "立ち絵を抽出中…", "zh": "正在提取立绘…", "ko": "일러스트 추출 중…",
    },
    "ext_log_names": {
        "es": "Generando nombres (objetos, habilidades, clases)…",
        "en": "Building names (items, skills, classes)…",
        "ja": "名称を生成中（アイテム・スキル・クラス）…",
        "zh": "正在生成名称（物品、技能、职业）…",
        "ko": "이름 생성 중 (아이템, 스킬, 직업)…",
    },
    "ext_log_equip": {
        "es": "Generando restricciones de equipo por clase…",
        "en": "Building per-class equipment rules…",
        "ja": "クラス別の装備制限を生成中…",
        "zh": "正在生成各职业装备限制…",
        "ko": "직업별 장비 제한 생성 중…",
    },
    "ext_log_tree": {
        "es": "Descargando el árbol de habilidades…",
        "en": "Downloading the skill tree…",
        "ja": "スキルツリーをダウンロード中…",
        "zh": "正在下载技能树…",
        "ko": "스킬 트리 다운로드 중…",
    },
    "ext_log_tree_gen": {
        "es": "Generando skilltree.py…", "en": "Building skilltree.py…",
        "ja": "skilltree.py を生成中…", "zh": "正在生成 skilltree.py…",
        "ko": "skilltree.py 생성 중…",
    },
    "ext_log_exists": {
        "es": "{archivo} ya existe", "en": "{archivo} already exists",
        "ja": "{archivo} は既にあります", "zh": "{archivo} 已存在", "ko": "{archivo} 이미 있음",
    },
    "ext_log_downloaded": {
        "es": "{archivo} descargado", "en": "{archivo} downloaded",
        "ja": "{archivo} をダウンロードしました", "zh": "{archivo} 已下载",
        "ko": "{archivo} 다운로드됨",
    },
    "ext_faces_ok": {
        "es": "{n} retratos guardados", "en": "{n} portraits saved",
        "ja": "{n} 枚の立ち絵を保存しました", "zh": "已保存 {n} 张立绘",
        "ko": "{n}개 일러스트 저장됨",
    },
    "ext_faces_none": {
        "es": "no se pudo extraer ningún retrato (ver arriba)",
        "en": "no portrait could be extracted (see above)",
        "ja": "立ち絵を 1 枚も抽出できませんでした（上記参照）",
        "zh": "未能提取任何立绘（见上文）",
        "ko": "일러스트를 하나도 추출하지 못했습니다 (위 참조)",
    },
    "ext_finished": {
        "es": "Terminado.", "en": "Done.",
        "ja": "完了しました。", "zh": "已完成。", "ko": "완료되었습니다.",
    },
    "ext_error_log": {
        "es": "Error:", "en": "Error:", "ja": "エラー:", "zh": "错误：", "ko": "오류:",
    },
    "data_open_folder": {
        "es": "Abrir la carpeta",
        "en": "Open folder",
        "ja": "フォルダを開く",
        "zh": "打开文件夹",
        "ko": "폴더 열기",
    },
    # ---------------------------------------------------------------- equipo
    "eq_title": {
        "es": "Equipo",
        "en": "Equipment",
        "ja": "装備",
        "zh": "装备",
        "ko": "장비",
    },
    "eq_weapon": {
        "es": "Arma",
        "en": "Weapon",
        "ja": "武器",
        "zh": "武器",
        "ko": "무기",
    },
    "eq_armor": {
        "es": "Armadura {n}",
        "en": "Armor {n}",
        "ja": "防具 {n}",
        "zh": "护甲 {n}",
        "ko": "방어구 {n}",
    },
    "eq_none": {
        "es": "(vacío)",
        "en": "(empty)",
        "ja": "（なし）",
        "zh": "（空）",
        "ko": "(없음)",
    },
    "eq_apply": {
        "es": "Cambiar equipo",
        "en": "Change equipment",
        "ja": "装備を変更",
        "zh": "更换装备",
        "ko": "장비 변경",
    },
    "eq_change": {
        "es": "Cambio",
        "en": "Change",
        "ja": "変更",
        "zh": "变化",
        "ko": "변화",
    },
    "eq_pick_char": {
        "es": "Selecciona un personaje para ver su equipo.",
        "en": "Select a character to see their equipment.",
        "ja": "装備を見るキャラクターを選択してください。",
        "zh": "请选择要查看装备的角色。",
        "ko": "장비를 볼 캐릭터를 선택하세요.",
    },
    "eq_no_items": {
        "es": "no hay objetos de ese tipo en el inventario",
        "en": "no items of that kind in the inventory",
        "ja": "その種類のアイテムが所持品にありません",
        "zh": "背包里没有该类物品",
        "ko": "소지품에 해당 종류의 아이템이 없습니다",
    },
    "eq_applied": {
        "es": "Equipo actualizado.",
        "en": "Equipment updated.",
        "ja": "装備を更新しました。",
        "zh": "装备已更新。",
        "ko": "장비를 갱신했습니다.",
    },
    "eq_hint": {
        "es": "Elige otro objeto en un desplegable para ver el cambio antes de aplicarlo.",
        "en": "Pick another item in a dropdown to preview the change before applying it.",
        "ja": "変更前に、ドロップダウンで別のアイテムを選んで差分を確認できます。",
        "zh": "在应用前，可在下拉框中选择其他物品预览变化。",
        "ko": "적용하기 전에 드롭다운에서 다른 아이템을 골라 변화를 미리 볼 수 있습니다.",
    },
    "eq_bag_full": {
        "es": "La bolsa del gremio está llena: no hay hueco para el objeto que desequipas.",
        "en": "The guild storage is full: there is no room for the item you are removing.",
        "ja": "ギルド倉庫がいっぱいです。外すアイテムを置く場所がありません。",
        "zh": "公会仓库已满，没有空位放置卸下的物品。",
        "ko": "길드 창고가 가득 찼습니다. 해제한 아이템을 둘 자리가 없습니다.",
    },
    "eq_not_in_bag": {
        "es": "{item} no está en la bolsa del gremio: solo se puede equipar lo que hay en el inventario.",
        "en": "{item} is not in the guild storage: only items in the inventory can be equipped.",
        "ja": "{item} はギルド倉庫にありません。装備できるのは所持品にある物だけです。",
        "zh": "{item} 不在公会仓库中：只能装备背包里的物品。",
        "ko": "{item} 은(는) 길드 창고에 없습니다. 소지품에 있는 것만 장비할 수 있습니다.",
    },
    "eq_current": {
        "es": "Actual",
        "en": "Current",
        "ja": "現在",
        "zh": "当前",
        "ko": "현재",
    },
    "eq_new": {
        "es": "Nuevo",
        "en": "New",
        "ja": "変更後",
        "zh": "更改后",
        "ko": "변경 후",
    },
    "eq_optimal": {
        "es": "Equipo óptimo",
        "en": "Optimal gear",
        "ja": "最適装備",
        "zh": "最佳装备",
        "ko": "최적 장비",
    },
    "eq_restricted": {
        "es": "solo objetos que puede usar la clase",
        "en": "only items the class can use",
        "ja": "このクラスが使えるアイテムのみ",
        "zh": "仅显示该职业可用的物品",
        "ko": "이 클래스가 쓸 수 있는 아이템만",
    },
    "sk_no_room": {
        "es": "No quedan puntos libres.",
        "en": "No free points left.",
        "ja": "残りのポイントがありません。",
        "zh": "没有剩余点数。",
        "ko": "남은 포인트가 없습니다.",
    },
    "sk_max": {
        "es": "Nivel máximo de la habilidad: 10.",
        "en": "Maximum skill level is 10.",
        "ja": "スキルの最大レベルは 10 です。",
        "zh": "技能最高等级为 10。",
        "ko": "스킬 최대 레벨은 10입니다.",
    },
    "sk_reset": {
        "es": "Quitar todos los puntos",
        "en": "Remove all points",
        "ja": "ポイントをすべて外す",
        "zh": "移除全部点数",
        "ko": "모든 포인트 제거",
    },
    "sk_reset_ask": {
        "es": "¿Poner a 0 todas las habilidades de este personaje?",
        "en": "Set all skills of this character to 0?",
        "ja": "このキャラクターのスキルをすべて 0 にしますか？",
        "zh": "将此角色的所有技能设为 0？",
        "ko": "이 캐릭터의 모든 스킬을 0으로 설정할까요?",
    },
    "sk_saved": {
        "es": "Cambios en memoria — pulsa Guardar",
        "en": "Changes in memory — press Save",
        "ja": "メモリ上で変更済み — 保存を押してください",
        "zh": "已在内存中修改 — 请按保存",
        "ko": "메모리에 적용됨 — 저장을 누르세요",
    },
    "sk_requires": {
        "es": "requiere", "en": "requires", "ja": "必要:",
        "zh": "需要", "ko": "필요:",
    },
    "sk_locked": {
        "es": "Bloqueada: necesitas {req}.",
        "en": "Locked: you need {req}.",
        "ja": "ロック中: {req} が必要です。",
        "zh": "已锁定：需要 {req}。",
        "ko": "잠김: {req} 필요.",
    },
    "sk_hint": {
        "es": "Los puntos se descuentan de los ganados (nivel + 2). Los atributos se recalculan al subir de nivel.",
        "en": "Points are taken from those earned (level + 2). Stats are recalculated on the next level up.",
        "ja": "ポイントは獲得分（レベル + 2）から差し引かれます。能力値は次のレベルアップで再計算されます。",
        "zh": "点数从已获得点数中扣除（等级 + 2）。能力值会在下次升级时重算。",
        "ko": "포인트는 획득한 양(레벨 + 2)에서 차감됩니다. 능력치는 다음 레벨업 시 재계산됩니다.",
    },
    "t_fatal": {
        "es": "Error fatal",
        "en": "Fatal error",
        "ja": "致命的なエラー",
        "zh": "致命错误",
        "ko": "치명적 오류",
    },
}


def get(lang, key):
    """Devuelve el texto de la clave en el idioma pedido, con respaldo a EN y ES."""
    val = T.get(key)
    if val is None:
        return key
    if isinstance(val, str):
        return val
    return val.get(lang) or val.get("en") or val.get("es") or val.get("ja") or key


def available():
    return LANGS


def _settings_path(base_dir):
    import os
    return os.path.join(base_dir, "settings.json")


def load_lang(base_dir):
    """Lee el idioma guardado; si no existe, usa el del sistema si esta soportado."""
    import json, os, locale
    try:
        with open(_settings_path(base_dir), encoding="utf-8-sig") as f:
            code = (json.load(f) or {}).get("lang")
        if code in {c for c, _ in LANGS}:
            return code
    except Exception:
        pass
    try:
        sysname = locale.getdefaultlocale()[0] or ""
    except Exception:
        sysname = ""
    low = sysname.lower()
    if low.startswith("ja"):
        return "ja"
    if low.startswith("zh"):
        return "zh"
    if low.startswith("ko"):
        return "ko"
    if low.startswith("es"):
        return "es"
    if low.startswith("en"):
        return "en"
    return DEFAULT


def save_lang(base_dir, code):
    import json
    path = _settings_path(base_dir)
    data = {}
    try:
        with open(path, encoding="utf-8-sig") as f:
            data = json.load(f) or {}
    except Exception:
        data = {}
    data["lang"] = code
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def load_setting(base_dir, key, default=None):
    """Lee un valor de settings.json."""
    import json
    try:
        with open(_settings_path(base_dir), encoding="utf-8-sig") as f:
            return (json.load(f) or {}).get(key, default)
    except Exception:
        return default


def save_setting(base_dir, key, value):
    """Guarda un valor en settings.json sin tocar los demas."""
    import json
    path = _settings_path(base_dir)
    data = {}
    try:
        with open(path, encoding="utf-8-sig") as f:
            data = json.load(f) or {}
    except Exception:
        data = {}
    data[key] = value
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
