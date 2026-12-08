#!/usr/bin/env python3
"""
EO1 HD Save Editor (Etrian Odyssey HD - Steam PC)

Ubicacion de los saves:
    %APPDATA%\\SEGA\\EOHD\\Steam\\<SteamID64>\\EOHD_gameNN.bin   (305888 B)
    %APPDATA%\\SEGA\\EOHD\\Steam\\<SteamID64>\\EOHD_system.bin   (ajustes)

Cifrado: AES-128-CBC + PKCS#7
    key = b"Atlus-inc-SQS3SE"
    iv  = b"Atlus-inc-SQS3Se"

Formato del save descifrado:
    0x0000  u32   timestamp Unix
    0x0008  u32   0x1000 (version)
    0x0010  tabla de 30 personajes x 0x130 bytes
              +0x00 u32  flag
              +0x04 u32  prev (lista enlazada)
              +0x08 u32  next
              +0x3C u32  equipo? (1008 / 2038 / 2056 ...)
              +0x64 u32  PV actuales
              +0x68 u32  STR
              +0x6C u32  VIT
              +0x70 u32  AGI
              +0x74 u32  LUC
              +0x78 u32  TEC
              +0x80 u32  PV maximos
              +0x88 u32  (clase?)
              +0x8C wchar[8] NOMBRE UTF-16LE
              +0xA4 u32  NIVEL
              +0x110..  copia secundaria de PV/stats
    0x2350  datos del gremio
              +0x68 u32  ORO (0x23B8)
              +0xA8 wchar[] nombre del gremio (0x23F8)

Uso:
    python eo1_editor.py info    <save.bin>
    python eo1_editor.py list    <save.bin>
    python eo1_editor.py gold    <save.bin>
    python eo1_editor.py setgold <save.bin> <valor>
    python eo1_editor.py setlevel <save.bin> <idx> <nivel>
    python eo1_editor.py sethp   <save.bin> <idx> <pv> [<pv_max>]
    python eo1_editor.py rename  <save.bin> <idx> "<nombre>"
    python eo1_editor.py getu32  <save.bin> <offset>
    python eo1_editor.py setu32  <save.bin> <offset> <valor>
    python eo1_editor.py dump    <save.bin> <offset> <n_bytes>
    python eo1_editor.py decrypt <save.bin> <salida.dec>
    python eo1_editor.py encrypt <archivo.dec> <salida.bin>

Siempre crea <save>.bak la primera vez que escribe.
"""
import sys, os, shutil, struct, hashlib, datetime

KEY = b"Atlus-inc-SQS3SE"
IV  = b"Atlus-inc-SQS3Se"

# ---------------------------------------------------------------- AES-128
SBOX = bytes.fromhex(
"637c777bf26b6fc53001672bfed7ab76ca82c97dfa5947f0add4a2af9ca472c0"
"b7fd9326363ff7cc34a5e5f171d8311504c723c31896059a071280e2eb27b275"
"09832c1a1b6e5aa0523bd6b329e32f8453d100ed20fcb15b6acbbe394a4c58cf"
"d0efaafb434d338545f9027f503c9fa851a3408f929d38f5bcb6da2110fff3d2"
"cd0c13ec5f974417c4a77e3d645d197360814fdc222a908846eeb814de5e0bdb"
"e0323a0a4906245cc2d3ac629195e479e7c8376d8dd54ea96c56f4ea657aae08"
"ba78252e1ca6b4c6e8dd741f4bbd8b8a703eb5664803f60e613557b986c11d9e"
"e1f8981169d98e949b1e87e9ce5528df8ca1890dbfe6426841992d0fb054bb16")
_inv = [0]*256
for _i, _v in enumerate(SBOX):
    _inv[_v] = _i
INV_SBOX = bytes(_inv)
RCON = (0x01,0x02,0x04,0x08,0x10,0x20,0x40,0x80,0x1b,0x36,0x6c,0xd8,0xab,0x4d)

