# -*- coding: utf-8 -*-
"""Auditoria previa a publicar (mantenedores).

Comprueba, antes de subir nada:
  1. que el repositorio no tenga datos del juego ni material sensible,
  2. que los ZIP publicados no lleven retratos ni textos del juego,
  3. que los ejecutables no lleven dentro los modulos de datos,
  4. que todos los textos esten en los cinco idiomas,
  5. que los README expliquen la descarga y el aviso legal,
  6. que los datos generados esten fuera de la carpeta del repositorio.

Uso (desde cualquier sitio):
    python herramientas/revisar_publicacion.py

Devuelve 0 si todo esta bien y 1 si hay algun problema.
"""
import io
import os
import re
import subprocess
import sys
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = AQUI if os.path.isdir(os.path.join(AQUI, ".git")) else os.path.dirname(AQUI)
PROY = os.path.dirname(REPO)

PROHIBIDOS = re.compile(
    r"(^|/)(itemnames|skillnames|classnames|itemstats|classequip|skilltree)\.py$"
    r"|\.pfx$|\.cer$|\.bin$|\.sav$|settings\.json$"
    r"|(^|/)portraits(/|$)|(^|/)textlabels(/|$)|(^|/)il2cppdumper(/|$)"
    r"|wiki_.*\.txt$|\.bundle$|\.zip$", re.I)
RUTAS_PERSONALES = re.compile(r"C:\\\\Users\\\\|/home/|/Users/[A-Za-z]")
DATOS = ("itemnames", "skillnames", "classnames", "itemstats", "classequip", "skilltree")
IDIOMAS = ("es", "en", "ja", "zh", "ko")

fallos, avisos = [], []


def ok(m):
    print("  OK    " + m)


def mal(m):
    fallos.append(m)
    print("  FALLO " + m)


def aviso(m):
    avisos.append(m)
    print("  aviso " + m)


