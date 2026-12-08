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
        import i18n
        self.i18n = i18n
        self.LANG = i18n.load_lang(AQUI)
        self.geometry("880x600")
        self.configure(bg="#1e1f24")
        self._vars = {}
        self._build()
        self._idioma()
        self.juego_var.set(self.detectar())

    def T(self, key, **kw):
        """Texto traducido en el idioma actual."""
        texto = self.i18n.get(self.LANG, key)
        if not kw:
            return texto
        try:
            return texto.format(**kw)
        except Exception:
            return texto

    def _var(self, clave):
        v = tk.StringVar()
        self._vars[clave] = v
        return v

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
        ttk.Label(cab, textvariable=self._var("heading"),
                  font=("Segoe UI", 14, "bold"), foreground="#c8a24a").pack(anchor="w")
        ttk.Label(cab, style="Hint.TLabel", textvariable=self._var("sub"),
                  wraplength=840, justify="left").pack(anchor="w")

        juego = ttk.Frame(self, padding=(14, 6))
        juego.pack(fill="x")
        ttk.Label(juego, textvariable=self._var("folder")).pack(side="left")
        self.juego_var = tk.StringVar()
        ttk.Entry(juego, textvariable=self.juego_var).pack(side="left", fill="x",
                                                           expand=True, padx=6)
        ttk.Button(juego, textvariable=self._var("browse"),
                   command=self.elegir).pack(side="left")
        ttk.Button(juego, textvariable=self._var("detect"),
                   command=self.detectar).pack(side="left", padx=(6, 0))

        self.codigos = [c for c, _ in self.i18n.available()]
        self.nombres = [n for _, n in self.i18n.available()]
        self.lang_var = tk.StringVar()
        combo = ttk.Combobox(juego, textvariable=self.lang_var, values=self.nombres,
                             width=10, state="readonly")
        combo.pack(side="left", padx=(10, 0))
        combo.bind("<<ComboboxSelected>>", self._cambiar_idioma)

        botones = ttk.Frame(self, padding=(14, 8))
        botones.pack(fill="x")
        self.btn_todo = ttk.Button(botones, textvariable=self._var("all"),
                                   command=lambda: self.lanzar("todo"))
        self.btn_todo.pack(side="left")
        for clave, paso in (("texts", "textos"), ("names", "nombres"),
                            ("equip", "equipo"), ("tree", "arbol"),
                            ("faces", "retratos")):
            ttk.Button(botones, textvariable=self._var(clave),
                       command=lambda p=paso: self.lanzar(p)).pack(side="left",
                                                                  padx=(6, 0))

        self.estado = tk.StringVar()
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
                  textvariable=self._var("footer"), wraplength=840,
                  justify="left").pack(anchor="w")

    def _idioma(self):
        """Aplica los textos del idioma actual a toda la ventana."""
        self.title(self.T("ext_title"))
        for clave in list(self._vars):
            self._vars[clave].set(self.T("ext_" + clave))
        try:
            self.lang_var.set(dict(zip(self.codigos, self.nombres))[self.LANG])
        except Exception:
            pass
        self.estado.set(self.T("ext_ready"))

    def _cambiar_idioma(self, _evento=None):
        indice = self.lang_var.current()
        if 0 <= indice < len(self.codigos):
            self.LANG = self.codigos[indice]
            self.i18n.save_lang(AQUI, self.LANG)
            self._idioma()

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
        r = filedialog.askdirectory(title=self.T("ext_need_folder"))
        if r:
            self.juego_var.set(r)

    def lanzar(self, paso):
        juego = self.juego_var.get().strip()
        if not juego or not os.path.isdir(juego):
            messagebox.showwarning(self.T("ext_need_folder"),
                                   self.T("ext_need_folder_text"))
            return
        self.btn_todo.state(["disabled"])
        self.estado.set(self.T("ext_working"))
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
            self.escribir("\n✔ " + self.T("ext_finished"))
            self.estado.set(self.T("ext_done"))
            self._guardar_registro()
        except Exception:
            self.escribir("\n✘ " + self.T("ext_error_log") + "\n" + traceback.format_exc())
            self.estado.set(self.T("ext_error"))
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
        self.escribir("• " + self.T("ext_log_texts"))
        import dump_textlabels
        self._capturar(dump_textlabels.main, juego)

    def paso_retratos(self, juego):
        self.escribir("• " + self.T("ext_log_faces"))
        import extract_portraits
        n = self._capturar(extract_portraits.main, juego)
        if n:
            self.escribir("  ✔ " + self.T("ext_faces_ok", n=n))
        else:
            self.escribir("  ✘ " + self.T("ext_faces_none"))

    def paso_nombres(self):
        self.escribir("• " + self.T("ext_log_names"))
        import gen_itemnames
        import gen_skillnames
        import gen_classnames
        import gen_itemstats
        for mod in (gen_itemnames, gen_skillnames, gen_classnames, gen_itemstats):
            self._capturar(mod.main)

    def paso_equipo(self):
        self.escribir("• " + self.T("ext_log_equip"))
        import eo1_editor as E
        E.load_data(AQUI)
        import gen_classequip
        self._capturar(gen_classequip.main)

    def paso_arbol(self):
        self.escribir("• " + self.T("ext_log_tree"))
        for cls, (pagina, archivo) in WIKI.items():
            if os.path.exists(archivo):
                self.escribir("  " + self.T("ext_log_exists", archivo=archivo))
                continue
            url = "https://r.jina.ai/https://etrianodyssey.wiki/wiki/" + pagina
            peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(peticion, timeout=60) as r:
                texto = r.read().decode("utf-8", "replace")
            io.open(archivo, "w", encoding="utf-8", newline="\n").write(texto)
            self.escribir("  " + self.T("ext_log_downloaded", archivo=archivo))
        self.escribir("• " + self.T("ext_log_tree_gen"))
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