def _gmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a = ((a << 1) ^ 0x1b) & 0xff if a & 0x80 else (a << 1) & 0xff
        b >>= 1
    return r

M2  = [_gmul(i,2)  for i in range(256)]
M3  = [_gmul(i,3)  for i in range(256)]
M9  = [_gmul(i,9)  for i in range(256)]
M11 = [_gmul(i,11) for i in range(256)]
M13 = [_gmul(i,13) for i in range(256)]
M14 = [_gmul(i,14) for i in range(256)]

def _expand_key(key):
    nk = len(key)//4
    nr = nk + 6
    w = list(key)
    rc = 0
    for i in range(nk, 4*(nr+1)):
        t = w[(i-1)*4:(i-1)*4+4]
        if i % nk == 0:
            t = [SBOX[b] for b in (t[1:]+t[:1])]
            t[0] ^= RCON[rc]; rc += 1
        for j in range(4):
            w.append(w[(i-nk)*4+j] ^ t[j])
    return bytes(w), nr

def _encrypt_block(rk, nr, block):
    s = [block[i] ^ rk[i] for i in range(16)]
    for rnd in range(1, nr):
        s = [SBOX[b] for b in s]
        t = [0]*16
        for r in range(4):
            for c in range(4):
                t[r+4*c] = s[r+4*((c+r) % 4)]
        s = t
        o = [0]*16
        for c in range(4):
            a0,a1,a2,a3 = s[4*c],s[4*c+1],s[4*c+2],s[4*c+3]
            o[4*c]   = M2[a0] ^ M3[a1] ^ a2 ^ a3
            o[4*c+1] = a0 ^ M2[a1] ^ M3[a2] ^ a3
            o[4*c+2] = a0 ^ a1 ^ M2[a2] ^ M3[a3]
            o[4*c+3] = M3[a0] ^ a1 ^ a2 ^ M2[a3]
        s = [o[i] ^ rk[16*rnd+i] for i in range(16)]
    s = [SBOX[b] for b in s]
    t = [0]*16
    for r in range(4):
        for c in range(4):
            t[r+4*c] = s[r+4*((c+r) % 4)]
    return bytes(t[i] ^ rk[16*nr+i] for i in range(16))

def _decrypt_block(rk, nr, block):
    s = [block[i] ^ rk[16*nr+i] for i in range(16)]
    for rnd in range(nr-1, 0, -1):
        t = [0]*16
        for r in range(4):
            for c in range(4):
                t[r+4*((c+r) % 4)] = s[r+4*c]
        s = [INV_SBOX[b] for b in t]
        s = [s[i] ^ rk[16*rnd+i] for i in range(16)]
        o = [0]*16
        for c in range(4):
            a0,a1,a2,a3 = s[4*c],s[4*c+1],s[4*c+2],s[4*c+3]
            o[4*c]   = M14[a0] ^ M11[a1] ^ M13[a2] ^ M9[a3]
            o[4*c+1] = M9[a0]  ^ M14[a1] ^ M11[a2] ^ M13[a3]
            o[4*c+2] = M13[a0] ^ M9[a1]  ^ M14[a2] ^ M11[a3]
            o[4*c+3] = M11[a0] ^ M13[a1] ^ M9[a2]  ^ M14[a3]
        s = o
    t = [0]*16
    for r in range(4):
        for c in range(4):
            t[r+4*((c+r) % 4)] = s[r+4*c]
    return bytes(INV_SBOX[t[i]] ^ rk[i] for i in range(16))

# ---------------------------------------------------------------- CBC + PKCS7
def _pkcs7_pad(data):
    n = 16 - (len(data) % 16)
    return data + bytes([n])*n

def _pkcs7_unpad(data):
    if not data: return data
    n = data[-1]
    if 1 <= n <= 16 and data[-n:] == bytes([n])*n:
        return data[:-n]
    return data

