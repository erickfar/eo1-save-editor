# -*- coding: utf-8 -*-
"""Genera skilltree.py completo a partir de las páginas de la wiki.

Uso (desde la carpeta donde están wiki_*.txt y el juego):
    python gen_skilltree_wiki.py

Cruza los nombres en inglés de la wiki con los del juego y escribe
REQS[clase][slot] = [(slot_requerido, nivel), ...].
"""
import io
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
for ruta in (AQUI, RAIZ, os.getcwd()):
    if ruta not in sys.path:
        sys.path.insert(0, ruta)
import eo1_editor as E
from parse_wiki_skills import PAGINAS, parsear

_carpeta_datos = os.getcwd()
if not os.path.exists(os.path.join(_carpeta_datos, "skillnames.py")):
    _carpeta_datos = RAIZ
E.load_data(_carpeta_datos)
E.set_names_lang("en")

# como llama la wiki a algunas habilidades en los prerrequisitos
ALIAS = {
    "swords": "sword mastery",
    "shields": "shield mastery",
    "katanas": "katana mastery",
    "staves": "staff mastery",
    "clubs": "staff mastery",
    "f. guard": "front guard",
    "b. guard": "rear guard",
}


def main():
    lineas, errores = [], []
    for cls, archivo in PAGINAS.items():
        ruta = os.path.join(os.getcwd(), archivo)
        if not os.path.exists(ruta):
            errores.append(f"clase {cls}: falta {archivo}")
            continue
        wiki = parsear(ruta)
        juego = [E.skill_info(cls, k)[0] for k in range(21)]
        indice = {n.strip().lower(): k for k, n in enumerate(juego)}

        def buscar(nombre):
            n = nombre.strip().lower()
            return indice.get(n, indice.get(ALIAS.get(n, n)))

        reqs = {}
        for nombre, pares in wiki.items():
            slot = buscar(nombre)
            if slot is None:
                errores.append(f"clase {cls}: habilidad desconocida {nombre!r}")
                continue
            lista = []
            for pre, lvl in pares:
                ps = buscar(pre)
                if ps is None:
                    errores.append(f"clase {cls}: prerrequisito desconocido {pre!r}")
                    continue
                lista.append((ps, lvl))
            if lista:
                reqs[slot] = sorted(lista)
        lineas.append((cls, juego, reqs))

    print("errores:", errores or "ninguno")

    bloques = []
    for cls, juego, reqs in lineas:
        filas = []
        for slot in sorted(reqs):
            detalle = " + ".join(f"{juego[p]} {l}" for p, l in reqs[slot])
            filas.append(f"        {slot}: {reqs[slot]},  # {juego[slot]} <- {detalle}")
        bloques.append(f"    {cls}: {{\n" + "\n".join(filas) + "\n    },")

    texto = ("# Requisitos de habilidades por clase.\n#\n"
             "# Formato: REQS[clase][slot] = [(slot_requerido, nivel), ...]\n"
             "# Generado a partir de las paginas de habilidades de Etrian Odyssey Wiki.\n\n"
             "REQS = {\n" + "\n\n".join(bloques) + "\n}\n")
    io.open("skilltree.py", "w", encoding="utf-8", newline="\n").write(texto)
    print("escrito skilltree.py")
    for cls, juego, reqs in lineas:
        print(f"  clase {cls}: {len(reqs)} habilidades con requisito")


if __name__ == "__main__":
    main()