def revisar_repo():
    print("\n[1] Contenido versionado")
    try:
        salida = subprocess.run(["git", "-C", REPO, "ls-files"],
                                capture_output=True, text=True, check=True).stdout
    except Exception as e:
        mal(f"no se pudo listar git: {e}")
        return
    archivos = [a for a in salida.splitlines() if a.strip()]
    print(f"  {len(archivos)} archivos versionados")
    malos = [a for a in archivos if PROHIBIDOS.search(a)]
    for a in malos:
        mal(f"archivo prohibido versionado: {a}")
    if not malos:
        ok("sin datos del juego ni material sensible")

    personales = []
    for a in archivos:
        if os.path.basename(a) == "revisar_publicacion.py":
            continue  # contiene el patron de busqueda por definicion
        ruta = os.path.join(REPO, a)
        if not os.path.isfile(ruta) or os.path.getsize(ruta) > 2_000_000:
            continue
        try:
            txt = io.open(ruta, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        if RUTAS_PERSONALES.search(txt):
            personales.append(a)
    for a in personales:
        mal(f"ruta personal en {a}")
    if not personales:
        ok("sin rutas personales")


def revisar_zip(nombre):
    ruta = os.path.join(PROY, nombre)
    print(f"\n[2] {nombre}")
    if not os.path.exists(ruta):
        aviso(f"no existe {nombre}")
        return
    with zipfile.ZipFile(ruta) as z:
        nombres = z.namelist()
    retratos = [n for n in nombres if "portraits" in n.lower()]
    datos = [n for n in nombres
             if re.search(r"(itemnames|skillnames|classnames|itemstats|classequip|skilltree)\.py$",
                          n)]
    if retratos:
        mal(f"{len(retratos)} retratos del juego")
    else:
        ok("sin retratos")
    if datos:
        mal(f"datos del juego: {datos[:3]}")
    else:
        ok("sin datos del juego")


def revisar_exe(ruta, etiqueta):
    print(f"\n[3] Ejecutable ({etiqueta})")
    if not os.path.exists(ruta):
        aviso("no encontrado (se omite)")
        return
    try:
        r = subprocess.run([sys.executable, "-m",
                            "PyInstaller.utils.cliutils.archive_viewer",
                            "-l", "-r", ruta], capture_output=True, text=True,
                           timeout=300)
        salida = r.stdout + r.stderr
    except Exception as e:
        aviso(f"no se pudo inspeccionar: {e}")
        return
    modulos = sorted(set(re.findall(r"'(" + "|".join(DATOS) + r")'", salida)))
    if modulos:
        mal(f"lleva datos del juego: {modulos}")
    else:
        ok("no lleva datos del juego")


def revisar_idiomas():
    print("\n[4] Traducciones")
    sys.path.insert(0, REPO)
    try:
        import i18n
    except Exception as e:
        mal(f"no se pudo importar i18n: {e}")
        return
    faltan = {}
    for clave, valor in i18n.T.items():
        if isinstance(valor, str):
            continue
        for code in IDIOMAS:
            if not valor.get(code):
                faltan.setdefault(code, []).append(clave)
    for code, claves in faltan.items():
        mal(f"{code}: faltan {len(claves)} textos (p.ej. {claves[:3]})")
    if not faltan:
        ok(f"{len(i18n.T)} claves en los 5 idiomas")


def revisar_readmes():
    print("\n[5] READMEs")
    necesarios = {
        "README.es.md": ("Descarga", "EO1HD_Extractor", "solo el programa"),
        "README.md": ("Download", "EO1HD_Extractor", "only the program"),
        "README.ja.md": ("ダウンロード", "EO1HD_Extractor", "プログラムのみ"),
        "README.zh-CN.md": ("下载", "EO1HD_Extractor", "只有程序"),
        "README.ko.md": ("다운로드", "EO1HD_Extractor", "프로그램만"),
    }
    for nombre, claves in necesarios.items():
        ruta = os.path.join(REPO, nombre)
        if not os.path.exists(ruta):
            mal(f"falta {nombre}")
            continue
        txt = io.open(ruta, encoding="utf-8").read()
        faltan = [c for c in claves if c not in txt]
        if faltan:
            mal(f"{nombre}: faltan {faltan}")
        else:
            ok(nombre)


def revisar_local():
    print("\n[6] Datos generados fuera del repositorio")
    malos = False
    for nombre in DATOS:
        if os.path.exists(os.path.join(REPO, nombre + ".py")):
            mal(f"{nombre}.py esta en la carpeta del repositorio")
            malos = True
    if os.path.isdir(os.path.join(REPO, "portraits")):
        mal("carpeta portraits/ dentro del repositorio")
        malos = True
    if os.path.isdir(os.path.join(REPO, "textlabels")):
        mal("carpeta textlabels/ dentro del repositorio")
        malos = True
    if not malos:
        ok("los datos generados no estan en el repo")


def main():
    print("=" * 62)
    print(" AUDITORIA PREVIA A PUBLICAR")
    print(" repo: " + REPO)
    print("=" * 62)
    revisar_repo()
    revisar_zip("EO1HD_SaveEditor_portable.zip")
    revisar_zip("EO1HD_Extractor.zip")
    revisar_exe(os.path.join(PROY, "desarrollo", "pack", "EO1HD_SaveEditor",
                             "EO1HD_SaveEditor.exe"), "editor")
    revisar_exe(os.path.join(REPO, "dist_ext2", "EO1HD_Extractor",
                             "EO1HD_Extractor.exe"), "extractor")
    revisar_idiomas()
    revisar_readmes()
    revisar_local()
    print("\n" + "=" * 62)
    if fallos:
        print(f" RESULTADO: {len(fallos)} PROBLEMA(S)")
        for f in fallos:
            print("   - " + f)
        return 1
    print(" RESULTADO: todo correcto" + (f" ({len(avisos)} avisos)" if avisos else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