def decrypt(data, key=KEY, iv=IV):
    rk, nr = _expand_key(key)
    prev = iv
    out = bytearray()
    for i in range(0, len(data) - len(data) % 16, 16):
        c = data[i:i+16]
        p = _decrypt_block(rk, nr, c)
        out += bytes(a ^ b for a, b in zip(p, prev))
        prev = c
    return _pkcs7_unpad(bytes(out))

def encrypt(data, key=KEY, iv=IV):
    rk, nr = _expand_key(key)
    prev = iv
    out = bytearray()
    for i in range(0, len(data), 16):
        p = bytes(a ^ b for a, b in zip(data[i:i+16], prev))
        c = _encrypt_block(rk, nr, p)
        out += c
        prev = c
    return bytes(out)

# ---------------------------------------------------------------- formato
CHAR_BASE = 0x10
CHAR_SIZE = 0x130
CHAR_COUNT = 30
OFF_CLASS  = 0x08          # indice de clase (0..8)
OFF_FACE   = 0xAC          # variante de retrato (0..4)
OFF_NAME   = 0x8C
OFF_LEVEL  = 0xA4
OFF_EXP    = 0x88
OFF_HP     = 0x64
OFF_TP     = 0x68
OFF_HPMAX  = 0x80
OFF_TPMAX  = 0x84
OFF_STR    = 0x6C
OFF_VIT    = 0x70
OFF_AGI    = 0x74
OFF_LUC    = 0x78
OFF_TEC    = 0x7C
OFF_STATS  = 0x6C          # STR VIT AGI LUC TEC
OFF_STATS0 = 0x48          # copia base: PV PT STR VIT AGI LUC TEC (sin equipo)
OFF_STATS2 = 0x110         # segunda copia: PV PT STR VIT AGI LUC TEC
OFF_SP     = 0xB4          # puntos de habilidad sin gastar
OFF_SKILLS = 0xB8          # 21 niveles de habilidad (u32 cada uno)
SKILL_COUNT = 21

# equipo: arma + tres ranuras de armadura (cualquier pieza sirve en las tres)
OFF_EQUIP = (0x38, 0x3C, 0x40, 0x44)
EQUIP_SLOTS = 4


def equip_get(plain, idx):
    """IDs de los cuatro slots de equipo del personaje."""
    base = ch(plain, idx, 0)
    return [get_u32(plain, base + off) for off in OFF_EQUIP]


def equip_set(plain, idx, slot, item_id):
    """Escribe un objeto en un slot de equipo (0 = arma, 1..3 armadura)."""
    base = ch(plain, idx, 0)
    set_u32(plain, base + OFF_EQUIP[slot], int(item_id) & 0xFFFFFFFF)

def skills_get(plain, idx):
    base = ch(plain, idx, OFF_SKILLS)
    return [get_u32(plain, base + 4 * k) for k in range(SKILL_COUNT)]

def skills_set(plain, idx, values):
    base = ch(plain, idx, OFF_SKILLS)
    for k, v in enumerate(values):
        set_u32(plain, base + 4 * k, max(0, int(v)))

def skill_points_earned(level):
    """El juego concede 2 puntos al crear el personaje y 1 por nivel."""
    return level + 2

def skill_points_spent(plain, idx):
    return sum(skills_get(plain, idx))

def trim_skills(plain, idx, allowed):
    """Quita niveles de habilidad, empezando por las mas altas, hasta que la suma <= allowed.

    Devuelve {indice: puntos_quitados}.
    """
    sk = skills_get(plain, idx)
    quitados = {}
    while sum(sk) > allowed:
        top = max(range(SKILL_COUNT), key=lambda k: (sk[k], k))
        if sk[top] == 0:
            break
        sk[top] -= 1
        quitados[top] = quitados.get(top, 0) + 1
    skills_set(plain, idx, sk)
    return quitados
OFF_GOLD   = 0x23B8
OFF_GUILD  = 0x23F8
OFF_BAG    = 0x2414        # bolsa del gremio: 60 ranuras de 4 bytes (ID de objeto)
BAG_SLOTS  = 60

def bag_get(plain):
    return [get_u32(plain, OFF_BAG + 4*i) for i in range(BAG_SLOTS)]

