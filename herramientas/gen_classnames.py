# -*- coding: utf-8 -*-
"""Genera classnames.py con el nombre de cada clase en los 5 idiomas.

Fuente: tree1_text_label_common_Steam.tsv, etiquetas CLASS_NAME_MALE_n y
CLASS_NAME_FEMALE_n. Se guardan las dos variantes porque el juego elige segun el
sexo del personaje (Sanador / Sanadora).

    MALE   = {"es": {0: "Soldado", ...}, ...}
    FEMALE = {"es": {0: "Soldado", ...}, ...}
"""
import os
import sys

TSV = os.path.join("textlabels", "tree1_text_label_common_Steam.tsv")
CLASSES = 9

LANGS = ("es", "en", "ja", "zh", "ko")

COLUMNS = {
    "es": "LanguageES",
    "en": "LanguageEN",
    "ja": "LanguageJP",
    "zh": "LanguageCNSi",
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

    cells = {}
    for ln in lines[1:]:
        parts = ln.split("\t")
        if parts:
            cells[parts[0]] = parts

    def text(label, code):
        parts = cells.get(label)
        if not parts:
            return ""
        for c in (code, "en", "jp"):
            k = idx.get(c)
            if k is not None and k < len(parts):
                v = parts[k].strip()
                if v and v != "-":
                    return v.replace("\xa0", " ").strip()
        return ""

    machos, hembras = {}, {}
    for lang in LANGS:
        m, f = {}, {}
        for c in range(CLASSES):
            m[c] = text(f"CLASS_NAME_MALE_{c}", lang)
            f[c] = text(f"CLASS_NAME_FEMALE_{c}", lang) or m[c]
        machos[lang], hembras[lang] = m, f
        print(f"{lang}: " + str([f[c] for c in range(CLASSES)]))

    with open("classnames.py", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Nombres de clase extraidos de tu instalacion del juego.\n")
        f.write("# Generado por herramientas/gen_classnames.py (5 idiomas).\n")
        f.write("LANGS = " + repr(list(LANGS)) + "\n")
        f.write("MALE = " + repr(machos) + "\n")
        f.write("FEMALE = " + repr(hembras) + "\n")

    print("escrito classnames.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
