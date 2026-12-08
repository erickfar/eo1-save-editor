# EO1HD Save Editor

**Etrian Odyssey HD**(PC / Steam) 세이브 에디터입니다.

[Español](README.es.md) · [English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · **한국어**

> **비공식 프로젝트입니다.** ATLUS 및 SEGA와 아무런 관련이 없으며, 승인받지도 않았습니다.
> "Etrian Odyssey"는 각 권리자의 상표입니다.

## 다운로드

실행 파일은 **[Releases](../../releases/latest)** 페이지에 있습니다.

| 파일 | 용도 |
|---|---|
| **`EO1HD_SaveEditor_portable.zip`** | **한 번만 다운로드**: 편집기와 추출기 |

저장소를 clone 하거나 명령줄을 쓸 필요가 **없으며**, *Packages* 에서 받을 것도
없습니다. 여기의 소스 코드는 수정하거나 Python 으로 실행하려는 분을 위한 것입니다
([사용 방법](#사용-방법)).

## 기능

- 세이브 파일 복호화 및 재암호화(AES-128-CBC).
- 골드, 길드 이름, 캐릭터 이름 및 클래스 편집.
- HP, TP 및 5개 능력치 편집.
- 레벨 변경 시 HP/TP/능력치와 스킬 포인트를 **자동 재계산**.
- **장비 편집기**: 소지품에서 무기와 방어구 3칸을 바꾸고, 변경 전후 능력치를
  비교할 수 있습니다.
- 길드 창고(60칸) 편집기와 아이템 목록.
- 게임 일러스트를 사용한 캐릭터 미리보기.
- **스킬 탭**: 클래스별 스킬 트리(이름과 설명 포함), 행별 증감 버튼,
  선행 스킬 잠금, 레벨을 낮출 때 초과 스킬 포인트 자동 조정.
- **스페인어, 영어, 일본어, 중국어(간체), 한국어 UI** 지원(즉시 전환 가능).

## 요구 사항

- Python 3.10 이상(소스에서 실행하는 경우).
- **정품** 게임: 이 도구는 **본인의** 세이브 파일만 읽고 씁니다.

## 사용 방법


### 포터블 버전 사용 (일반적인 방법)

1. **`EO1HD_SaveEditor_portable.zip`** 을 내려받아 압축을 풉니다 (모두 같은 폴더).
2. 안에 있는 **`EO1HD_Extractor.exe`** 를 실행합니다.
   - 게임 폴더는 자동으로 찾습니다 (없으면 "찾아보기…"로 선택).
   - **"모두 추출"** 을 누르고 1~2분 기다립니다.
3. **`EO1HD_SaveEditor.exe`** 를 엽니다.

```
EO1HD_SaveEditor.exe        편집기
EO1HD_Extractor.exe         데이터 생성 (처음 한 번만)
_internal\                  편집기에만 포함
textlabels\  portraits\     추출기가 생성
itemnames.py skillnames.py classnames.py itemstats.py classequip.py skilltree.py
```

데이터가 없으면 편집기가 시작할 때 알려 주고 **"추출기 열기"** 를 제공합니다.
추출기의 각 버튼으로 한 단계만 다시 실행할 수도 있습니다.

### 소스에서 실행하는 경우 (고급)

**요구 사항**

- **Python 3.10 이상**, Tcl/Tk 포함(Windows 설치 프로그램에 포함).
- 편집기 자체에는 추가 라이브러리가 **필요 없습니다**.
- 데이터 추출에만: `pip install UnityPy`.

**필요한 파일** (앞의 4개는 필수. 하나만 복사하면 `ModuleNotFoundError`)

| 파일 | 역할 |
|---|---|
| `eo1_editor.py` | 핵심: 암호화, 세이브, 장비, 레벨, 명령줄 |
| `i18n.py` | 5개 언어 UI 텍스트 |
| `levelup_data.py` | 성장표 (없으면 레벨 재계산 불가) |
| `eo1_editor_gui.py` | 편집기 창 |
| `herramientas/` | 선택: 게임 데이터 추출 |

**받아서 실행**

```bash
git clone https://github.com/erickfar/eo1-save-editor.git
cd eo1-save-editor

python eo1_editor.py                 # 도움말 및 세이브 형식
python eo1_editor.py list  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py gold  "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"
python eo1_editor.py bag   "%APPDATA%\SEGA\EOHD\Steam\<SteamID64>\EOHD_game01.bin"

python eo1_editor_gui.py             # 창 (세이브 자동 검색)
```

**명령줄에서 데이터 생성** (선택). 저장소 **루트**에서 순서대로:

```bash
pip install UnityPy
python herramientas/dump_textlabels.py
python herramientas/gen_itemnames.py
python herramientas/gen_skillnames.py
python herramientas/gen_classnames.py
python herramientas/gen_itemstats.py
python herramientas/gen_classequip.py
python herramientas/extract_portraits.py
python herramientas/gen_skilltree_wiki.py   # wiki_<class>.txt 필요
```

**자주 나는 오류**

| 메시지 | 해결 |
|---|---|
| `No module named 'i18n'` | `i18n.py` 도 복사 |
| `No module named 'levelup_data'` | `levelup_data.py` 도 복사 |
| `No module named 'UnityPy'` | `pip install UnityPy` (도구 전용) |
| `No module named 'tkinter'` | Tcl/Tk 포함 Python 재설치 |
| `no encuentro los nombres de objetos` | 먼저 `gen_itemnames.py` |
| `no encuentro textlabels\...` | 먼저 `dump_textlabels.py` |

인터페이스는 기본적으로 `%APPDATA%\SEGA\EOHD\Steam\<steamid>\` 에서 세이브를 찾습니다.
## 게임 데이터에 대한 중요 안내

이 저장소와 배포되는 실행 파일 모두 ATLUS/SEGA 소유의 자료를 **포함하지 않습니다**. Release 의 ZIP 에는 **프로그램만** 들어 있습니다.

- 일러스트나 초상화 없음,
- 게임 텍스트(아이템 이름, 설명) 없음,
- 추출된 마스터 테이블 없음,
- 실행 파일 덤프 없음.

선택 사항인 `portraits/` 또는 `itemnames.py`가 없어도 프로그램은 정상 동작합니다
(아이템 이름과 초상화가 표시되지 않을 뿐입니다).

해당 데이터는 본인의 게임 설치에서 **개인 사용 목적으로** 생성할 수 있습니다
(`herramientas/` 참고). `.gitignore`에서 제외되어 있으며 공개해서는 안 됩니다.

## 암호화 키

코드에는 게임이 세이브를 암호화할 때 사용하는 키가 포함되어 있습니다. 이는 게임 내부
비밀이며 복사 방지 장치가 아닙니다. 포크를 공개할 경우 사용자가 직접 키를 입력하는
방식을 권장합니다.

## 라이선스

원본 코드는 MIT 라이선스입니다. `LICENSE`를 참고하세요. 이 라이선스는 ATLUS/SEGA의
어떤 자료에도 적용되지 않습니다.