def bag_set(plain, idx, item_id):
    set_u32(plain, OFF_BAG + 4*idx, item_id & 0xFFFFFFFF)

try:
    from levelup_data import TABLE, EXP_CUM
except Exception:
    try:
        from levelup_data import TABLE
    except Exception:
        TABLE = {}
    EXP_CUM = []

# --- datos del juego (los genera el extractor junto al programa) -------------
# El editor NO lleva dentro los textos ni el arte del juego: se cargan de los
# archivos que el usuario genera con EO1HD_Extractor.exe.
_NAMES_RAW = {}
_SKILLS_RAW = {}
_CLASS_MALE = {}
_CLASS_FEMALE = {}
_STATS_RAW = {}
_CLASSEQ_ALLOWED = {}
SKILL_REQS = {}

#: idioma actual de los nombres del juego (independiente del idioma de la interfaz)
NAMES_LANG = "es"
_CODES = ("es", "en", "ja", "zh", "ko")

MODULOS_DATOS = ("itemnames", "skillnames", "classnames", "itemstats",
                 "classequip", "skilltree")


def load_data(folder=None):
    """Carga los datos del juego desde 'folder' (por defecto, junto a este archivo).

    Lee los archivos directamente (exec) en vez de depender del sistema de
    importacion: dentro del ejecutable empaquetado puede comportarse distinto.
    Devuelve un diccionario indicando que modulos se encontraron.
    """
    global _NAMES_RAW, _SKILLS_RAW, _CLASS_MALE, _CLASS_FEMALE, _STATS_RAW
    global _CLASSEQ_ALLOWED, SKILL_REQS
    import os as _os
    import sys as _sys

    carpeta = _os.path.abspath(folder or _os.path.dirname(_os.path.abspath(__file__)))
    if carpeta not in _sys.path:
        _sys.path.insert(0, carpeta)

    def _cargar(nombre):
        """Devuelve el namespace del archivo nombre.py, o None."""
        ruta = _os.path.join(carpeta, nombre + ".py")
        if _os.path.isfile(ruta):
            try:
                ns = {"__name__": nombre, "__file__": ruta}
                with open(ruta, encoding="utf-8") as f:
                    exec(compile(f.read(), ruta, "exec"), ns)
                return ns
            except Exception:
                pass
        try:
            import importlib
            return vars(importlib.import_module(nombre))
        except Exception:
            return None

    encontrados = {}

    def _tabla(nombre, clave):
        ns = _cargar(nombre)
        valor = (ns or {}).get(clave)
        encontrados[nombre] = bool(valor)
        return valor or {}

    _NAMES_RAW = _tabla("itemnames", "NAMES")
    _SKILLS_RAW = _tabla("skillnames", "SKILLS")
    ns = _cargar("classnames") or {}
    _CLASS_MALE = ns.get("MALE") or {}
    _CLASS_FEMALE = ns.get("FEMALE") or {}
    encontrados["classnames"] = bool(_CLASS_MALE)
    _STATS_RAW = _tabla("itemstats", "STATS")
    _CLASSEQ_ALLOWED = _tabla("classequip", "ALLOWED")
    SKILL_REQS = _tabla("skilltree", "REQS")

    set_names_lang(NAMES_LANG)
    return encontrados


def _tabla(raw):
    """Tabla del idioma actual; acepta el formato nuevo (por idioma) y el antiguo."""
    if not isinstance(raw, dict) or not raw:
        return {}
    if any(isinstance(raw.get(c), dict) for c in _CODES):
        for code in (NAMES_LANG, "en", "es"):
            if isinstance(raw.get(code), dict):
                return raw[code]
        for v in raw.values():
            if isinstance(v, dict):
                return v
        return {}
    return raw


def set_names_lang(code):
    """Cambia el idioma de los nombres del juego (es/en/ja/zh/ko)."""
    global NAMES_LANG, NAMES, SKILL_NAMES
    NAMES_LANG = code if code in _CODES else "en"
    NAMES = _tabla(_NAMES_RAW)
    SKILL_NAMES = _tabla(_SKILLS_RAW)


