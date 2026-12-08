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

Todas las herramientas se ejecutan desde la carpeta donde quieras dejar los datos
(por ejemplo, junto al ejecutable del editor).

| Comando | Qué genera |
|---|---|
| `python dump_textlabels.py [carpeta_juego]` | `textlabels/` (textos del juego) |
| `python extract_portraits.py [carpeta_juego]` | `portraits/` (retratos) |
| `python gen_itemnames.py` | `itemnames.py` (nombres de objetos) |
| `python gen_skillnames.py` | `skillnames.py` (habilidades y descripciones) |
| `python gen_classnames.py` | `classnames.py` (nombres de clase) |
| `python gen_itemstats.py` | `itemstats.py` (bonus de cada objeto) |
| `python gen_classequip.py` | `classequip.py` (qué equipa cada clase) |
| `python gen_skilltree_wiki.py` | `skilltree.py` (requisitos) |

`dump_textlabels.py` y `extract_portraits.py` aceptan la carpeta del juego como
argumento; si no la pasas, la buscan en las rutas típicas de Steam.

`gen_skilltree_wiki.py` necesita las páginas `wiki_<clase>.txt` en la carpeta
actual. Se descargan de la wiki con `parse_wiki_skills.py`.

## Auditoría antes de publicar

```bash
python revisar_publicacion.py
```

Comprueba que el repositorio, los ZIP de la Release y los ejecutables no lleven
datos del juego, que las traducciones estén completas y que los README estén al
día. Devuelve 0 si todo está correcto.
