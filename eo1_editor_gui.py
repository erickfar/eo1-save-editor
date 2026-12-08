#!/usr/bin/env python3
"""EO1 HD Save Editor - interfaz gráfica (Tkinter)."""
import os, sys, glob, struct, datetime, shutil, traceback, json
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

# importar el núcleo (cifrado + offsets)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eo1_editor as E
import i18n

LANG = i18n.DEFAULT
LANG_NAMES = {c: n for c, n in i18n.available()}
CODE_BY_NAME = {n: c for c, n in i18n.available()}


def T(key, **kw):
    s = i18n.get(LANG, key)
    return s.format(**kw) if kw else s


APP_TITLE = i18n.get(i18n.DEFAULT, "app_title")
BG = "#1e1f24"
FG = "#e6e6e6"
ACCENT = "#c8a24a"


def save_dirs():
    base = os.path.join(os.environ.get("APPDATA", ""), "SEGA", "EOHD", "Steam")
    return glob.glob(os.path.join(base, "*", "EOHD_game*.bin"))


class Editor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1000x650")
        self.minsize(860, 560)
        self.configure(bg=BG)
        self.plain = None
        self.path = None
        self.dirty = False
        self.base_dir = (os.path.dirname(sys.executable) if getattr(sys, "frozen", False)
                         else os.path.dirname(os.path.abspath(__file__)))
        global LANG
        LANG = i18n.load_lang(self.base_dir)
        E.load_data(self.base_dir)
        E.set_names_lang(LANG)
        self.title(i18n.get(LANG, "app_title"))
        self.pmap = self._load_map()
        self._thumb_refs = []
        self._build_style()
        self._build_ui()
        self._fit(self, 1020, 680)
        self.after(400, self._check_data)

    # ---------------------------------------------------------------- datos
    def _estado_datos(self):
        """Devuelve (faltan, encontrados) con las claves: items, skills, faces."""
        faltan, hay = [], []
        (faltan if not getattr(E, "NAMES", None) else hay).append("items")
        (faltan if not getattr(E, "SKILL_NAMES", None) else hay).append("skills")
        carpeta = os.path.join(self.base_dir, "portraits")
        tiene = (os.path.isdir(carpeta)
                 and any(n.lower().endswith(".png") for n in os.listdir(carpeta)))
        (hay if tiene else faltan).append("faces")
        return faltan, hay

    def _datos_faltan(self):
        return self._estado_datos()[0]

    def _nombre_dato(self, clave):
        return T({"items": "data_items", "skills": "data_skills",
                  "faces": "data_faces"}[clave])

    def _ruta_extractor(self):
        for candidato in (os.path.join(self.base_dir, "EO1HD_Extractor.exe"),
                          os.path.join(self.base_dir, "EO1HD_Extractor",
                                       "EO1HD_Extractor.exe"),
                          os.path.join(os.path.dirname(self.base_dir),
                                       "EO1HD_Extractor.exe")):
            if os.path.exists(candidato):
                return candidato
        return ""

    def _check_data(self):
        """Avisa solo si falta lo importante; los retratos son opcionales."""
        faltan, hay = self._estado_datos()
        if not faltan:
            self.var_status.set(T("data_ok_status",
                                  n=len(getattr(E, "NAMES", {}) or {})))
            return
        if i18n.load_setting(self.base_dir, "data_ok", False):
            return
        importantes = [c for c in faltan if c in ("items", "skills")]
        if not importantes:
            # solo faltan los retratos: no molestar con una ventana
            self.var_status.set(T("data_no_faces"))
            return
        self._dialogo_datos(faltan, hay)

    def _tras_extraer(self):
        """El extractor termino: recarga los datos y refresca la interfaz."""
        E.load_data(self.base_dir)
        self.refresh()
        self.var_status.set(T("data_reloaded"))

    def _dialogo_datos(self, faltan=("items", "skills", "faces"), hay=()):
        dlg = tk.Toplevel(self)
        dlg.title(T("data_title"))
        dlg.configure(bg=BG)
        dlg.transient(self)
        dlg.resizable(False, False)

        marco = ttk.Frame(dlg, padding=16)
        marco.pack(fill="both", expand=True)
        ttk.Label(marco, text=T("data_title"), style="Title.TLabel").pack(anchor="w")

        detalle = ", ".join(self._nombre_dato(c) for c in faltan)
        texto = T("data_text") + "\n\n" + T("data_missing_list", lista=detalle)
        if hay:
            texto += "\n" + T("data_found_list",
                              lista=", ".join(self._nombre_dato(c) for c in hay))
        ttk.Label(marco, text=texto, style="Hint.TLabel",
                  justify="left", wraplength=460).pack(anchor="w", pady=(8, 14))

        botones = ttk.Frame(marco)
        botones.pack(fill="x")
        ruta = self._ruta_extractor()

        def abrir():
            try:
                import subprocess
                import threading
                dlg.destroy()
                proceso = subprocess.Popen([ruta], cwd=os.path.dirname(ruta))
                self.var_status.set(T("data_running"))

                def esperar():
                    proceso.wait()
                    E.load_data(self.base_dir)
                    self.after(0, self._tras_extraer)

                threading.Thread(target=esperar, daemon=True).start()
            except Exception as exc:
                messagebox.showerror(T("data_title"), str(exc), parent=dlg)
            dlg.destroy()

        def carpeta():
            try:
                os.startfile(self.base_dir)
            except Exception:
                pass

        def recargar():
            E.load_data(self.base_dir)
            quedan, _ = self._estado_datos()
            if quedan:
                messagebox.showinfo(
                    T("data_title"),
                    T("data_still_missing",
                      lista=", ".join(self._nombre_dato(c) for c in quedan)),
                    parent=dlg)
            else:
                self.refresh()
                self.var_status.set(T("data_reloaded"))
                dlg.destroy()

        ttk.Button(botones, text=T("data_open_folder"), command=carpeta).pack(side="left")
        ttk.Button(botones, text=T("data_reload"), command=recargar).pack(side="left",
                                                                          padx=(6, 0))
        b = ttk.Button(botones, text=T("data_run"), command=abrir)
        b.pack(side="right")
        if not ruta:
            b.state(["disabled"])
        ttk.Button(botones, text=T("data_skip"),
                   command=lambda: (i18n.save_setting(self.base_dir, "data_ok", True),
                                   dlg.destroy())).pack(side="right", padx=(0, 6))

        dlg.update_idletasks()
        x = self.winfo_rootx() + (self.winfo_width() - dlg.winfo_width()) // 2
        y = self.winfo_rooty() + 80
        dlg.geometry(f"+{max(0, x)}+{max(0, y)}")
        dlg.grab_set()

    # ---------------------------------------------------------------- equipo
    def _build_equip_panel(self, parent):
        box = ttk.LabelFrame(parent, text=T("eq_title"), padding=8)
        box.pack(side="bottom", fill="x", padx=12, pady=(2, 4))
        grid = ttk.Frame(box)
        grid.pack(fill="x")

        self.eq_combos = []
        self.eq_choices = []
        etiquetas = [T("eq_weapon")] + [T("eq_armor", n=n) for n in (1, 2, 3)]
        for n, et in enumerate(etiquetas):
            fila, col = divmod(n, 2)
            ttk.Label(grid, text=et, width=12).grid(
                row=fila, column=col * 2, sticky="e",
                padx=(0 if col == 0 else 12, 3), pady=2)
            # ancho suficiente para "Nombre (DEF+5 VIT+2 AGI-1)"
            cb = ttk.Combobox(grid, state="readonly", width=42)
            cb.grid(row=fila, column=col * 2 + 1, sticky="w", pady=2)
            cb.bind("<<ComboboxSelected>>", lambda e: self._eq_preview())
            self.eq_combos.append(cb)
            self.eq_choices.append({})

        pie = ttk.Frame(box)
        pie.pack(fill="x", pady=(6, 0))
        ttk.Button(pie, text=T("eq_optimal"), command=self._eq_optimal).pack(side="right")
        ttk.Button(pie, text=T("eq_apply"), command=self._eq_apply).pack(
            side="right", padx=(0, 6))
        self.eq_changed = tk.StringVar(value=T("eq_pick_char"))
        ttk.Label(pie, textvariable=self.eq_changed, style="Hint.TLabel",
                  wraplength=690).pack(side="left")

    def _eq_etiqueta(self, item_id):
        """Texto del desplegable: nombre y bonus del objeto."""
        if not item_id:
            return T("eq_none")
        nom = E.item_name(item_id) or f"#{item_id}"
        st = E.item_stats(item_id)
        if st:
            extra = " ".join(f"{k}{v:+d}" for k, v in st.items())
            return f"{nom}  ({extra})"
        return nom

    def _eq_refresh(self):
        i = self._skill_index()
        self.eq_choices = [{}, {}, {}, {}]
        if self.plain is None or i is None:
            for cb in self.eq_combos:
                cb["values"] = []
                cb.set("")
            self.eq_changed.set(T("eq_pick_char"))
            return
        actual = E.equip_get(self.plain, i)
        bolsa = E.bag_get(self.plain)
        cls = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_CLASS))
        for slot in range(E.EQUIP_SLOTS):
            quiero = "weapon" if slot == 0 else "armor"
            opciones = {T("eq_none"): 0}
            ids = [actual[slot]] if actual[slot] else []
            ids += [b for b in bolsa
                    if b and E.item_kind(b) == quiero and E.class_can_equip(cls, b)]
            vistos = set()
            for item in ids:
                if item in vistos:
                    continue
                vistos.add(item)
                et = self._eq_etiqueta(item)
                if et in opciones:
                    et = f"{et}  #{item}"
                opciones[et] = item
            self.eq_choices[slot] = opciones
            self.eq_combos[slot]["values"] = list(opciones)
            et_actual = self._eq_etiqueta(actual[slot])
            if et_actual not in opciones:
                opciones[et_actual] = actual[slot]
                self.eq_combos[slot]["values"] = list(opciones)
            self.eq_combos[slot].set(et_actual)
        self._eq_preview()

    def _eq_seleccion(self):
        """IDs elegidos en los desplegables."""
        elegidos = []
        for slot, cb in enumerate(self.eq_combos):
            elegidos.append(self.eq_choices[slot].get(cb.get(), 0))
        return elegidos

    def _eq_totales(self, ids):
        """Suma los bonus de una lista de objetos (claves del idioma actual)."""
        total = {}
        for it in ids:
            for k, v in E.item_stats(it).items():
                total[k] = total.get(k, 0) + v
        return total

    @staticmethod
    def _eq_fmt(total):
        return "  ".join(f"{k} {v:+d}" for k, v in total.items()) or "—"

    def _eq_score(self, item_id):
        """Puntuacion para el equipo optimo (ataque, defensa y bonus)."""
        st = E.item_stats_en(item_id)
        puntos = st.get("ATK", 0) * 2 + st.get("DEF", 0) * 2
        for k, v in st.items():
            if k not in ("ATK", "DEF"):
                puntos += v * 3
        return puntos

    def _eq_optimal(self):
        """Elige, para cada ranura, el mejor objeto disponible en el inventario."""
        i = self._skill_index()
        if self.plain is None or i is None:
            return
        cls = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_CLASS))
        actual = E.equip_get(self.plain, i)
        bolsa = E.bag_get(self.plain)
        usados = set()
        for slot in range(E.EQUIP_SLOTS):
            quiero = "weapon" if slot == 0 else "armor"
            candidatos = [actual[slot]] if actual[slot] else []
            candidatos += [b for b in bolsa
                           if b and E.item_kind(b) == quiero and E.class_can_equip(cls, b)]
            # no repetir el mismo objeto en dos ranuras
            candidatos = [c for c in candidatos if c not in usados] or candidatos
            if not candidatos:
                continue
            mejor = max(candidatos, key=self._eq_score)
            usados.add(mejor)
            et = self._eq_etiqueta(mejor)
            if et in self.eq_choices[slot]:
                self.eq_combos[slot].set(et)
        self._eq_preview()

    def _eq_preview(self):
        i = self._skill_index()
        if self.plain is None or i is None:
            return
        actual = E.equip_get(self.plain, i)
        nuevo = self._eq_seleccion()
        cambios = [(v, n) for v, n in zip(actual, nuevo) if v != n]

        antes = self._eq_totales(actual)
        despues = self._eq_totales(nuevo)
        lineas = [f"{T('eq_current')}: {self._eq_fmt(antes)}"]
        if cambios:
            partes = []
            for viejo, nuevo_id in cambios:
                nom_v = E.item_name(viejo) or T("eq_none")
                nom_n = E.item_name(nuevo_id) or T("eq_none")
                partes.append(f"{nom_v} → {nom_n}")
            deltas = []
            for k in dict.fromkeys(list(antes) + list(despues)):
                a, d = antes.get(k, 0), despues.get(k, 0)
                if a != d:
                    deltas.append(f"{k} {a} → {d} ({d - a:+d})")
            lineas.append(f"{T('eq_new')}: {self._eq_fmt(despues)}")
            lineas.append(f"{T('eq_change')}: " + "  ·  ".join(partes))
            if deltas:
                lineas.append("  ·  ".join(deltas))
        else:
            lineas.append(T("eq_hint"))
        self.eq_changed.set("     |     ".join(lineas))

    def _eq_apply(self):
        i = self._skill_index()
        if self.plain is None or i is None:
            return
        p = self.plain
        actual = E.equip_get(p, i)
        nuevo = self._eq_seleccion()
        cambios = [(v, n) for v, n in zip(actual, nuevo) if v != n]
        if not cambios:
            self.eq_changed.set(T("eq_applied"))
            return
        bolsa = E.bag_get(p)
        # el objeto nuevo tiene que estar en la bolsa (nunca se toma de lo que
        # lleva otro personaje): se comprueba cuantas copias hay de cada uno
        from collections import Counter
        necesita = Counter(n for _v, n in cambios if n)
        disponible = Counter(b for b in bolsa if b)
        for item, cuantos in necesita.items():
            if disponible[item] < cuantos:
                self.eq_changed.set(T("eq_not_in_bag", item=E.item_name(item) or item))
                return
        libres = sum(1 for b in bolsa if not b)
        sueltos = sum(1 for v, n in cambios if v and not n)
        if sueltos > libres:
            self.eq_changed.set(T("eq_bag_full"))
            return
        for slot, (viejo, nuevo_id) in enumerate(zip(actual, nuevo)):
            if viejo == nuevo_id:
                continue
            if nuevo_id:
                # el objeto sale del inventario y el antiguo vuelve a su hueco
                for s, b in enumerate(bolsa):
                    if b == nuevo_id:
                        E.bag_set(p, s, viejo)
                        bolsa[s] = viejo
                        break
            elif viejo:
                for s, b in enumerate(bolsa):
                    if not b:
                        E.bag_set(p, s, viejo)
                        bolsa[s] = viejo
                        break
            E.equip_set(p, i, slot, nuevo_id)
        deltas = E.apply_equip_stats(p, i, cambios)
        self.dirty = True
        self._update_preview(i)
        self._eq_refresh()
        self.refresh()
        extra = ""
        if deltas:
            extra = "  " + " ".join(f"{k}{v:+d}" for k, v in deltas.items())
        mensaje = T("eq_applied") + extra
        # se fija despues de refrescar, para que no lo pise la pista del panel
        self.after(10, lambda: self.eq_changed.set(mensaje))


    def _map_file(self):
        return os.path.join(self.base_dir, "portrait_map.json")

    def _load_map(self):
        try:
            with open(self._map_file(), encoding="utf-8-sig") as f:
                return json.load(f)
        except Exception:
            return {}

    def _save_map(self):
        try:
            with open(self._map_file(), "w", encoding="utf-8") as f:
                json.dump(self.pmap, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

    def _portrait_file(self, pid):
        return os.path.join(self.base_dir, "portraits", pid + ".png")

    # ---------------------------------------------------------------- estilos
    def _build_style(self):
        st = ttk.Style(self)
        try:
            st.theme_use("clam")
        except tk.TclError:
            pass
        st.configure(".", background=BG, foreground=FG, fieldbackground="#2b2d33")
        st.configure("TFrame", background=BG)
        st.configure("TLabel", background=BG, foreground=FG)
        st.configure("Title.TLabel", font=("Segoe UI", 15, "bold"), foreground=ACCENT)
        st.configure("Hint.TLabel", foreground="#9aa0aa", font=("Segoe UI", 9))
        st.configure("TButton", padding=6, font=("Segoe UI", 9))
        st.configure("Accent.TButton", padding=6, font=("Segoe UI", 9, "bold"))
        st.configure("Treeview", background="#24262c", fieldbackground="#24262c",
                     foreground=FG, rowheight=24, borderwidth=0)
        st.configure("Treeview.Heading", background="#33363e", foreground=ACCENT,
                     font=("Segoe UI", 9, "bold"))
        st.map("Treeview", background=[("selected", "#3d4450")])
        st.configure("TCombobox", fieldbackground="#2b2d33", background="#33363e",
                     foreground=FG, arrowcolor=FG)
        st.map("TCombobox",
               fieldbackground=[("readonly", "#2b2d33")],
               foreground=[("readonly", FG)],
               background=[("readonly", "#33363e")],
               selectbackground=[("readonly", "#2b2d33")],
               selectforeground=[("readonly", FG)])

    # ---------------------------------------------------------------- layout
    def _build_ui(self):
        top = ttk.Frame(self, padding=(12, 10, 12, 4))
        top.pack(fill="x")
        head = ttk.Frame(top)
        head.pack(fill="x")
        ttk.Label(head, text=T("app_header"), style="Title.TLabel").pack(side="left")
        self.lang_box = ttk.Combobox(head, state="readonly", width=12,
                                     values=[n for _, n in i18n.available()])
        self.lang_box.set(LANG_NAMES.get(LANG, LANG))
        self.lang_box.pack(side="right")
        self.lang_box.bind("<<ComboboxSelected>>", self._on_lang)
        ttk.Label(head, text=T("language")).pack(side="right", padx=(0, 6))

        row = ttk.Frame(self, padding=(12, 4))
        row.pack(fill="x")
        ttk.Label(row, text=T("file")).pack(side="left")
        self.var_path = tk.StringVar()
        ent = ttk.Entry(row, textvariable=self.var_path)
        ent.pack(side="left", fill="x", expand=True, padx=6)
        ttk.Button(row, text=T("open"), command=self.open_dialog).pack(side="left")
        ttk.Button(row, text=T("detect"), command=self._autodetect).pack(side="left", padx=(6, 0))

        info = ttk.Frame(self, padding=(12, 2))
        info.pack(fill="x")
        self.var_info = tk.StringVar(value=T("start_hint"))
        ttk.Label(info, textvariable=self.var_info, style="Hint.TLabel").pack(side="left")

        # oro y gremio
        gold = ttk.Frame(self, padding=(12, 6))
        gold.pack(fill="x")
        ttk.Label(gold, text=T("gold")).pack(side="left")
        self.var_gold = tk.StringVar()
        ttk.Entry(gold, textvariable=self.var_gold, width=12).pack(side="left", padx=6)
        ttk.Button(gold, text=T("apply_gold"), command=self.apply_gold).pack(side="left")
        ttk.Label(gold, text=T("guild")).pack(side="left", padx=(24, 4))
        self.var_guild = tk.StringVar()
        ttk.Entry(gold, textvariable=self.var_guild, width=20).pack(side="left", padx=(0, 6))
        ttk.Button(gold, text=T("apply_guild"), command=self.apply_guild).pack(side="left")

        # ---------------------------------------------------------- pestañas
        self.nb = ttk.Notebook(self)
        tab_chars = ttk.Frame(self.nb)
        tab_skills = ttk.Frame(self.nb)
        self.nb.add(tab_chars, text=T("tab_chars"))
        self.nb.add(tab_skills, text=T("tab_skills"))

        # ---- pestaña 1: personajes ----
        mid = ttk.Frame(tab_chars)
        mid.pack(fill="both", expand=True)

        # tabla
        table = ttk.Frame(mid, padding=(12, 6))
        table.pack(side="left", fill="both", expand=True)
        cols = ("idx", "name", "cl", "lvl", "hp", "tp", "str", "vit", "agi", "luc", "tec")
        heads = (T("col_num"), T("col_name"), T("col_class"), T("col_level"),
                 T("col_hp"), T("col_tp"), "STR", "VIT", "AGI", "LUC", "TEC")
        widths = (30, 104, 30, 46, 44, 44, 42, 42, 42, 42, 42)
        self.tree = ttk.Treeview(table, columns=cols, show="headings", selectmode="browse")
        for c, h, w in zip(cols, heads, widths):
            self.tree.heading(c, text=h)
            self.tree.column(c, width=w, minwidth=w, stretch=False, anchor="center")
        self.tree.column("name", anchor="w")
        vsb = ttk.Scrollbar(table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self._build_preview(mid)

        # ---- equipo (debajo del formulario) ----
        self._build_equip_panel(tab_chars)

        # formulario
        form = ttk.LabelFrame(tab_chars, text=T("form_title"), padding=10)
        form.pack(side="bottom", fill="x", padx=12, pady=(4, 6))
        self.fields = {}
        specs = [(T("f_name"), "name", 12), (T("f_level"), "lvl", 6), (T("f_exp"), "exp", 10),
                 (T("f_hp"), "hp", 6), (T("f_hpmax"), "hpmax", 6), (T("f_tp"), "tp", 6),
                 (T("f_tpmax"), "tpmax", 6), ("STR", "str", 6), ("VIT", "vit", 6),
                 ("AGI", "agi", 6), ("LUC", "luc", 6), ("TEC", "tec", 6), (T("f_sp"), "sp", 4)]
        for i, (label, key, w) in enumerate(specs):
            r, c = divmod(i, 6)
            ttk.Label(form, text=label).grid(row=r, column=c*2, sticky="e", padx=(0 if c == 0 else 12, 3), pady=3)
            v = tk.StringVar()
            ttk.Entry(form, textvariable=v, width=w).grid(row=r, column=c*2+1, sticky="w", pady=3)
            self.fields[key] = v
        ttk.Button(form, text=T("exp_for_level"), width=15,
                   command=self.fill_exp_for_level).grid(row=2, column=3, sticky="w", padx=(8, 0))
        self.var_recalc = tk.BooleanVar(value=True)
        ttk.Checkbutton(form, text=T("recalc"),
                        variable=self.var_recalc).grid(row=3, column=0, columnspan=6,
                                                       sticky="w", pady=(6, 0))
        ttk.Button(form, text=T("apply_char"), command=self.apply_char).grid(row=0, column=12, rowspan=3, padx=(18, 0))

        # ---- pestaña 2: habilidades ----
        self._build_skill_tab(tab_skills)

        # barra inferior
        bottom = ttk.Frame(self, padding=(12, 4, 12, 10))
        bottom.pack(fill="x")
        ttk.Button(bottom, text=T("save"), style="Accent.TButton",
                   command=self.save_file).pack(side="left")
        ttk.Button(bottom, text=T("reload"), command=self.reload).pack(side="left", padx=6)
        ttk.Button(bottom, text=T("bag_btn"), command=self.open_bag).pack(side="left", padx=6)
        self.var_status = tk.StringVar(value="")
        ttk.Label(bottom, textvariable=self.var_status).pack(side="right")

        # orden definitivo: barra inferior abajo, cuaderno de pestañas con el resto
        bottom.pack_forget()
        self.nb.pack_forget()
        bottom.pack(side="bottom", fill="x")
        self.nb.pack(fill="both", expand=True, padx=6, pady=(2, 0))

    # ---------------------------------------------------------------- habilidades
    def _build_skill_tab(self, parent):
        head = ttk.Frame(parent, padding=(12, 8, 12, 0))
        head.pack(fill="x")
        row1 = ttk.Frame(head)
        row1.pack(fill="x")
        self.sk_title = tk.StringVar(value=T("select_char"))
        ttk.Label(row1, textvariable=self.sk_title, style="Title.TLabel").pack(side="left")
        self.sk_combo = ttk.Combobox(row1, state="readonly", width=30)
        self.sk_combo.pack(side="right")
        self.sk_combo.bind("<<ComboboxSelected>>", self._skill_pick_char)
        ttk.Label(row1, text=T("sk_char")).pack(side="right", padx=(0, 6))
        self.sk_points = tk.StringVar(value="")
        ttk.Label(head, textvariable=self.sk_points, style="Hint.TLabel").pack(anchor="w")

        body = ttk.Frame(parent, padding=(12, 4))
        body.pack(fill="both", expand=True)
        self.sk_canvas = tk.Canvas(body, bg="#15171b", highlightthickness=0)
        vsb = ttk.Scrollbar(body, orient="vertical", command=self.sk_canvas.yview)
        hsb = ttk.Scrollbar(body, orient="horizontal", command=self.sk_canvas.xview)
        self.sk_canvas.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        self.sk_canvas.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        body.rowconfigure(0, weight=1)
        body.columnconfigure(0, weight=1)
        self.sk_canvas.bind_all("<MouseWheel>", self._skill_wheel)
        self.sk_canvas.bind("<ButtonPress-1>", lambda e: self.sk_canvas.scan_mark(e.x, e.y))
        self.sk_canvas.bind("<B1-Motion>", lambda e: self.sk_canvas.scan_dragto(e.x, e.y, gain=1))
        self._sk_sel = None

        foot = ttk.Frame(parent, padding=(12, 4, 12, 8))
        foot.pack(fill="x")
        ttk.Button(foot, text=T("sk_reset"), command=self._skill_reset).pack(side="right")
        ttk.Button(foot, text="+ 1", width=5,
                   command=lambda: self._skill_delta(self._sk_sel, 1)).pack(side="right", padx=(4, 0))
        ttk.Button(foot, text="− 1", width=5,
                   command=lambda: self._skill_delta(self._sk_sel, -1)).pack(side="right", padx=(10, 0))
        ttk.Button(foot, text="0", width=3,
                   command=lambda: self._skill_zero(self._sk_sel)).pack(side="right", padx=(4, 0))
        self.sk_sel_name = tk.StringVar(value=T("sk_pick"))
        ttk.Label(foot, textvariable=self.sk_sel_name, style="Hint.TLabel").pack(side="left")
        self.sk_status = tk.StringVar(value="")
        ttk.Label(foot, textvariable=self.sk_status, style="Hint.TLabel").pack(side="left", padx=(16, 0))
        self.sk_req = tk.StringVar(value="")
        ttk.Label(parent, textvariable=self.sk_req, style="Hint.TLabel",
                  wraplength=780).pack(anchor="w", padx=14)
        ttk.Label(parent, text=T("sk_hint"), style="Hint.TLabel",
                  wraplength=760).pack(anchor="w", padx=14, pady=(0, 8))

    def _skill_wheel(self, ev):
        try:
            if self.nb.index(self.nb.select()) != 1:
                return
            if ev.state & 0x1:      # Shift -> horizontal
                self.sk_canvas.xview_scroll(int(-ev.delta / 120), "units")
            else:
                self.sk_canvas.yview_scroll(int(-ev.delta / 120), "units")
        except Exception:
            pass

    def _skill_index(self):
        sel = self.tree.selection()
        return int(sel[0]) if sel else None

    def _skill_pick_char(self, _evt=None):
        """Selecciona en la tabla principal el personaje elegido en el desplegable."""
        i = getattr(self, "_sk_choices", {}).get(self.sk_combo.get())
        if i is None:
            return
        try:
            self.tree.selection_set(str(i))
            self.tree.see(str(i))
        except Exception:
            pass
        self.on_select()

    def _skills_refresh(self):
        if not hasattr(self, "sk_canvas") or not self.sk_canvas.winfo_exists():
            return
        i = self._skill_index()
        p = self.plain
        # rellenar el desplegable de personajes
        self._sk_choices = {}
        if p is not None:
            opciones = []
            for k in range(E.CHAR_COUNT):
                if not E.is_char(p, k):
                    continue
                lbl = f"{E.char_name(p, k)}  (Nv {E.get_u32(p, E.ch(p, k, E.OFF_LEVEL))})"
                opciones.append(lbl)
                self._sk_choices[lbl] = k
            try:
                self.sk_combo["values"] = opciones
                for lbl, k in self._sk_choices.items():
                    if k == i:
                        self.sk_combo.set(lbl)
                        break
            except Exception:
                pass
        if p is None or i is None:
            self.sk_title.set(T("select_char"))
            self.sk_points.set("")
            self.sk_canvas.delete("all")
            return
        name = E.char_name(p, i)
        lv = E.get_u32(p, E.ch(p, i, E.OFF_LEVEL))
        cls = E.get_u32(p, E.ch(p, i, E.OFF_CLASS))
        fam = E.class_name(cls) or (self.CLASS_FAMILY[cls] if 0 <= cls < len(self.CLASS_FAMILY) else str(cls))
        self.sk_title.set(f"{name}  ·  {fam}  ·  {T('f_level')} {lv}")
        self._draw_tree(i, cls, lv)

    # ---------------------------------------------------------------- arbol
    def _tree_positions(self, cls):
        """Calcula (columna, fila) agrupando cada rama bajo su habilidad padre."""
        reqs = [E.skill_reqs(cls, k) for k in range(E.SKILL_COUNT)]
        depth = {}

        def dep(k, pila=()):
            if k in depth:
                return depth[k]
            if k in pila:
                return 0
            r = reqs[k]
            depth[k] = 0 if not r else 1 + max(dep(p, pila + (k,)) for p, _ in r)
            return depth[k]

        for k in range(E.SKILL_COUNT):
            dep(k)
        cols = {}
        for k in range(E.SKILL_COUNT):
            cols.setdefault(depth[k], []).append(k)

        pos = {}
        ocupadas = {}
        filas_raiz = {}

        def hueco(col, desde):
            """Primera fila libre de la columna."""
            y = desde
            while (col, y) in ocupadas:
                y += 1
            return y

        # columna 0: habilidades sin requisitos
        for k in sorted(cols.get(0, [])):
            y = hueco(0, len([1 for (c, _) in ocupadas if c == 0]))
            pos[k] = (0, y)
            ocupadas[(0, y)] = k
            filas_raiz[y] = k

        # resto de columnas: agrupadas por su primer requisito
        for col in range(1, max(cols) + 1 if cols else 1):
            nodos = cols.get(col, [])
            grupos = {}
            for k in nodos:
                prim = reqs[k][0][0] if reqs[k] else None
                grupos.setdefault(prim, []).append(k)
            for prim in sorted(grupos, key=lambda p: pos.get(p, (0, 10 ** 6))[1]):
                base = pos[prim][1] if prim in pos else 0
                for k in sorted(grupos[prim]):
                    y = hueco(col, base)
                    pos[k] = (col, y)
                    ocupadas[(col, y)] = k
                    base = y + 1
        return pos, reqs

    def _draw_tree(self, i, cls, lv):
        c = self.sk_canvas
        c.delete("all")
        self._sk_boxes = {}
        niveles = E.skills_get(self.plain, i)
        ganado = E.skill_points_earned(lv)
        gastado = sum(niveles)
        libres = max(0, ganado - gastado)
        self.sk_points.set(T("sk_points", spent=gastado, free=libres, earned=ganado))

        pos, reqs = self._tree_positions(cls)
        W, H, GX, GY = 262, 38, 150, 16

        def xy(col, fila):
            """Las columnas hijas van media fila mas abajo: nunca coinciden en linea."""
            dy = (H // 2 + 6) if col > 0 else 0
            return 20 + col * (W + GX), 20 + fila * (H + GY) + dy

        # conexiones: un corchete por padre (espina vertical + ramas a sus hijos)
        aristas = []
        hijos = {}
        for k in range(E.SKILL_COUNT):
            for idx, (p, nvl) in enumerate(reqs[k]):
                if p in pos and k in pos:
                    hijos.setdefault(p, []).append((k, nvl, idx))
        for p, lista in hijos.items():
            cx, cy = pos[p]
            x1, y1 = xy(cx, cy)
            x1 += W
            y1 += H // 2
            xb = x1 + 10 + (cy % 5) * 18
            ramas = []
            for k, nvl, idx in lista:
                kx, ky = pos[k]
                _, y2 = xy(kx, ky)
                ramas.append((k, nvl, idx, y2 + H // 2))
            ys = [y1] + [r[3] for r in ramas]
            c.create_line(x1, y1, xb, y1, fill="#55606e", width=2)
            if len(ys) > 2 or min(ys) != max(ys):
                c.create_line(xb, min(ys), xb, max(ys), fill="#55606e", width=2)
            for k, nvl, idx, y2 in ramas:
                kx = pos[k][0]
                x2, _ = xy(kx, 0)
                c.create_line(xb, y2, x2, y2, fill="#55606e", width=2,
                              arrow="last", arrowshape=(9, 11, 4))
                c.create_text(x2 - 7, y2 - 10 - idx * 11, anchor="e",
                              text=f"{T('sk_lv')}{nvl}",
                              fill=ACCENT, font=("Segoe UI", 8, "bold"))
                aristas.append((k, x1, y1, xb, y2, x2, nvl))

        # nodos
        for k in range(E.SKILL_COUNT):
            if k not in pos:
                continue
            col, fila = pos[k]
            x, y = xy(col, fila)
            nom, _desc = E.skill_info(cls, k)
            falta = [r for r in reqs[k] if niveles[r[0]] < r[1]]
            bloqueada = bool(falta) and niveles[k] == 0
            sel = (k == self._sk_sel)
            relleno = "#232a33" if bloqueada else "#2f3b4a"
            borde = ACCENT if sel else ("#39424d" if bloqueada else "#4a5563")
            tag = f"n{k}"
            c.create_rectangle(x, y, x + W, y + H, fill=relleno, outline=borde,
                               width=2 if sel else 1, tags=("nodo", tag))
            c.create_text(x + 9, y + H // 2, anchor="w",
                          text=("🔒 " if bloqueada else "") + nom,
                          fill="#8d939c" if bloqueada else FG,
                          font=("Segoe UI", 9, "bold" if niveles[k] else "normal"),
                          tags=("nodo", tag))
            c.create_text(x + W - 52, y + H // 2, anchor="e", text=f"{niveles[k]}/10",
                          fill=ACCENT if niveles[k] else "#8d939c",
                          font=("Segoe UI", 9, "bold"), tags=("nodo", tag))

            # botones − y + dentro del propio nodo
            by = y + (H - 18) // 2
            for signo, bx0, accion, activo in (
                    ("−", x + W - 48, -1, niveles[k] > 0),
                    ("+", x + W - 24, 1, not bloqueada and niveles[k] < 10)):
                bt = f"{tag}{'m' if accion < 0 else 'p'}"
                c.create_rectangle(bx0, by, bx0 + 18, by + 18,
                                   fill="#3c4655" if activo else "#2a313a",
                                   outline="#4f5a6a" if activo else "#333a44",
                                   tags=("nodo", bt))
                c.create_text(bx0 + 9, by + 9, text=signo,
                              fill=FG if activo else "#616873",
                              font=("Segoe UI", 10, "bold"), tags=("nodo", bt))
                c.tag_bind(bt, "<ButtonPress-1>",
                           lambda e, k=k, d=accion: self._skill_delta(k, d))
            c.tag_bind(tag, "<ButtonPress-1>", lambda e, k=k: self._skill_select(k))
            self._sk_boxes[k] = (x, y, W, H)

        # resaltado encima de todo: recorrido completo padre -> espina -> hijo
        if self._sk_sel is not None:
            for (k, x1, y1, xb, y2, x2, nvl) in aristas:
                if k != self._sk_sel:
                    continue
                c.create_line(x1, y1, xb, y1, xb, y2, x2, y2, fill=ACCENT, width=3,
                              arrow="last", arrowshape=(10, 12, 5), capstyle="round")
        c.configure(scrollregion=c.bbox("all"))

    def _skill_select(self, k):
        self._sk_sel = k
        self.sk_status.set("")
        i = self._skill_index()
        if i is None or self.plain is None:
            return
        cls = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_CLASS))
        lv = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_LEVEL))
        niveles = E.skills_get(self.plain, i)
        nom, desc = E.skill_info(cls, k)
        self.sk_sel_name.set(f"{nom} — {desc}")
        reqs = E.skill_reqs(cls, k)
        if reqs:
            partes = []
            for (p, nvl) in reqs:
                pnom = E.skill_info(cls, p)[0]
                act = niveles[p]
                marca = "✔" if act >= nvl else "✘"
                partes.append(f"{pnom} {T('sk_lv')}{nvl} ({act}/{nvl}) {marca}")
            self.sk_req.set(f"{T('sk_requires')} " + "   ·   ".join(partes))
        else:
            self.sk_req.set("")
        self._draw_tree(i, cls, lv)
        self._sk_scroll_to(k)

    def _sk_scroll_to(self, k):
        """Desplaza el lienzo para dejar visible la habilidad seleccionada."""
        box = getattr(self, "_sk_boxes", {}).get(k)
        if not box:
            return
        c = self.sk_canvas
        bbox = c.bbox("all")
        if not bbox:
            return
        x, y, w, h = box
        alto = max(1, bbox[3] - bbox[1])
        ancho = max(1, bbox[2] - bbox[0])
        c.yview_moveto(max(0.0, min(1.0, (y - 40 - bbox[1]) / alto)))
        c.xview_moveto(max(0.0, min(1.0, (x - 40 - bbox[0]) / ancho)))

    def _skill_delta(self, k, delta):
        if k is None:
            self.sk_status.set(T("sk_pick"))
            return
        i = self._skill_index()
        if self.plain is None or i is None:
            return
        p = self.plain
        lv = E.get_u32(p, E.ch(p, i, E.OFF_LEVEL))
        cls = E.get_u32(p, E.ch(p, i, E.OFF_CLASS))
        niveles = E.skills_get(p, i)
        ganado = E.skill_points_earned(lv)
        libre = ganado - sum(niveles)
        nuevo = niveles[k] + delta
        if delta > 0:
            if libre <= 0:
                self.sk_status.set(T("sk_no_room"))
                return
            falta = [r for r in E.skill_reqs(cls, k) if niveles[r[0]] < r[1]]
            if falta:
                req_txt = ", ".join(E.skill_info(cls, r[0])[0] + " " + str(r[1]) for r in falta)
                self.sk_status.set(T("sk_locked", req=req_txt))
                return
            if nuevo > 10:
                self.sk_status.set(T("sk_max"))
                return
        niveles[k] = max(0, nuevo)
        E.skills_set(p, i, niveles)
        self._skill_sync(i, niveles, ganado)

    def _skill_zero(self, k):
        if k is None:
            self.sk_status.set(T("sk_pick"))
            return
        i = self._skill_index()
        if self.plain is None or i is None:
            return
        niveles = E.skills_get(self.plain, i)
        niveles[k] = 0
        E.skills_set(self.plain, i, niveles)
        lv = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_LEVEL))
        self._skill_sync(i, niveles, E.skill_points_earned(lv))

    def _skill_reset(self):
        i = self._skill_index()
        if self.plain is None or i is None:
            return
        if not messagebox.askyesno(T("tab_skills"), T("sk_reset_ask")):
            return
        niveles = [0] * E.SKILL_COUNT
        E.skills_set(self.plain, i, niveles)
        lv = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_LEVEL))
        self._skill_sync(i, niveles, E.skill_points_earned(lv))

    def _skill_sync(self, i, niveles, ganado):
        libre = max(0, ganado - sum(niveles))
        E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_SP), libre)
        self.dirty = True
        lv = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_LEVEL))
        cls = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_CLASS))
        self._draw_tree(i, cls, lv)
        self.sk_status.set(T("sk_saved"))
        if "sp" in self.fields:
            self.fields["sp"].set(str(libre))

    def _on_lang(self, _evt=None):
        """Cambia el idioma y reconstruye la interfaz."""
        global LANG
        code = CODE_BY_NAME.get(self.lang_box.get())
        if not code or code == LANG:
            return
        LANG = code
        i18n.save_lang(self.base_dir, LANG)
        E.set_names_lang(LANG)
        self.title(i18n.get(LANG, "app_title"))
        for w in self.winfo_children():
            w.destroy()
        self._build_ui()
        self._fit(self, 1020, 680)
        if self.plain is not None:
            self.refresh()
        else:
            self.var_status.set(T("status_ready"))
        try:
            self.after(150, self._refit)
        except Exception:
            pass

    # ---------------------------------------------------------------- acciones
    def _autodetect(self):
        files = sorted(save_dirs())
        if not files:
            self.var_status.set(T("no_saves"))
            return
        if len(files) == 1:
            self.load(files[0])
            return
        self._choose(files)

    def _choose(self, files):
        win = tk.Toplevel(self)
        win.title(T("choose_title"))
        win.configure(bg=BG)
        win.geometry("560x300")
        ttk.Label(win, text=T("choose_found"), style="TLabel").pack(anchor="w", padx=10, pady=8)
        lb = tk.Listbox(win, bg="#24262c", fg=FG, selectbackground="#3d4450", activestyle="none")
        lb.pack(fill="both", expand=True, padx=10)
        for f in files:
            try:
                p = E.decrypt(open(f, "rb").read())
                info = T("choose_line", file=os.path.basename(f), guild=E.guild_name(p),
                         gold=E.get_u32(p, E.OFF_GOLD))
            except Exception:
                info = os.path.basename(f) + "   " + T("unreadable")
            lb.insert("end", info)
        def ok(_=None):
            sel = lb.curselection()
            if sel:
                self.load(files[sel[0]])
                win.destroy()
        lb.bind("<Double-Button-1>", ok)
        ttk.Button(win, text=T("open2"), command=ok).pack(pady=8)
        win.transient(self)

    def open_dialog(self):
        f = filedialog.askopenfilename(title=T("open_title"),
                                       filetypes=[(T("open_filter"), "EOHD_*.bin"), (T("open_filter_all"), "*.*")])
        if f:
            self.load(f)

    def load(self, path):
        try:
            raw = open(path, "rb").read()
            self.plain = bytearray(E.decrypt(raw))
        except Exception as e:
            messagebox.showerror(T("t_error"), T("err_decrypt", e=e))
            return
        self.path = path
        self.dirty = False
        self.var_path.set(path)
        self.refresh()

    def refresh(self):
        p = self.plain
        ts = E.get_u32(p, 0)
        when = datetime.datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M")
        self.var_info.set(T("info_line", size=f"{len(p):,}".replace(",", "."),
                                    when=when, ver=f"{E.get_u32(p,8):#x}"))
        self.var_guild.set(E.guild_name(p))
        self.var_gold.set(str(E.get_u32(p, E.OFF_GOLD)))
        self.tree.delete(*self.tree.get_children())
        for i in range(E.CHAR_COUNT):
            if not E.is_char(p, i):
                continue
            st = struct.unpack_from("<5I", p, E.ch(p, i, E.OFF_STATS))
            self.tree.insert("", "end", iid=str(i), values=(
                i, E.char_name(p, i), E.get_u32(p, E.ch(p, i, E.OFF_CLASS)),
                E.get_u32(p, E.ch(p, i, E.OFF_LEVEL)),
                E.get_u32(p, E.ch(p, i, E.OFF_HP)), E.get_u32(p, E.ch(p, i, E.OFF_TP)),
                *st))
        kids = self.tree.get_children()
        if kids:
            self.tree.selection_set(kids[0])
        base = os.path.basename(self.path).lower()
        if base.endswith("game00.bin"):
            self.var_status.set(T("status_quick"))
        else:
            self.var_status.set(T("status_ready"))
        self._skills_refresh()
        self._refit()
        try:
            self.after(150, self._refit)
        except Exception:
            pass

    def _refit(self, *_):
        """Crece si el contenido (p.ej. la tabla de personajes) necesita mas sitio."""
        try:
            self.update_idletasks()
            if (self.winfo_height() < self.winfo_reqheight() + 8 or
                    self.winfo_width() < self.winfo_reqwidth() + 8):
                self._fit(self, 1020, 680)
        except Exception:
            pass

    def on_select(self, _evt=None):
        sel = self.tree.selection()
        if not sel:
            return
        i = int(sel[0])
        v = self.tree.item(sel[0], "values")
        self.fields["name"].set(v[1])
        self.fields["lvl"].set(v[3])
        self.fields["hp"].set(v[4])
        self.fields["tp"].set(v[5])
        for k, val in zip(("str", "vit", "agi", "luc", "tec"), v[6:11]):
            self.fields[k].set(val)
        o = E.ch(self.plain, i, 0)
        self.fields["hpmax"].set(E.get_u32(self.plain, o + E.OFF_HPMAX))
        self.fields["tpmax"].set(E.get_u32(self.plain, o + E.OFF_TPMAX))
        self.fields["exp"].set(E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_EXP)))
        self.fields["sp"].set(E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_SP)))
        self._update_preview(i)
        self._skills_refresh()
        self._eq_refresh()

    CLASS_COLORS = ["#4a6fa5", "#a5564a", "#4a9a6f", "#a58b4a", "#7a4aa5",
                    "#4a94a5", "#a54a8a", "#6a8a3a", "#8a6a4a", "#555f6a"]
    # Orden real deducido de los arboles de habilidad:
    # Landsknecht, Survivalist, Protector, Dark Hunter, Ronin, Medic, Alchemist,
    # Troubadour, Hexer.
    CLASS_FAMILY = ["swordman", "ranger", "paladin", "darkhunter", "bushido",
                    "medic", "alchemist", "bard", "cursemaker", "dlc", "dlc"]

    def _fit(self, win, minw, minh):
        """Ajusta la ventana a su contenido sin pasarse de la pantalla."""
        try:
            win.update()
            w = max(minw, win.winfo_reqwidth() + 16)
            h = max(minh, win.winfo_reqheight() + 16)
            sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
            w = min(w, sw - 60)
            h = min(h, sh - 100)
            x = max(0, (sw - w) // 2)
            y = max(0, (sh - h) // 2)
            win.geometry(f"{w}x{h}+{x}+{y}")
            win.minsize(min(w, 900), min(h, 620))
            win.update()
        except Exception:
            pass

    def _build_preview(self, parent):
        box = ttk.Frame(parent, padding=(0, 10, 14, 6))
        box.pack(side="right", fill="y")
        ttk.Label(box, text=T("preview"), style="Hint.TLabel").pack(anchor="w")
        self.pv = tk.Canvas(box, width=200, height=180, bg="#24262c",
                            highlightthickness=1, highlightbackground="#3d4450")
        self.pv.pack(pady=(4, 6))
        ttk.Button(box, text=T("change_portrait"), command=self.choose_portrait).pack(anchor="w", pady=(0, 6))
        self.pv_name = tk.StringVar(value="—")
        self.pv_sub = tk.StringVar(value=T("select_char"))
        self.pv_hp = tk.StringVar(value="")
        self.pv_stats = tk.StringVar(value="")
        ttk.Label(box, textvariable=self.pv_name, font=("Segoe UI", 12, "bold"),
                  foreground=ACCENT).pack(anchor="w")
        ttk.Label(box, textvariable=self.pv_sub, style="Hint.TLabel").pack(anchor="w")
        self.hp_bar = ttk.Progressbar(box, length=200, maximum=100)
        self.hp_bar.pack(anchor="w", pady=(8, 2))
        ttk.Label(box, textvariable=self.pv_hp, style="Hint.TLabel").pack(anchor="w")
        ttk.Label(box, textvariable=self.pv_stats, justify="left",
                  font=("Consolas", 9)).pack(anchor="w", pady=(10, 0))

    def _update_preview(self, idx):
        if self.plain is None or not E.is_char(self.plain, idx):
            return
        p = self.plain
        name = E.char_name(p, idx)
        lvl = E.get_u32(p, E.ch(p, idx, E.OFF_LEVEL))
        hp = E.get_u32(p, E.ch(p, idx, E.OFF_HP))
        hpm = E.get_u32(p, E.ch(p, idx, E.OFF_HPMAX)) or 1
        cls = E.get_u32(p, E.ch(p, idx, E.OFF_CLASS))
        st = struct.unpack_from("<5I", p, E.ch(p, idx, E.OFF_STATS))
        self.pv_name.set(name)
        self.pv_sub.set(T("preview_sub", lvl=lvl, cls=cls))
        self.pv_hp.set(T("preview_hp", hp=hp, hpm=hpm))
        self.hp_bar.configure(maximum=max(hpm, 1), value=min(hp, max(hpm, 1)))
        self.pv_stats.set("\n".join(f"{lab}  {v:>4}" for lab, v in
                                    zip(("STR", "VIT", "AGI", "LUC", "TEC"), st)))
        c = self.pv
        c.delete("all")
        c.create_rectangle(0, 0, 200, 245, fill="#1b1c21", outline="")
        pid = self.pmap.get(name)
        if not pid:
            face = E.get_u32(p, E.ch(p, idx, E.OFF_FACE))
            if 0 <= cls < len(self.CLASS_FAMILY) and 0 <= face <= 4:
                cand = f"i_big_{self.CLASS_FAMILY[cls]}_{face:02d}"
                if os.path.exists(self._portrait_file(cand)):
                    pid = cand
        pf = self._portrait_file(pid) if pid else None
        drawn = False
        if pf and os.path.exists(pf):
            try:
                self._img = self._miniatura(pf, 190, 220)
                c.create_image(100, 106, image=self._img)
                drawn = True
            except Exception:
                drawn = False
        if not drawn:
            self._draw_placeholder(c, name, cls, hp, hpm, lvl)
        c.create_text(100, 236, text=T("lv_short", lvl=lvl), fill=ACCENT, font=("Segoe UI", 9, "bold"))

    def _miniatura(self, ruta, ancho, alto):
        """PhotoImage escalada para caber en ancho x alto (sin deformar).

        Los retratos del juego son grandes; sin escalarlos se recortan.
        """
        try:
            from PIL import Image, ImageTk
            im = Image.open(ruta)
            im.thumbnail((ancho, alto), Image.LANCZOS)
            return ImageTk.PhotoImage(im)
        except Exception:
            img = tk.PhotoImage(file=ruta)
            w, h = max(1, img.width()), max(1, img.height())
            n = max(1, -(-w // ancho), -(-h // alto))
            if n > 1:
                img = img.subsample(n, n)
            return img

    def _draw_placeholder(self, c, name, cls, hp, hpm, lvl):
        color = self.CLASS_COLORS[cls % len(self.CLASS_COLORS)]
        c.create_oval(58, 12, 142, 96, fill=color, outline="#e6e6e6", width=2)
        c.create_text(100, 54, text=(name[:1] or "?").upper(), fill="#ffffff",
                      font=("Segoe UI", 26, "bold"))
        c.create_rectangle(40, 118, 160, 130, fill="#2b2d33", outline="")
        frac = min(hp / max(hpm, 1), 1.0)
        if frac > 0:
            c.create_rectangle(40, 118, 40 + 120 * frac, 130, fill="#5aa06a", outline="")
        c.create_text(100, 154, text=f"{hp}/{hpm}", fill="#c9ced6", font=("Segoe UI", 9))

    def choose_portrait(self):
        if self.plain is None:
            return
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo(T("t_portrait"), T("pick_char_first"))
            return
        name = E.char_name(self.plain, int(sel[0]))
        pdir = os.path.join(self.base_dir, "portraits")
        if not os.path.isdir(pdir):
            messagebox.showerror(T("t_portrait"), T("no_portraits_dir"))
            return
        files = sorted(f for f in os.listdir(pdir) if f.lower().endswith(".png"))
        win = tk.Toplevel(self)
        win.title(T("portrait_of", name=name))
        win.configure(bg=BG)
        ttk.Label(win, text=T("portrait_choose", name=name), style="Title.TLabel").pack(anchor="w", padx=10, pady=8)
        grid = ttk.Frame(win, padding=6)
        grid.pack()
        self._thumb_refs = []
        for i, f in enumerate(files):
            pid = f[:-4]
            try:
                th = self._miniatura(os.path.join(pdir, f), 92, 112)
            except Exception:
                continue
            self._thumb_refs.append(th)
            b = tk.Button(grid, image=th, bd=1, relief="flat", bg="#24262c",
                          activebackground="#3d4450",
                          command=lambda p=pid: self._set_portrait(name, p, win))
            b.grid(row=i // 8, column=i % 8, padx=2, pady=2)
        ttk.Button(win, text=T("portrait_remove"), command=lambda: self._set_portrait(name, None, win)).pack(pady=8)

    def _set_portrait(self, name, pid, win):
        if pid:
            self.pmap[name] = pid
        else:
            self.pmap.pop(name, None)
        self._save_map()
        win.destroy()
        if self.plain is not None:
            sel = self.tree.selection()
            if sel:
                self._update_preview(int(sel[0]))

    def _num(self, key, lo, hi, label):
        try:
            n = int(str(self.fields[key].get()).strip())
        except ValueError:
            raise ValueError(T("err_not_number", label=label))
        if not (lo <= n <= hi):
            raise ValueError(T("err_range", label=label, lo=lo, hi=hi))
        return n

    def apply_char(self):
        if self.plain is None:
            return
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo(T("t_edit"), T("pick_char_table"))
            return
        i = int(sel[0])
        old_level = E.get_u32(self.plain, E.ch(self.plain, i, E.OFF_LEVEL))
        recalc = self.var_recalc.get() and True
        try:
            name = self.fields["name"].get().strip()
            if not name:
                raise ValueError(T("err_name_empty"))
            if len(name) > 8:
                raise ValueError(T("err_name_long"))
            lvl = self._num("lvl", 1, 70, T("f_level"))
            exp = self._num("exp", 0, 99_999_999, T("f_exp"))
            usar_tabla = self.var_recalc.get() and lvl != old_level
            sp = self._num("sp", 0, 99, T("f_sp"))
            if not usar_tabla:
                hp = self._num("hp", 0, 99999, T("f_hp"))
                tp = self._num("tp", 0, 99999, T("f_tp"))
                hpmax = self._num("hpmax", 1, 99999, T("f_hpmax"))
                tpmax = self._num("tpmax", 1, 99999, T("f_tpmax"))
                stats = [self._num(k, 0, 999, k.upper()) for k in ("str", "vit", "agi", "luc", "tec")]
        except ValueError as e:
            messagebox.showerror(T("t_invalid"), str(e))
            return

        E.set_char_name(self.plain, i, name)
        E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_EXP), exp)

        if usar_tabla:
            info = E.apply_level(self.plain, i, lvl)
            d = info["delta"] or [0] * 7
            msg = T("status_level", name=name, lvl=lvl, d0=d[0], d1=d[1], d2=d[2],
                    d3=d[3], d4=d[4], d5=d[5], d6=d[6])
            if info["removed"]:
                msg += T("skills_trimmed", n=sum(info["removed"].values()))
                messagebox.showinfo(T("t_edit"), T("recalc_hint"))
        else:
            E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_LEVEL), lvl)
            E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_HP), hp)
            E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_TP), tp)
            E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_HPMAX), hpmax)
            E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_TPMAX), tpmax)
            E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_SP), sp)
            for k, val in zip(range(5), stats):
                E.set_u32(self.plain, E.ch(self.plain, i, E.OFF_STATS + k*4), val)
            msg = T("status_updated", name=name)

        self.dirty = True
        self.refresh()
        self.tree.selection_set(str(i))
        self.var_status.set(msg + T("press_save"))

    # ---------------------------------------------------------------- inventario
    def open_bag(self):
        if self.plain is None:
            return
        win = tk.Toplevel(self)
        win.title(T("bag_title"))
        win.configure(bg=BG)
        win.geometry("860x620")

        win.columnconfigure(0, weight=1, uniform="col")
        win.columnconfigure(1, weight=1, uniform="col")
        win.rowconfigure(0, weight=1)
        left = ttk.Frame(win)
        left.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=8)
        ttk.Label(left, text=T("bag_slots"), style="Title.TLabel").pack(anchor="w")
        self.bag_count = tk.StringVar()
        ttk.Label(left, textvariable=self.bag_count, style="Hint.TLabel").pack(anchor="w", pady=(0, 4))

        frame = ttk.Frame(left)
        frame.pack(fill="both", expand=True)
        self.bag_tree = ttk.Treeview(frame, columns=("n", "id", "name"), show="headings", height=18)
        self.bag_tree.heading("n", text="#")
        self.bag_tree.heading("id", text="ID")
        self.bag_tree.heading("name", text=T("bag_item"))
        self.bag_tree.column("n", width=42, anchor="center", stretch=False)
        self.bag_tree.column("id", width=70, anchor="center", stretch=False)
        self.bag_tree.column("name", width=230, anchor="w")
        sb = ttk.Scrollbar(frame, orient="vertical", command=self.bag_tree.yview)
        self.bag_tree.configure(yscrollcommand=sb.set)
        self.bag_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

        edit = ttk.Frame(left, padding=(0, 6))
        edit.pack(fill="x")
        ttk.Label(edit, text=T("bag_id") + ":").pack(side="left")
        self.bag_var = tk.StringVar()
        ttk.Entry(edit, textvariable=self.bag_var, width=8).pack(side="left", padx=6)
        ttk.Button(edit, text=T("bag_set"), command=lambda: self._bag_apply(win)).pack(side="left")
        ttk.Button(edit, text=T("bag_clear"), command=lambda: self._bag_clear(win)).pack(side="left", padx=4)

        # ---- catalogo de objetos ----
        right = ttk.Frame(win)
        right.grid(row=0, column=1, sticky="nsew", padx=(5, 10), pady=8)
        ttk.Label(right, text=T("bag_catalog"), style="Title.TLabel").pack(anchor="w")
        ttk.Label(right, text=T("bag_catalog_hint"),
                  style="Hint.TLabel", wraplength=300).pack(anchor="w", pady=(0, 4))
        self.cat_var = tk.StringVar()
        entry = ttk.Entry(right, textvariable=self.cat_var, width=40)
        entry.pack(fill="x", pady=(0, 4))
        self.cat_var.trace_add("write", lambda *_: self._fill_catalog())
        cf = ttk.Frame(right)
        cf.pack(fill="both", expand=True)
        self.cat_tree = ttk.Treeview(cf, columns=("id", "name"), show="headings", height=20)
        self.cat_tree.heading("id", text="ID")
        self.cat_tree.heading("name", text=T("bag_item"))
        self.cat_tree.column("id", width=60, anchor="center", stretch=False)
        self.cat_tree.column("name", width=240, anchor="w")
        csb = ttk.Scrollbar(cf, orient="vertical", command=self.cat_tree.yview)
        self.cat_tree.configure(yscrollcommand=csb.set)
        self.cat_tree.pack(side="left", fill="both", expand=True)
        csb.pack(side="right", fill="y")
        self.cat_tree.bind("<Double-Button-1>", lambda e: self._bag_add_selected(win))
        ttk.Button(right, text=T("bag_add_sel"), command=lambda: self._bag_add_selected(win)).pack(fill="x", pady=(6, 0))

        ttk.Label(left, text=T("bag_hint"),
                  style="Hint.TLabel", wraplength=380).pack(anchor="w", pady=(6, 0))
        self._fill_catalog()
        self._bag_refresh(win)
        self._fit(win, 900, 640)

    def _fill_catalog(self):
        if not hasattr(self, "cat_tree") or not self.cat_tree.winfo_exists():
            return
        q = self.cat_var.get().strip().lower()
        self.cat_tree.delete(*self.cat_tree.get_children())
        n = 0
        for k in sorted(E.NAMES):
            if not E.is_real_item(k):
                continue
            name = E.item_name(k)
            if q and q not in name.lower() and q not in str(k):
                continue
            self.cat_tree.insert("", "end", iid=str(k), values=(k, name))
            n += 1

    def _bag_refresh(self, win=None):
        if not hasattr(self, "bag_tree") or not self.bag_tree.winfo_exists():
            return
        vals = E.bag_get(self.plain)
        self.bag_tree.delete(*self.bag_tree.get_children())
        for i, v in enumerate(vals):
            self.bag_tree.insert("", "end", iid=str(i),
                                 values=(i + 1, v if v else "—", E.item_name(v) if v else ""))
        used = sum(1 for v in vals if v)
        self.bag_count.set(T("bag_count", used=used, total=E.BAG_SLOTS,
                              kinds=len(set(v for v in vals if v))))

    def _bag_apply(self, win):
        sel = self.bag_tree.selection()
        if not sel:
            messagebox.showinfo(T("bag_btn").split()[-1], T("bag_pick_slot"))
            return
        try:
            v = int(self.bag_var.get().strip(), 0)
            if not (0 <= v <= 0xFFFF):
                raise ValueError
        except ValueError:
            messagebox.showerror(T("bag_title"), T("bag_bad_id"))
            return
        E.bag_set(self.plain, int(sel[0]), v)
        self.dirty = True
        self._bag_refresh(win)

    def _bag_clear(self, win):
        sel = self.bag_tree.selection()
        if not sel:
            return
        E.bag_set(self.plain, int(sel[0]), 0)
        self.dirty = True
        self._bag_refresh(win)

    def _bag_add_selected(self, win):
        if not hasattr(self, "cat_tree") or not self.cat_tree.winfo_exists():
            return
        sel = self.cat_tree.selection()
        if not sel:
            messagebox.showinfo(T("bag_title"), T("bag_pick_item"))
            return
        v = int(sel[0])
        vals = E.bag_get(self.plain)
        for i, cur in enumerate(vals):
            if cur == 0:
                E.bag_set(self.plain, i, v)
                self.dirty = True
                self._bag_refresh(win)
                self.var_status.set(T("bag_added", name=E.item_name(v), n=i + 1))
                return
        messagebox.showinfo(T("bag_title"), T("bag_full"))

    def _bag_add(self, win):
        try:
            v = int(self.bag_var.get().strip(), 0)
            if not (1 <= v <= 0xFFFF):
                raise ValueError
        except ValueError:
            messagebox.showerror(T("bag_title"), T("bag_bad_id2"))
            return
        vals = E.bag_get(self.plain)
        for i, cur in enumerate(vals):
            if cur == 0:
                E.bag_set(self.plain, i, v)
                self.dirty = True
                self._bag_refresh(win)
                return
        messagebox.showinfo(T("bag_title"), T("bag_full2"))

    def fill_exp_for_level(self):
        """Pone en el campo EXP la experiencia acumulada que corresponde al nivel escrito."""
        try:
            lv = int(str(self.fields["lvl"].get()).strip())
        except ValueError:
            messagebox.showerror(T("f_exp"), T("exp_bad"))
            return
        if not (1 <= lv <= len(E.EXP_CUM)):
            messagebox.showerror(T("f_exp"), T("exp_range", n=len(E.EXP_CUM)))
            return
        self.fields["exp"].set(str(E.EXP_CUM[lv - 1]))
        falta = E.EXP_CUM[lv] - E.EXP_CUM[lv - 1] if lv < len(E.EXP_CUM) else 0
        self.var_status.set(T("exp_status", lv=lv, exp=f"{E.EXP_CUM[lv-1]:,}".replace(",", "."),
                                           falta=f"{falta:,}".replace(",", "."), next=lv + 1))

    def apply_guild(self):
        if self.plain is None:
            return
        name = str(self.var_guild.get()).strip()
        try:
            E.set_guild_name(self.plain, name)
        except ValueError as e:
            messagebox.showerror(T("guild"), str(e))
            return
        self.dirty = True
        self.var_guild.set(E.guild_name(self.plain))
        self.var_status.set(T("guild_set", name=E.guild_name(self.plain)))

    def apply_gold(self):
        if self.plain is None:
            return
        try:
            g = int(self.var_gold.get().strip())
            if not (0 <= g <= 9_999_999):
                raise ValueError
        except ValueError:
            messagebox.showerror(T("gold"), T("gold_bad"))
            return
        E.set_u32(self.plain, E.OFF_GOLD, g)
        self.dirty = True
        self.var_status.set(T("gold_set", g=g))

    def save_file(self):
        if self.plain is None:
            return
        bak = self.path + ".bak"
        try:
            if not os.path.exists(bak):
                shutil.copy2(self.path, bak)
            open(self.path, "wb").write(E.encrypt(E._pkcs7_pad(bytes(self.plain))))
        except PermissionError:
            messagebox.showerror(T("t_error"), T("save_no_perm"))
            return
        except Exception as e:
            messagebox.showerror(T("t_error"), str(e))
            return
        self.dirty = False
        self.var_status.set(T("save_status", bak=os.path.basename(bak)))
        messagebox.showinfo(T("t_saved"), T("save_ok", bak=bak))

    def reload(self):
        if self.path:
            self.load(self.path)


