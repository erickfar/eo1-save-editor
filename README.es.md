# EO1HD Save Editor

Editor de partidas para **Etrian Odyssey HD** (PC / Steam).

**Español** · [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [한국어](README.ko.md)

> **Proyecto no oficial.** No está afiliado, asociado ni respaldado por ATLUS ni por SEGA.
> "Etrian Odyssey" es una marca registrada de sus respectivos propietarios.

## Descarga

Los ejecutables están en la página de **[Releases](../../releases/latest)**:

| Archivo | Para qué |
|---|---|
| **`EO1HD_SaveEditor_portable.zip`** | **una sola descarga**: el editor **y** el extractor de datos |

Dentro del ZIP vienen `EO1HD_SaveEditor.exe` (el editor) y `EO1HD_Extractor.exe`
(el extractor). No hay que descargar nada más.

**No hace falta** clonar el repositorio, ni usar la línea de comandos, ni descargar
nada de *Packages*. El código fuente de este repositorio es para quien quiera
modificarlo o ejecutarlo con Python (ver [Uso](#uso)).

## Qué hace

- Descifra y vuelve a cifrar los guardados del juego (AES-128-CBC).
- Edita oro, nombre del gremio, nombres y clase de los personajes.
- Edita PV, PT y los cinco atributos.
- Cambia el nivel **recalculando** PV/PT/atributos y puntos de habilidad.
- **Pestaña de habilidades**: árbol de cada clase con nombres y descripciones, sumar y
  restar puntos (botones en cada habilidad), candados de prerrequisitos y recorte automático
  de los puntos sobrantes al bajar de nivel.
- **Editor de equipo**: cambia el arma y las tres ranuras de armadura de cada personaje desde el inventario, con comparación de stats antes y después.
- Editor de la bolsa del gremio (60 ranuras) con catálogo de objetos.
- Vista previa del personaje con su retrato.
- **Interfaz en español, inglés, japonés, chino simplificado y coreano**, cambiable al
  instante.

## Requisitos

- Python 3.10+ (para ejecutar desde el código).
- Una copia **legítima** del juego: la herramienta solo lee y escribe **tus propios**
  archivos de guardado.

## Uso

### Si usas el ejecutable portable (lo habitual)

1. Descarga y descomprime **`EO1HD_SaveEditor_portable.zip`** (todo va junto).
2. Ejecuta **`EO1HD_Extractor.exe`**, que ya viene dentro:
   - detecta solo la carpeta del juego (si no, elígela con *Examinar…*),
   - pulsa **«Extraer todo»** y espera uno o dos minutos.
3. Abre **`EO1HD_SaveEditor.exe`**.

Así quedará la carpeta:

```
EO1HD_SaveEditor.exe        el editor
EO1HD_Extractor.exe         genera los datos (solo hace falta la primera vez)
_internal\                  acompaña solo al editor
textlabels\  portraits\     generados por el extractor
itemnames.py skillnames.py classnames.py itemstats.py classequip.py skilltree.py
```

Si te falta algún dato, el editor te avisa al abrirlo y te ofrece
**«Abrir el extractor»**. También puedes repetir solo una parte con los botones
del extractor (*Textos*, *Nombres*, *Equipo por clase*, *Árbol de habilidades*,
*Retratos*).

### Ejecutar desde el código (avanzado)

**Requisitos**

- Python **3.10 o superior** con Tcl/Tk (el instalador de Windows lo incluye).
- El editor **no necesita ninguna librería extra**.
- Solo para extraer datos: `pip install UnityPy`.

**Archivos que necesitas** (los cuatro primeros son obligatorios; no copies solo
alguno, o verás `ModuleNotFoundError`):

| Archivo | Para qué |
|---|---|
| `eo1_editor.py` | núcleo: cifrado, guardados, equipo, niveles, línea de comandos |
| `i18n.py` | textos de la interfaz en los 5 idiomas |
| `levelup_data.py` | tabla de crecimiento (sin él no recalcula niveles) |
| `eo1_editor_gui.py` | la ventana del editor |
| `herramientas/` | *opcional*: extraer los datos del juego |
| `itemnames.py`, `skillnames.py`, `classnames.py`, `itemstats.py`, `classequip.py`, `skilltree.py`, `portraits/` | *opcional*: datos generados (nombres, árbol, retratos) |

**Clonar y ejecutar**

```bash
git clone https://github.com/erickfar/eo1-save-editor.git
cd eo1-save-editor

python eo1_editor.py                 # ayuda y formato del guardado
python eo1_editor.py list  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py gold  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py bag   "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"

python eo1_editor_gui.py             # ventana (busca los saves solo)
```

**Generar los datos desde la consola** (opcional; sin ellos el editor funciona sin
nombres ni retratos). Ejecuta desde la **raíz del repositorio**, en este orden:

```bash
pip install UnityPy

python herramientas/dump_textlabels.py     # crea textlabels/
python herramientas/gen_itemnames.py       # itemnames.py
python herramientas/gen_skillnames.py      # skillnames.py
python herramientas/gen_classnames.py      # classnames.py
python herramientas/gen_itemstats.py       # itemstats.py
python herramientas/gen_classequip.py      # classequip.py
python herramientas/extract_portraits.py   # crea portraits/
```

El árbol de habilidades (`skilltree.py`) se genera con `gen_skilltree_wiki.py`, que
necesita las páginas `wiki_<clase>.txt` (el extractor con ventana las descarga solo).

**Errores frecuentes**

| Mensaje | Causa y solución |
|---|---|
| `No module named 'i18n'` | Copiaste solo el editor. Copia también `i18n.py` |
| `No module named 'levelup_data'` | Falta `levelup_data.py` (los niveles no se recalculan) |
| `No module named 'UnityPy'` | `pip install UnityPy` (solo para las herramientas) |
| `No module named 'tkinter'` | Python instalado sin Tcl/Tk: reinstálalo marcando esa opción |
| `no encuentro los nombres de objetos (itemnames.py)` | Ejecuta antes `herramientas/gen_itemnames.py` |
| `no encuentro textlabels\...` | Ejecuta antes `herramientas/dump_textlabels.py` |

La interfaz busca por defecto los guardados en
`%APPDATA%\SEGA\EOHD\Steam\<steamid>\`.

## Aviso importante sobre los datos del juego

Ni este repositorio ni los ejecutables publicados incluyen recursos propiedad de
ATLUS/SEGA:

- ni retratos ni ilustraciones,
- ni los textos del juego (nombres de objetos, descripciones),
- ni las tablas maestras extraídas,
- ni volcados del ejecutable.

Los ZIP de la Release contienen **solo el programa**. Si ejecutas el editor sin los
ficheros opcionales `portraits/` o `itemnames.py`, la aplicación sigue funcionando:
simplemente no muestra nombres de objetos ni retratos.

Puedes generar esos datos **para uso personal** a partir de tu propia instalación del
juego con el **extractor** (`EO1HD_Extractor.exe`, incluido en el paquete): una
ventana donde eliges la
carpeta del juego y pulsas *Extraer todo*. También puedes hacerlo a mano con los
scripts de `herramientas/` (el extractor no es más que una ventana que los ejecuta).
Esos ficheros están excluidos en `.gitignore` y no deben publicarse.

## Clave de cifrado

El código incluye la clave que el juego usa para cifrar sus guardados. Se trata de un
secreto interno del juego, no de un sistema anticopia. Si publicas un fork, valora
pedir al usuario que introduzca la clave él mismo.

## Licencia

MIT para el código original. Ver `LICENSE`. Esta licencia no cubre ningún recurso de
ATLUS/SEGA.
