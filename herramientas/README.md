# herramientas/

Scripts que generan, **a partir de tu propia instalación del juego**, los datos que
este repositorio no incluye.

No contienen ningún recurso de ATLUS/SEGA: solo código que lee los archivos
instalados en tu PC. El resultado es para **uso personal** y está excluido en
`.gitignore`.

## Requisitos

```bash
pip install UnityPy
```

## Forma fácil: el extractor

Si solo quieres usar el editor, descarga `EO1HD_SaveEditor_portable.zip` de la
página de *Releases*: incluye `EO1HD_Extractor.exe`, una ventana que ejecuta todos
estos scripts en orden (textos, retratos, nombres, equipo y árbol de habilidades).

## Uso manual

Ejecuta las herramientas **desde la raíz del repositorio** (donde están
`eo1_editor.py` y `itemnames.py`), en este orden:

```bash
pip install UnityPy                       # solo para textos y retratos

python herramientas/dump_textlabels.py    # textlabels/
python herramientas/gen_itemnames.py      # itemnames.py
python herramientas/gen_skillnames.py     # skillnames.py
python herramientas/gen_classnames.py     # classnames.py
python herramientas/gen_itemstats.py      # itemstats.py
python herramientas/gen_classequip.py     # classequip.py
python herramientas/extract_portraits.py  # portraits/
python herramientas/gen_skilltree_wiki.py # skilltree.py (necesita wiki_<clase>.txt)
```

Los datos se escriben en la carpeta actual. Cada herramienta comprueba lo que
necesita y avisa si falta el paso anterior (`itemnames.py`, `textlabels/`, …).

| Comando | Qué genera |
|---|---|
| `dump_textlabels.py [carpeta_juego]` | `textlabels/` (textos del juego) |
| `extract_portraits.py [carpeta_juego]` | `portraits/` (retratos) |
| `gen_itemnames.py` | `itemnames.py` (nombres de objetos) |
| `gen_skillnames.py` | `skillnames.py` (habilidades y descripciones) |
| `gen_classnames.py` | `classnames.py` (nombres de clase) |
| `gen_itemstats.py` | `itemstats.py` (bonus de cada objeto) |
| `gen_classequip.py` | `classequip.py` (qué equipa cada clase) |
| `gen_skilltree_wiki.py` | `skilltree.py` (requisitos) |

`dump_textlabels.py` y `extract_portraits.py` aceptan la carpeta del juego como
argumento; si no la pasas, la buscan en las rutas típicas de Steam.

`gen_skilltree_wiki.py` necesita las páginas `wiki_<clase>.txt` en la carpeta
actual. El extractor con ventana las descarga solo; desde la consola puedes
guardarlas a mano antes de ejecutarlo.

## Auditoría antes de publicar

```bash
python revisar_publicacion.py
```

Comprueba que el repositorio, los ZIP de la Release y los ejecutables no lleven
datos del juego, que las traducciones estén completas y que los README estén al
día. Devuelve 0 si todo está correcto.