NAMES = _tabla(_NAMES_RAW)
SKILL_NAMES = _tabla(_SKILLS_RAW)


def item_name(item_id):
    return (NAMES.get(item_id) or "").replace("\xa0", " ")


def skill_info(cls, slot):
    """(nombre, descripcion) de la habilidad 'slot' (0..20) de la clase dada."""
    rows = SKILL_NAMES.get(cls) or []
    if 0 <= slot < len(rows):
        par = rows[slot]
        return par[0], (par[1] if len(par) > 1 else "")
    return f"Skill {slot + 1}", ""




def class_name(cls, female=True):
    """Nombre de la clase en el idioma actual (variante femenina o masculina).

    El juego elige la variante segun el sexo del personaje, que no se guarda en
    la partida: por defecto usamos la femenina, que es la que muestra el juego
    para los personajes de la partida habitual.
    """
    tabla = _tabla(_CLASS_FEMALE if female else _CLASS_MALE)
    if not tabla:
        tabla = _tabla(_CLASS_MALE)
    return tabla.get(cls) or ""




def item_stats(item_id):
    """Bonus del objeto en el idioma actual: {'ATQ': 34, 'DEF': 5, ...}."""
    return dict(_tabla(_STATS_RAW).get(item_id) or {})


def _item_kind_en(item_id):
    """'weapon' si el objeto da ataque, 'armor' si da defensa, '' si nada."""
    en = _STATS_RAW.get("en") if isinstance(_STATS_RAW, dict) else None
    st = (en or {}).get(item_id) or {}
    if "ATK" in st:
        return "weapon"
    if st:
        return "armor"
    return ""


def item_kind(item_id):
    """Categoria del objeto: 'weapon', 'armor' o ''."""
    return _item_kind_en(item_id)


# --- tipos de arma y clases que pueden usarlas ------------------------------

# Tipos de arma que puede equipar cada clase (respaldo si no hay tabla por objeto).
CLASS_WEAPONS = {}


def weapon_kind(item_id):
    """Tipo de arma (no usado: la tabla por objeto manda)."""
    return ""


def class_can_equip(cls, item_id):
    """True si la clase puede equipar ese objeto.

    La tabla se dedujo de las guias del juego (nombre del objeto -> clases). Si
    un objeto no aparece en ella no se restringe.
    """
    if not item_id:
        return True
    permitidos = _CLASSEQ_ALLOWED.get(int(item_id))
    if not permitidos:
        return True
    return int(cls) in permitidos


def equip_totals(plain, idx):
    """Suma de los bonus de todo el equipo del personaje."""
    total = {}
    for item in equip_get(plain, idx):
        for k, v in item_stats(item).items():
            total[k] = total.get(k, 0) + v
    return total


def _stats_en(item_id):
    """Bonus del objeto con las claves canonicas en ingles (ATK/DEF/HP/TP/...)."""
    en = _STATS_RAW.get("en") if isinstance(_STATS_RAW, dict) else _STATS_RAW
    return dict((en or {}).get(item_id) or {})


def item_stats_en(item_id):
    """Bonus del objeto con claves inglesas (para calculos internos)."""
    return _stats_en(item_id)


_CAMPOS_STAT = (("STR", OFF_STR), ("VIT", OFF_VIT), ("AGI", OFF_AGI),
                ("LUC", OFF_LUC), ("TEC", OFF_TEC))