if __name__ == "__main__":
    try:
        import ctypes
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            try:
                ctypes.windll.user32.SetProcessDPIAware()
            except Exception:
                pass
        app = Editor()
        if "--selftest" in sys.argv:
            i = sys.argv.index("--selftest")
            target = sys.argv[i+1] if len(sys.argv) > i+1 else None
            if target:
                app.load(target)
            app.update()
            base = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, "frozen", False) else __file__))
            lines = [f"rows={len(app.tree.get_children())}",
                     f"gold={app.var_gold.get()}",
                     f"guild={app.var_guild.get()}",
                     f"viewable={app.winfo_viewable()}",
                     f"size={app.winfo_width()}x{app.winfo_height()}",
                     f"tabla_niveles={len(E.TABLE)}"]
            # prueba de escritura: modifica el oro, cifra y vuelve a descifrar
            if app.plain is not None:
                import tempfile, shutil
                tmp = os.path.join(tempfile.gettempdir(), "eo1_selftest.bin")
                shutil.copy2(target, tmp)
                old = E.get_u32(app.plain, E.OFF_GOLD)
                E.set_u32(app.plain, E.OFF_GOLD, old + 1)
                blob = E.encrypt(E._pkcs7_pad(bytes(app.plain)))
                with open(tmp, "wb") as f:
                    f.write(blob)
                back = E.decrypt(open(tmp, "rb").read())
                lines.append(f"roundtrip_gold={E.get_u32(back, E.OFF_GOLD)} (esperado {old+1})")
                lines.append(f"roundtrip_ok={E.get_u32(back, E.OFF_GOLD) == old + 1}")
                os.remove(tmp)
            with open(os.path.join(base, "selftest_result.txt"), "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
            app.destroy()
            sys.exit(0)
        if len(sys.argv) > 1 and not sys.argv[1].startswith("-") and os.path.exists(sys.argv[1]):
            app.load(sys.argv[1])
        else:
            app.after(200, app._autodetect)
        app.mainloop()
    except Exception:
        traceback.print_exc()
        try:
            messagebox.showerror(T("t_fatal"), traceback.format_exc())
        except Exception:
            pass
