# -*- coding: utf-8 -*-
"""Prueba el extractor ejecutando todos los pasos sin ventana."""
import os
import sys

REPO = r"D:\Sistema\Documentos\deepseek-harness\default-workspace\EO1HD-SaveEditor\repositorio"
sys.path.insert(0, REPO)
os.chdir(REPO)

import extractor as X

app = X.Extractor()
app.juego_var.set(app.detectar())
juego = app.juego_var.get()
print("juego detectado:", juego)

pasos = [
    ("textos", lambda: app.paso_textos(juego)),
    ("retratos", lambda: app.paso_retratos(juego)),
    ("nombres", app.paso_nombres),
    ("equipo", app.paso_equipo),
    ("arbol", app.paso_arbol),
]
for nombre, fn in pasos:
    print("\n---", nombre, "---")
    try:
        fn()
    except Exception as e:
        print("ERROR:", type(e).__name__, e)
app.destroy()

print("\n=== archivos generados ===")
for nombre in ("itemnames.py", "skillnames.py", "classnames.py", "itemstats.py",
               "classequip.py", "skilltree.py"):
    ruta = os.path.join(REPO, nombre)
    ok = os.path.exists(ruta)
    print(f"  {nombre:<16}", "OK" if ok else "FALTA",
          (os.path.getsize(ruta) if ok else 0), "bytes")
for carpeta in ("textlabels", "portraits"):
    ruta = os.path.join(REPO, carpeta)
    n = len(os.listdir(ruta)) if os.path.isdir(ruta) else -1
    print(f"  {carpeta}/", n, "archivos")