def apply_equip_stats(plain, idx, cambios):
    """Ajusta PV/PT y las estadisticas efectivas al cambiar de equipo.

    'cambios' es una lista de (id_antiguo, id_nuevo). El juego recalcula de todas
    formas al subir de nivel, pero asi los valores cuadran al instante.
    """
    delta = {}
    for viejo, nuevo in cambios:
        for k, v in _stats_en(viejo).items():
            delta[k] = delta.get(k, 0) - v
        for k, v in _stats_en(nuevo).items():
            delta[k] = delta.get(k, 0) + v
    if not delta:
        return {}

    base = ch(plain, idx, 0)
    for clave, off_max, off_act, off_copia in (
            ("HP", OFF_HPMAX, OFF_HP, OFF_STATS2),
            ("TP", OFF_TPMAX, OFF_TP, OFF_STATS2 + 4)):
        d = delta.get(clave, 0)
        if not d:
            continue
        tope = max(1, get_u32(plain, base + off_max) + d)
        set_u32(plain, base + off_max, tope)
        act = min(tope, max(0, get_u32(plain, base + off_act) + d))
        set_u32(plain, base + off_act, act)
        set_u32(plain, base + off_copia, act)

    for clave, off in _CAMPOS_STAT:
        d = delta.get(clave, 0)
        if d:
            set_u32(plain, base + off, max(1, get_u32(plain, base + off) + d))
    return delta


def skill_reqs(cls, slot):
    """Lista de (slot_requerido, nivel_requerido) para aprender esa habilidad."""
    return ((SKILL_REQS.get(cls) or {}).get(slot)) or []

def is_real_item(item_id):
    """True si el objeto tiene un nombre real (no un marcador japones tipo 武器NNN / OTHER)."""
    name = item_name(item_id)
    if not name:
        return False
    for c in name:
        if "\u3000" <= c <= "\u9fff" or "\uff00" <= c <= "\uffef":
            return False
    return True

def load(path):
    return bytearray(decrypt(open(path, "rb").read()))

def save(path, plain):
    enc = encrypt(_pkcs7_pad(bytes(plain)))
    bak = path + ".bak"
    if not os.path.exists(bak):
        shutil.copy2(path, bak)
    with open(path, "wb") as f:
        f.write(enc)

def ch(plain, idx, off):
    return CHAR_BASE + idx*CHAR_SIZE + off

def char_name(plain, idx):
    o = ch(plain, idx, OFF_NAME)
    return bytes(plain[o:o+16]).decode("utf-16-le", "ignore").split("\x00")[0]

def set_char_name(plain, idx, name):
    if len(name) > 8:
        raise SystemExit("El juego limita los nombres a 8 caracteres.")
    o = ch(plain, idx, OFF_NAME)
    plain[o:o+16] = name.encode("utf-16-le").ljust(16, b"\x00")[:16]

def get_u32(plain, off):        return struct.unpack_from("<I", plain, off)[0]
def set_u32(plain, off, val):   struct.pack_into("<I", plain, off, val & 0xFFFFFFFF)

def guild_name(plain):
    raw = bytes(plain[OFF_GUILD:OFF_GUILD+32])
    return raw.decode("utf-16-le", "ignore").split("\x00")[0]

def set_guild_name(plain, name):
    """Escribe el nombre del gremio (UTF-16-LE, maximo 15 caracteres)."""
    name = (name or "").strip()
    if not name:
        raise ValueError("El nombre del gremio no puede estar vacio")
    if len(name) > 15:
        raise ValueError("El nombre del gremio admite como maximo 15 caracteres")
    data = name.encode("utf-16-le")[:30]
    if len(data) % 2:
        data = data[:-1]
    buf = data + b"\x00\x00"
    buf += b"\x00" * (32 - len(buf))
    plain[OFF_GUILD:OFF_GUILD+32] = buf

def is_char(plain, idx):
    return char_name(plain, idx) != ""

# ---------------------------------------------------------------- crecimiento
def cum_stats(cls, level):
    """Stats acumulados (base + crecimiento) hasta 'level' para la clase dada."""
    out = [0] * 7
    for L in range(1, max(1, level) + 1):
        row = TABLE.get(str(L))
        if row and 0 <= cls < len(row):
            for j in range(7):
                out[j] += row[cls][j]
    return out

