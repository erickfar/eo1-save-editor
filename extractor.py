# -*- coding: utf-8 -*-
"""Extractor de datos para EO1 HD Save Editor.

Genera, a partir de una instalacion del juego, los archivos que el editor
necesita para funcionar al completo:

    textlabels/*.tsv     textos del juego
    portraits/*.png      retratos de los personajes
    itemnames.py         nombres de objetos (5 idiomas)
    skillnames.py        nombres y descripciones de habilidades
    classnames.py        nombres de clase
    itemstats.py         bonus de cada objeto
    classequip.py        que objetos puede equipar cada clase
    skilltree.py         requisitos de las habilidades

Uso: ejecutar el .exe (o `python extractor.py`) y pulsar "Extraer todo".
"""
import io
import os
import re
import sys
import threading
import traceback
import urllib.request

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

AQUI = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False)
                                      else __file__))

# rutas tipicas de instalacion
RUTAS_JUEGO = [
    r"C:\Program Files (x86)\Steam\steamapps\common\EOHD",
    r"C:\Program Files\Steam\steamapps\common\EOHD",
    r"D:\Steam\steamapps\common\EOHD",
    r"D:\SteamLibrary\steamapps\common\EOHD",
    r"E:\SteamLibrary\steamapps\common\EOHD",
]

WIKI = {
    0: ("EO1/Landsknecht/Skills", "wiki_landsknecht.txt"),
    1: ("EO1/Survivalist/Skills", "wiki_survivalist.txt"),
    2: ("EO1/Protector/Skills", "wiki_protector.txt"),
    3: ("EO1/Dark_Hunter/Skills", "wiki_darkhunter.txt"),
    4: ("EO1/Ronin/Skills", "wiki_ronin.txt"),
    5: ("EO1/Medic/Skills", "wiki_medic.txt"),
    6: ("EO1/Alchemist/Skills", "wiki_alchemist.txt"),
    7: ("EO1/Troubadour/Skills", "wiki_troubadour.txt"),
    8: ("EO1/Hexer/Skills", "wiki_hexer.txt"),
}


