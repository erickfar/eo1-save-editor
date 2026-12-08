# -*- coding: utf-8 -*-
"""Extrae los textos del juego (TSV) a la carpeta textlabels/.

Uso:
    python dump_textlabels.py                 # detecta la instalacion de Steam
    python dump_textlabels.py "D:\\...\\EOHD"  # ruta indicada

Tambien se puede llamar como funcion desde el extractor:
    from dump_textlabels import main
    main(carpeta_juego)
"""
import os
import sys

RUTAS = [
    r"C:\Program Files (x86)\Steam\steamapps\common\EOHD",
    r"C:\Program Files\Steam\steamapps\common\EOHD",
    r"D:\Steam\steamapps\common\EOHD",
    r"D:\SteamLibrary\steamapps\common\EOHD",
    r"E:\SteamLibrary\steamapps\common\EOHD",
]
BUNDLE = "tempcommon_assets_textlabel_"


def carpeta_bundles(juego):
    return os.path.join(juego, "Etrian Odyssey_Data", "StreamingAssets", "aa",
                        "StandaloneWindows64")


def detectar():
    for ruta in RUTAS:
        if os.path.isdir(carpeta_bundles(ruta)):
            return ruta
    return ""


def buscar_bundle(carpeta, prefijo):
    if not os.path.isdir(carpeta):
        return None
    for nombre in sorted(os.listdir(carpeta)):
        if nombre.startswith(prefijo) and nombre.endswith(".bundle"):
            return os.path.join(carpeta, nombre)
    return None


def main(juego=None, salida="textlabels"):
    """Extrae los TSV. Devuelve cuantos archivos escribio."""
    import UnityPy

    juego = juego or detectar()
    if not juego:
        raise RuntimeError("no encuentro la instalación del juego")
    bundle = buscar_bundle(carpeta_bundles(juego), BUNDLE)
    if not bundle:
        raise RuntimeError("no encuentro el bundle de textos")

    env = UnityPy.load(bundle)
    os.makedirs(salida, exist_ok=True)
    n = 0
    for o in env.objects:
        if o.type.name != "TextAsset":
            continue
        d = o.read()
        nombre = getattr(d, "m_Name", "?")
        raw = d.m_Script
        if isinstance(raw, str):
            raw = raw.encode("utf-8", "surrogateescape")
        limpio = "".join(c if c.isalnum() or c in "._-" else "_" for c in nombre)[:60]
        with open(os.path.join(salida, limpio + ".tsv"), "wb") as f:
            f.write(raw)
        n += 1
    print(f"{n} archivos de texto guardados en {salida}/")
    return n


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1] if len(sys.argv) > 1 else None) else 1)
