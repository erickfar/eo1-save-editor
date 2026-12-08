# -*- coding: utf-8 -*-
"""Genera skillnames.py con los nombres y descripciones en los 5 idiomas.

Uso:
    python gen_skillnames.py

Cada clase tiene 21 habilidades, en el mismo orden que el array del save:
    indice global N = clase * 21 + posicion + 1
    nombre          = skillname_N
    descripcion     = playerskillexp_N

El resultado es un diccionario por idioma:
    SKILLS = {"es": {clase: [[nombre, descripcion], ...]}, "en": {...}, ...}

La aplicacion elige la tabla segun el idioma de la interfaz y, si falta una
traduccion, usa el ingles y luego el japones.
"""
import os
import sys

TSV = os.path.join("textlabels", "tree1_text_label_skill_Steam.tsv")
CLASSES = 9
SLOTS = 21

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
                    return v.replace("<br>", " ").replace("\xa0", " ").strip()
        return ""

    tablas = {}
    for lang in LANGS:
        skills = {}
        vacios = 0
        for c in range(CLASSES):
            fila = []
            for k in range(SLOTS):
                n = c * SLOTS + k + 1
                nombre = text(f"skillname_{n}", lang)
                desc = text(f"playerskillexp_{n}", lang)
                if not nombre:
                    vacios += 1
                    nombre = f"Skill {k + 1}"
                fila.append([nombre, desc])
            skills[c] = fila
        tablas[lang] = skills
        print(f"{lang}: clase 6 -> {[x[0] for x in skills[6][:4]]}  (sin nombre: {vacios})")

    with open("skillnames.py", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Nombres y descripciones de habilidades extraidos de tu instalacion.\n")
        f.write("# Generado por herramientas/gen_skillnames.py (5 idiomas).\n")
        f.write("LANGS = " + repr(list(LANGS)) + "\n")
        f.write("SKILLS = " + repr(tablas) + "\n")

    print("escrito skillnames.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
