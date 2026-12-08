# -*- coding: utf-8 -*-
"""Genera itemnames.py con los nombres de objetos en los 5 idiomas.

Uso:
    python gen_itemnames.py

El resultado es un diccionario por idioma:
    NAMES = {"es": {id: nombre, ...}, "en": {...}, ...}

La aplicacion elige la tabla segun el idioma de la interfaz. Si un idioma no
tiene traduccion para un objeto se usa el ingles y, en su defecto, el japones.
"""
import os
import sys

TSV = os.path.join("textlabels", "tree1_text_label_item_Steam.tsv")

LANGS = ("es", "en", "ja", "zh", "ko")

COLUMNS = {
    "es": "LanguageES",
    "en": "LanguageEN",
    "ja": "LanguageJP",
    "zh": "LanguageCNSi",   # chino simplificado
    "ko": "LanguageKO",
}


def main():
    if not os.path.exists(TSV):
        print(f"no encuentro {TSV}")
        print("ejecuta antes: python dump_textlabels.py")
        return 1

    data = open(TSV, "rb").read().decode("utf-8-sig")
    lines = data.splitlines()
    hdr = lines[0].split("\t")
    idx = {code: (hdr.index(col) if col in hdr else None) for code, col in COLUMNS.items()}
    idx["jp"] = hdr.index("LanguageJP") if "LanguageJP" in hdr else None
    idx["en"] = hdr.index("LanguageEN") if "LanguageEN" in hdr else None

    filas = []
    for ln in lines[1:]:
        parts = ln.split("\t")
        if not parts or not parts[0].startswith("itemname_"):
            continue
        try:
            n = int(parts[0][len("itemname_"):])
        except ValueError:
            continue
        filas.append((n, parts))

    def cell(parts, code):
        c = idx.get(code)
        if c is None or c >= len(parts):
            return ""
        v = parts[c].strip()
        return "" if v in ("", "-") else v

    tablas = {}
    for lang in LANGS:
        names = {}
        for n, parts in filas:
            val = cell(parts, lang) or cell(parts, "en") or cell(parts, "jp")
            if val:
                names[n] = val
        tablas[lang] = names
        print(f"{lang}: {len(names)} nombres")

    with open("itemnames.py", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Nombres de objetos extraidos de tu instalacion del juego.\n")
        f.write("# Generado por herramientas/gen_itemnames.py (5 idiomas).\n")
        f.write("LANGS = " + repr(list(LANGS)) + "\n")
        f.write("NAMES = " + repr(tablas) + "\n")

    print("escrito itemnames.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
