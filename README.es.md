# EO1HD Save Editor

Editor de partidas para **Etrian Odyssey HD** (PC / Steam).

**Español** · [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [한국어](README.ko.md)

> **Proyecto no oficial.** No está afiliado, asociado ni respaldado por ATLUS ni por SEGA.
> "Etrian Odyssey" es una marca registrada de sus respectivos propietarios.

## Descarga

Los ejecutables están en la página de **[Releases](../../releases/latest)**:

| Archivo | Para qué |
|---|---|
| **`EO1HD_SaveEditor_portable.zip`** | el editor |
| **`EO1HD_Extractor.zip`** | genera los datos del juego (solo la primera vez) |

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

1. Descarga y descomprime **`EO1HD_SaveEditor_portable.zip`**.
2. Descarga **`EO1HD_Extractor.zip`** y copia **`EO1HD_Extractor.exe`** dentro de esa
   misma carpeta (es **un único archivo**, no hay que descomprimir nada más).
3. Ejecuta **`EO1HD_Extractor.exe`**:
   - detecta solo la carpeta del juego (si no, elígela con *Examinar…*),
   - pulsa **«Extraer todo»** y espera uno o dos minutos.
4. Abre **`EO1HD_SaveEditor.exe`**.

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

### Si prefieres ejecutarlo desde el código

```bash
python eo1_editor.py list  "<ruta>/EOHD_game01.bin"
python eo1_editor.py gold  "<ruta>/EOHD_game01.bin"
python eo1_editor.py bag   "<ruta>/EOHD_game01.bin"

python eo1_editor_gui.py            # interfaz gráfica
```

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
juego con el **extractor** (`EO1HD_Extractor.zip`): una ventana donde eliges la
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