def apply_level(plain, idx, new_level):
    """Cambia el nivel ajustando PV/PT/stats, recortando habilidades si sobran y
    recalculando los puntos de habilidad.

    Devuelve {"delta": [...], "removed": {skill: puntos}, "allowed": n, "spent": n}.
    """
    old = get_u32(plain, ch(plain, idx, OFF_LEVEL))
    if old == new_level:
        allowed = skill_points_earned(new_level)
        return {"delta": None, "removed": {}, "allowed": allowed,
                "spent": skill_points_spent(plain, idx)}
    cls = get_u32(plain, ch(plain, idx, OFF_CLASS))
    a = cum_stats(cls, old)
    b = cum_stats(cls, new_level)
    d = [b[j] - a[j] for j in range(7)]
    for off, k in ((OFF_HP, 0), (OFF_HPMAX, 0), (OFF_TP, 1), (OFF_TPMAX, 1),
                   (OFF_STR, 2), (OFF_VIT, 3), (OFF_AGI, 4), (OFF_LUC, 5), (OFF_TEC, 6),
                   (OFF_STATS0 + 0, 0), (OFF_STATS0 + 4, 1), (OFF_STATS0 + 8, 2),
                   (OFF_STATS0 + 12, 3), (OFF_STATS0 + 16, 4), (OFF_STATS0 + 20, 5),
                   (OFF_STATS0 + 24, 6),
                   (OFF_STATS2 + 0, 0), (OFF_STATS2 + 4, 1), (OFF_STATS2 + 8, 2),
                   (OFF_STATS2 + 12, 3), (OFF_STATS2 + 16, 4), (OFF_STATS2 + 20, 5),
                   (OFF_STATS2 + 24, 6)):
        cur = get_u32(plain, ch(plain, idx, off))
        set_u32(plain, ch(plain, idx, off), max(0, cur + d[k]))
    set_u32(plain, ch(plain, idx, OFF_LEVEL), new_level)

    # --- puntos de habilidad: ganados = nivel + 2 ---
    allowed = skill_points_earned(new_level)
    removed = {}
    if skill_points_spent(plain, idx) > allowed:
        removed = trim_skills(plain, idx, allowed)
    spent = skill_points_spent(plain, idx)
    set_u32(plain, ch(plain, idx, OFF_SP), max(0, allowed - spent))

    # sincronizar la EXP (el juego muestra "falta X" = umbral(siguiente) - EXP)
    if 0 < new_level <= len(EXP_CUM):
        set_u32(plain, ch(plain, idx, OFF_EXP), EXP_CUM[new_level - 1])
    return {"delta": d, "removed": removed, "allowed": allowed, "spent": spent}

# ---------------------------------------------------------------- CLI
def cmd_info(path):
    p = load(path)
    ts = get_u32(p, 0)
    print(f"archivo   : {path}")
    print(f"descifrado: {len(p)} bytes")
    print(f"timestamp : {ts} ({datetime.datetime.fromtimestamp(ts)})")
    print(f"gremio    : {guild_name(p)!r}")
    print(f"oro       : {get_u32(p, OFF_GOLD)}")

def cmd_list(path):
    p = load(path)
    print(f"gremio: {guild_name(p)!r}   oro: {get_u32(p, OFF_GOLD)}")
    print(f"{'#':>2}  {'nombre':<10} {'cl':>2} {'nivel':>5} {'EXP':>8} {'PV':>4} {'PT':>4}  stats(STR/VIT/AGI/LUC/TEC)")
    for i in range(CHAR_COUNT):
        if not is_char(p, i):
            continue
        st = struct.unpack_from("<5I", p, ch(p, i, OFF_STATS))
        print(f"{i:>2}  {char_name(p,i):<10} {get_u32(p,ch(p,i,OFF_CLASS)):>2} "
              f"{get_u32(p,ch(p,i,OFF_LEVEL)):>5} "
              f"{get_u32(p,ch(p,i,OFF_EXP)):>8} "
              f"{get_u32(p,ch(p,i,OFF_HP)):>4} {get_u32(p,ch(p,i,OFF_TP)):>4}  "
              f"{st[0]:>3}/{st[1]:>3}/{st[2]:>3}/{st[3]:>3}/{st[4]:>3}")

