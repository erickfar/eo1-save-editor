# -*- coding: utf-8 -*-
"""Genera itemstats.py con los bonus de cada objeto, leidos de sus descripciones.

Las descripciones del juego marcan cada stat con etiquetas de color:
    <fcolor,9>ATQ<fcolor,10>+34
Se extraen todos los pares (nombre del stat, valor) en los 5 idiomas.

    STATS = {"es": {6: {"ATQ": 34}, ...}, ...}
"""
import os
import re
import unicodedata
import sys

TSV = os.path.join("textlabels", "tree1_text_label_item_Steam.tsv")

LANGS = ("es", "en", "ja", "zh", "ko")

COLUMNS = {
    "es": "LanguageES",
    "en": "LanguageEN",
    "ja": "LanguageJP",
    "zh": "LanguageCNSi",
    "ko": "LanguageKO",
}

# <fcolor,9>ATQ<fcolor,10>+34   (el japones usa ancho completo: ＋３４)
PATRON = re.compile(r"<fcolor,9>([^<]+)<fcolor,10>([^<]*)")


def main():
    if not os.path.exists(TSV):
        print(f"no encuentro {TSV}")
        print("ejecuta antes: python dump_textlabels.py")
        return 1

    data = open(TSV, "rb").read().decode("utf-8-sig")
    lines = data.splitlines()
    hdr = lines[0].split("\t")
    idx = {code: (hdr.index(col) if col in hdr else None) for code, col in COLUMNS.items()}

    filas = []
    for ln in lines[1:]:
        parts = ln.split("\t")
        if not parts or not parts[0].startswith("itemexp_"):
            continue
        try:
            n = int(parts[0][len("itemexp_"):])
        except ValueError:
            continue
        filas.append((n, parts))

    tablas = {}
    con_stats = 0
    for lang in LANGS:
        c = idx.get(lang)
        stats = {}
        for n, parts in filas:
            if c is None or c >= len(parts):
                continue
            txt = parts[c]
            pares = PATRON.findall(txt)
            if not pares:
                continue
            d = {}
            for nombre, valor in pares:
                nombre = unicodedata.normalize("NFKC", nombre).strip()
                valor = unicodedata.normalize("NFKC", valor).strip()
                m = re.match(r"([+-]?\d+)", valor)
                if not m or not nombre:
                    continue
                d[nombre] = int(m.group(1))
            if d:
                stats[n] = d
        tablas[lang] = stats
        con_stats = len(stats)
        print(f"{lang}: {con_stats} objetos con stats")

    with open("itemstats.py", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Bonus de objetos extraidos de las descripciones del juego.\n")
        f.write("# Generado por herramientas/gen_itemstats.py (5 idiomas).\n")
        f.write("LANGS = " + repr(list(LANGS)) + "\n")
        f.write("STATS = " + repr(tablas) + "\n")

    print("escrito itemstats.py")
    for n in (6, 1001, 1006, 2022, 3003):
        print(" ", n, tablas["es"].get(n), tablas["en"].get(n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
