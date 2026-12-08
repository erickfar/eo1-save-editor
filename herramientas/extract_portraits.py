# -*- coding: utf-8 -*-
"""Extrae los retratos de los personajes a la carpeta portraits/.

Uso:
    python extract_portraits.py                 # detecta la instalacion de Steam
    python extract_portraits.py "D:\\...\\EOHD"  # ruta indicada

Tambien se puede llamar como funcion desde el extractor:
    from extract_portraits import main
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
BUNDLE = "charabigimgs_assets_all_"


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


def main(juego=None, salida="portraits"):
    """Extrae los retratos. Devuelve cuantas imagenes escribio."""
    import UnityPy

    juego = juego or detectar()
    if not juego:
        raise RuntimeError("no encuentro la instalación del juego")
    bundle = buscar_bundle(carpeta_bundles(juego), BUNDLE)
    if not bundle:
        raise RuntimeError("no encuentro el bundle de retratos")

    env = UnityPy.load(bundle)
    os.makedirs(salida, exist_ok=True)
    vistos = fallos = 0
    primer_error = ""
    n = 0
    for o in env.objects:
        if o.type.name != "Texture2D":
            continue
        vistos += 1
        d = o.read()
        nombre = getattr(d, "m_Name", f"tex{vistos}")
        try:
            img = d.image
        except Exception as e:
            fallos += 1
            if not primer_error:
                primer_error = f"{nombre}: {type(e).__name__}: {e}"
            continue
        limpio = "".join(c if c.isalnum() or c in "._-" else "_" for c in str(nombre))[:60]
        img.save(os.path.join(salida, limpio + ".png"))
        n += 1
    print(f"{vistos} texturas encontradas, {fallos} no se pudieron leer")
    if vistos == 0:
        print("  el bundle no contiene texturas; prueba a ejecutar de nuevo como administrador")
    if primer_error:
        print("  primer error: " + primer_error)
        print("  (si es de decodificacion, faltan las librerias de texturas)")
    print(f"{n} retratos guardados en {salida}/")
    return n


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1] if len(sys.argv) > 1 else None) else 1)
