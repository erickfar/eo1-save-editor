# -*- coding: utf-8 -*-
"""Parsea las páginas de la wiki (descargadas como wiki_*.txt) y extrae:

    habilidad -> [(prerrequisito, nivel), ...]

Formato de cada bloque en la página:
    | Tornado トルネード |
    | _Sword Skill_ ... **Prerequisite skill(s):** * Swords, lv. 5 |
"""
import io
import os
import re

PAGINAS = {
    0: "wiki_landsknecht.txt",
    1: "wiki_survivalist.txt",
    2: "wiki_protector.txt",
    3: "wiki_darkhunter.txt",
    4: "wiki_ronin.txt",
    5: "wiki_medic.txt",
    6: "wiki_alchemist.txt",
    7: "wiki_troubadour.txt",
    8: "wiki_hexer.txt",
}

TITULO = re.compile(r"^\|\s*([A-Za-z0-9][^|]*?)\s+([^\x00-\x7F][^|]*?)\s*\|\s*$")
PREREQ = re.compile(r"\*\s*([A-Za-z0-9][^*,|]*?),\s*lv\.\s*(\d+)", re.IGNORECASE)


def parsear(path):
    txt = io.open(path, encoding="utf-8", errors="replace").read()
    lineas = txt.splitlines()
    bloques, actual = [], None
    for linea in lineas:
        m = TITULO.match(linea)
        if m and not linea.startswith("| _") and "Level" not in linea:
            if actual:
                bloques.append(actual)
            actual = {"nombre": m.group(1).strip(), "texto": [linea]}
            continue
        if actual is not None:
            actual["texto"].append(linea)
    if actual:
        bloques.append(actual)

    salida = {}
    for b in bloques:
        cuerpo = "\n".join(b["texto"])
        i = cuerpo.find("Prerequisite skill(s)")
        if i < 0:
            salida[b["nombre"]] = []
            continue
        pares = PREREQ.findall(cuerpo[i:i + 400])
        salida[b["nombre"]] = [(n.strip(), int(l)) for n, l in pares]
    return salida


def cargar(carpeta):
    return {cls: parsear(os.path.join(carpeta, f)) for cls, f in PAGINAS.items()}