class Extractor(tk.Tk):
    def __init__(self):
        super().__init__()
        os.chdir(AQUI)
        for ruta in (AQUI, os.path.join(AQUI, "herramientas")):
            if ruta not in sys.path:
                sys.path.insert(0, ruta)
        self.title("EO1 HD · Extractor de datos")
        self.geometry("820x560")
        self.configure(bg="#1e1f24")
        self._build()
        self.juego_var.set(self.detectar())

    # ------------------------------------------------------------ interfaz
    def _build(self):
        st = ttk.Style(self)
        try:
            st.theme_use("clam")
        except tk.TclError:
            pass
        st.configure(".", background="#1e1f24", foreground="#e6e6e6",
                     fieldbackground="#2b2d33")
        st.configure("TLabel", background="#1e1f24", foreground="#e6e6e6")
        st.configure("Hint.TLabel", foreground="#9aa0aa")
        st.configure("TButton", padding=6)

        cab = ttk.Frame(self, padding=(14, 12, 14, 4))
        cab.pack(fill="x")
        ttk.Label(cab, text="Extractor de datos para el editor",
                  font=("Segoe UI", 14, "bold"), foreground="#c8a24a").pack(anchor="w")
        ttk.Label(cab, style="Hint.TLabel",
                  text="Genera los archivos que el editor necesita a partir de tu "
                       "instalación del juego.").pack(anchor="w")

        juego = ttk.Frame(self, padding=(14, 6))
        juego.pack(fill="x")
        ttk.Label(juego, text="Carpeta del juego:").pack(side="left")
        self.juego_var = tk.StringVar()
        ttk.Entry(juego, textvariable=self.juego_var).pack(side="left", fill="x",
                                                           expand=True, padx=6)
        ttk.Button(juego, text="Examinar…", command=self.elegir).pack(side="left")
        ttk.Button(juego, text="Detectar", command=self.detectar).pack(side="left", padx=(6, 0))

        botones = ttk.Frame(self, padding=(14, 8))
        botones.pack(fill="x")
        self.btn_todo = ttk.Button(botones, text="Extraer todo",
                                   command=lambda: self.lanzar("todo"))
        self.btn_todo.pack(side="left")
        for texto, paso in (("Textos", "textos"), ("Nombres", "nombres"),
                            ("Equipo por clase", "equipo"),
                            ("Árbol de habilidades", "arbol"),
                            ("Retratos", "retratos")):
            ttk.Button(botones, text=texto,
                       command=lambda p=paso: self.lanzar(p)).pack(side="left", padx=(6, 0))

        self.estado = tk.StringVar(value="Listo.")
        ttk.Label(self, textvariable=self.estado, style="Hint.TLabel",
                  padding=(14, 0)).pack(anchor="w")

        marco = ttk.Frame(self, padding=(14, 4))
        marco.pack(fill="both", expand=True)
        self.log = tk.Text(marco, bg="#15171b", fg="#cfd3da", insertbackground="#cfd3da",
                           relief="flat", wrap="word", font=("Consolas", 9))
        barra = ttk.Scrollbar(marco, orient="vertical", command=self.log.yview)
        self.log.configure(yscrollcommand=barra.set)
        self.log.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        ttk.Label(self, style="Hint.TLabel", padding=(14, 0, 14, 10),
                  text="Los archivos se guardan junto a este programa. Coloca este "
                       "extractor en la misma carpeta que el editor.").pack(anchor="w")

    # ------------------------------------------------------------ utilidades
    def escribir(self, texto):
        self.log.insert("end", texto + "\n")
        self.log.see("end")
        self.update_idletasks()

    def detectar(self):
        try:
            sys.path.insert(0, os.path.join(AQUI, "herramientas"))
            import dump_textlabels
            return dump_textlabels.detectar()
        except Exception:
            return ""

    def elegir(self):
        r = filedialog.askdirectory(title="Carpeta de instalación de EOHD")
        if r:
            self.juego_var.set(r)

    def lanzar(self, paso):
        juego = self.juego_var.get().strip()
        if not juego or not os.path.isdir(juego):
            messagebox.showwarning("Falta la carpeta",
                                   "Indica la carpeta donde está instalado EOHD.")
            return
        self.btn_todo.state(["disabled"])
        self.estado.set("Trabajando…")
        hilo = threading.Thread(target=self._trabajar, args=(paso, juego), daemon=True)
        hilo.start()

    def _trabajar(self, paso, juego):
        try:
            os.chdir(AQUI)
            sys.path.insert(0, AQUI)
            sys.path.insert(0, os.path.join(AQUI, "herramientas"))
            if paso in ("todo", "textos"):
                self.paso_textos(juego)
            if paso in ("todo", "retratos"):
                self.paso_retratos(juego)
            if paso in ("todo", "nombres"):
                self.paso_nombres()
            if paso in ("todo", "equipo"):
                self.paso_equipo()
            if paso in ("todo", "arbol"):
                self.paso_arbol()
            self.escribir("\n✔ Terminado.")
            self.estado.set("Terminado.")
            self._guardar_registro()
        except Exception:
            self.escribir("\n✘ Error:\n" + traceback.format_exc())
            self.estado.set("Error (ver el registro).")
            self._guardar_registro()
        finally:
            self.btn_todo.state(["!disabled"])

    def _guardar_registro(self):
        """Deja extraccion.log junto al programa (para poder revisarlo)."""
        try:
            with io.open("extraccion.log", "w", encoding="utf-8") as f:
                f.write(self.log.get("1.0", "end"))
        except Exception:
            pass

    # ------------------------------------------------------------ pasos
    def _capturar(self, fn, *args):
        """Ejecuta una herramienta y vuelca su salida al registro.

        Los prints de las herramientas se perderian: el exe es de ventana y no
        tiene consola.
        """
        import contextlib
        import io as _io
        buf = _io.StringIO()
        with contextlib.redirect_stdout(buf):
            resultado = fn(*args)
        for linea in buf.getvalue().splitlines():
            if linea.strip():
                self.escribir("  " + linea)
        return resultado

    def paso_textos(self, juego):
        self.escribir("• Extrayendo textos del juego…")
        import dump_textlabels
        self._capturar(dump_textlabels.main, juego)

    def paso_retratos(self, juego):
        self.escribir("• Extrayendo retratos…")
        import extract_portraits
        n = self._capturar(extract_portraits.main, juego)
        if n:
            self.escribir(f"  ✔ {n} retratos guardados")
        else:
            self.escribir("  ✘ no se pudo extraer ningún retrato (ver arriba)")

    def paso_nombres(self):
        self.escribir("• Generando nombres (objetos, habilidades, clases)…")
        import gen_itemnames
        import gen_skillnames
        import gen_classnames
        import gen_itemstats
        for mod in (gen_itemnames, gen_skillnames, gen_classnames, gen_itemstats):
            self._capturar(mod.main)

    def paso_equipo(self):
        self.escribir("• Generando restricciones de equipo por clase…")
        import eo1_editor as E
        E.load_data(AQUI)
        import gen_classequip
        self._capturar(gen_classequip.main)

    def paso_arbol(self):
        self.escribir("• Descargando el árbol de habilidades…")
        for cls, (pagina, archivo) in WIKI.items():
            if os.path.exists(archivo):
                self.escribir(f"  {archivo} ya existe")
                continue
            url = "https://r.jina.ai/https://etrianodyssey.wiki/wiki/" + pagina
            peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(peticion, timeout=60) as r:
                texto = r.read().decode("utf-8", "replace")
            io.open(archivo, "w", encoding="utf-8", newline="\n").write(texto)
            self.escribir(f"  {archivo} descargado")
        self.escribir("• Generando skilltree.py…")
        import eo1_editor as E
        E.load_data(AQUI)
        import gen_skilltree_wiki
        self._capturar(gen_skilltree_wiki.main)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        # comprobacion sin ventana: extrae todo y deja un registro
        registro = io.open("selftest_extractor.log", "w", encoding="utf-8")
        try:
            app = Extractor()
            app.log.configure(state="normal")
            app.escribir("autodiagnostico")
            juego = app.detectar()
            registro.write("juego: " + juego + "\n")
            for nombre, fn in (
                    ("textos", lambda: app.paso_textos(juego)),
                    ("retratos", lambda: app.paso_retratos(juego)),
                    ("nombres", app.paso_nombres),
                    ("equipo", app.paso_equipo),
                    ("arbol", app.paso_arbol)):
                try:
                    fn()
                    registro.write(nombre + ": OK\n")
                except Exception as e:
                    registro.write(f"{nombre}: ERROR {type(e).__name__}: {e}\n")
            app.destroy()
        except Exception:
            registro.write(traceback.format_exc())
        finally:
            registro.close()
        sys.exit(0)
    Extractor().mainloop()