def main():
    if len(sys.argv) < 3:
        print(__doc__); return
    cmd, path = sys.argv[1], sys.argv[2]
    if cmd == "info":
        cmd_info(path)
    elif cmd == "list":
        cmd_list(path)
    elif cmd == "bag":
        p = load(path)
        vals = bag_get(p)
        used = [v for v in vals if v]
        print(f"bolsa: {len(used)}/{BAG_SLOTS} ocupadas, {len(set(used))} tipos")
        for i in range(0, BAG_SLOTS, 10):
            row = "  ".join(f"{j+1:02d}:{vals[j] if vals[j] else '-':>5}" for j in range(i, min(i+10, BAG_SLOTS)))
            print("  " + row)
        print("\nobjetos:")
        for i, v in enumerate(vals):
            if v:
                print(f"  ranura {i+1:02d}: {v:>5}  {item_name(v)}")
    elif cmd == "setitem":
        idx, val = int(sys.argv[3]), int(sys.argv[4], 0)
        p = load(path)
        bag_set(p, idx, val)
        save(path, p)
        print(f"ranura {idx} := {val}")
    elif cmd == "setguild":
        name = " ".join(sys.argv[3:])
        p = load(path)
        try:
            set_guild_name(p, name)
        except ValueError as e:
            print(f"error: {e}")
            return
        save(path, p)
        print(f"gremio := {guild_name(p)!r}")
    elif cmd == "gold":
        print(get_u32(load(path), OFF_GOLD))
    elif cmd == "setgold":
        p = load(path); v = int(sys.argv[3], 0)
        set_u32(p, OFF_GOLD, v); save(path, p)
        print(f"oro := {v}  (bak: {path}.bak)")
    elif cmd == "setlevel":
        idx, lv = int(sys.argv[3]), int(sys.argv[4])
        p = load(path); set_u32(p, ch(p, idx, OFF_LEVEL), lv); save(path, p)
        print(f"{char_name(p,idx)} nivel := {lv}")
    elif cmd == "sethp":
        idx, hp = int(sys.argv[3]), int(sys.argv[4])
        mx = int(sys.argv[5]) if len(sys.argv) > 5 else hp
        p = load(path)
        set_u32(p, ch(p, idx, OFF_HP), hp)
        set_u32(p, ch(p, idx, OFF_HPMAX), mx)
        save(path, p)
        print(f"{char_name(p,idx)} PV := {hp}/{mx}")
    elif cmd == "rename":
        idx, name = int(sys.argv[3]), sys.argv[4]
        p = load(path); old = char_name(p, idx); set_char_name(p, idx, name); save(path, p)
        print(f"personaje {idx}: '{old}' -> '{name}'  (bak: {path}.bak)")
    elif cmd == "getu32":
        off = int(sys.argv[3], 0)
        print(f"{off:#x} = {get_u32(load(path), off)}")
    elif cmd == "setu32":
        off, val = int(sys.argv[3], 0), int(sys.argv[4], 0)
        p = load(path); set_u32(p, off, val); save(path, p)
        print(f"{off:#x} := {val}  (bak: {path}.bak)")
    elif cmd == "dump":
        off, n = int(sys.argv[3], 0), int(sys.argv[4], 0)
        p = load(path)
        for i in range(off, min(off+n, len(p)), 16):
            c = p[i:i+16]
            print(f"{i:06x}  {c.hex(' '):<47}  " + "".join(chr(x) if 32 <= x < 127 else "." for x in c))
    elif cmd == "decrypt":
        open(sys.argv[3], "wb").write(decrypt(open(path, "rb").read())); print("ok")
    elif cmd == "encrypt":
        d = open(path, "rb").read()
        open(sys.argv[3], "wb").write(encrypt(_pkcs7_pad(d))); print("ok")
    else:
        print(__doc__)

if __name__ == "__main__":
    load_data()
    main()
