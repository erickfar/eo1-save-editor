# -*- coding: utf-8 -*-
"""Genera classequip.py cruzando los nombres en ingles del juego con las guias.

Usa wiki_rules.py (nombre -> clases) y los nombres del juego (itemnames.py).
Debe ejecutarse desde la carpeta donde esta itemnames.py (por defecto, desarrollo).
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.getcwd())


def main():
    import eo1_editor as E
    from wiki_rules import REGLAS, clases

    E.set_names_lang("en")

    por_nombre = {}
    for item in range(1, 3100):
        nom = E.item_name(item)
        if not nom or nom.startswith("武器"):
            continue
        por_nombre.setdefault(nom, []).append(item)

    tabla, sin_match = {}, []
    for nombre, letras in REGLAS.items():
        ids = por_nombre.get(nombre)
        if not ids:
            sin_match.append(nombre)
            continue
        for item in ids:
            tabla[item] = clases(letras)

    print(f"objetos con restriccion: {len(tabla)}")
    print(f"nombres sin correspondencia ({len(sin_match)}): {sin_match}")

    with open("classequip.py", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Restricciones de equipo por clase, deducidas de las guias de EO1.\n")
        f.write("# ALLOWED[objeto] = clases que pueden equiparlo.\n")
        f.write("# Clases: 0 Landsknecht, 1 Survivalist, 2 Protector, 3 Dark Hunter,\n")
        f.write("#         4 Ronin, 5 Medic, 6 Alchemist, 7 Troubadour, 8 Hexer\n")
        f.write("ALLOWED = " + repr({k: tuple(sorted(v)) for k, v in sorted(tabla.items())}) + "\n")
    print("escrito classequip.py")
    return 0


if __name__ == "__main__":
    main()
