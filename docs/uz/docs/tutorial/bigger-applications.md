# Katta ilovani bir neçta faylga ajratiş { #bigger-applications-multiple-files }

Ilova yoki web API kattalaşgan sari butun kodni bitta faylda saqlaş kamdan-kam holatda qulay böladi.

**FastAPI** ilovani özingizga mos tarzda qismlarga ajratiş uçun qulay vosita beradi.

/// note | Eslatma

Flask bilan işlagan bölsangiz, bu vosita undagi Blueprints ga öxşaydi.

///

## Loyiha tuzilişiga misol { #an-example-file-structure }

Deylik, fayllar quyidagiça joylaşgan:

```
.
├── app
│   ├── __init__.py
│   ├── main.py
│   ├── dependencies.py
│   └── routers
│   │   ├── __init__.py
│   │   ├── items.py
│   │   └── users.py
│   └── internal
│       ├── __init__.py
│       └── admin.py
```

/// tip | Maslahat

Har bir katalog va içki katalogda bittadan `__init__.py` fayli bor.

Şu tuziliş kodni bir fayldan boşqasiga import qiliş imkonini beradi.

Masalan, `app/main.py` içida şunday yozsa böladi:

```
from app.routers import items
```

///

* Butun ilova `app` katalogida. Undagi böş `app/__init__.py` tufayli katalog Python modullarini birlaştiradigan `app` nomli *package* hisoblanadi.
* `app/main.py` şu package içida (ya’ni `__init__.py` bor katalogda) joylaşgan. Modulning töliq nomi — `app.main`.
* `app/dependencies.py` ham `app/main.py` kabi modul. Uning nomi — `app.dependencies`.
* `app/routers/` katalogining öz `__init__.py` fayli bor. Demak, u `app.routers` nomli *subpackage*.
* `app/routers/items.py` fayli `app/routers/` içida joylaşgan. Şu sababli bu submodule ning nomi `app.routers.items`.
* Xuddi şunday, `app/routers/users.py` yana bir submodule — `app.routers.users`.
* `app/internal/` ning ham öz `__init__.py` fayli bor. Bu `app.internal` nomli subpackage.
* `app/internal/admin.py` fayli esa `app.internal.admin` submodule i.

<img src="/img/tutorial/bigger-applications/package.drawio.svg">

Öşa fayl tuzilişi izohlar bilan:

```bash
.
├── app                  # "app" is a Python package
│   ├── __init__.py      # this file makes "app" a "Python package"
│   ├── main.py          # "main" module, e.g. import app.main
│   ├── dependencies.py  # "dependencies" module, e.g. import app.dependencies
│   └── routers          # "routers" is a "Python subpackage"
│   │   ├── __init__.py  # makes "routers" a "Python subpackage"
│   │   ├── items.py     # "items" submodule, e.g. import app.routers.items
│   │   └── users.py     # "users" submodule, e.g. import app.routers.users
│   └── internal         # "internal" is a "Python subpackage"
│       ├── __init__.py  # makes "internal" a "Python subpackage"
│       └── admin.py     # "admin" submodule, e.g. import app.internal.admin
```

## `APIRouter` { #apirouter }

Faraz qiling, foydalanuvçilarga oid kodni `/app/routers/users.py` moduliga joylaştirdingiz.

Kodni tartibli saqlaş uçun foydalanuvçilarga tegişli *path operation* larni alohida faylga yiğmoqçisiz.

Ular baribir bitta **FastAPI** ilovasiga va ayni Python package ga tegişli.

Şu modulning *path operation* larini `APIRouter` yordamida yaratiş mumkin.

### `APIRouter` ni import qiliş { #import-apirouter }

`FastAPI` class i bilan qilganingiz kabi, `APIRouter` ni import qilib, undan obyekt yarating:

{* ../../docs_src/bigger_applications/app/routers/users.py hl[1,3] title["app/routers/users.py"] *}

### `APIRouter` bilan *path operation* yoziş { #path-operations-with-apirouter }

Endi şu obyekt orqali *path operation* larni e’lon qiling.

Uni `FastAPI` bilan işlagandagi kabi işlatasiz:

{* ../../docs_src/bigger_applications/app/routers/users.py hl[6,11,16] title["app/routers/users.py"] *}

`APIRouter` ni kiçik `FastAPI` deb tasavvur qiliş mumkin.

Path operation lar uçun öşa sozlamalar mavjud.

Masalan, `parameters`, `responses`, `dependencies` va `tags` dan foydalana olasiz.

/// tip | Maslahat

Misolda özgaruvçini `router` deb atadik. Unga istalgan nomni berişingiz mumkin.

///

Keyin bu `APIRouter` ni asosiy `FastAPI` ilovasiga qöşamiz. Avval dependency lar va yana bitta `APIRouter` bilan tanişaylik.

## Dependency lar { #dependencies }

Ayrim dependency lar ilovaning bir neçta joyida kerak böladi.

Ularni alohida `dependencies` moduliga (`app/dependencies.py`) joylaştiramiz.

Misol uçun maxsus `X-Token` header ni öqiydigan sodda dependency yozamiz:

{* ../../docs_src/bigger_applications/app/dependencies.py hl[3,6:8] title["app/dependencies.py"] *}

/// tip | Maslahat

Misol tuşunarli bölişi uçun header nomini özimiz öylab topdik.

Amaliy loyihada FastAPI tarkibidagi [xavfsizlik vositalaridan](security/index.md) foydalangan ma’qul.

///

## `APIRouter` bilan yana bir modul { #another-module-with-apirouter }

Deylik, ilovadagi elementlar (“items”) bilan işlaydigan endpoint lar `app/routers/items.py` modulida joylaşgan.

Quyidagi manzillar uçun *path operation* bor:

* `/items/`
* `/items/{item_id}`

Tuzilişi `app/routers/users.py` bilan bir xil.

Bu safar takrorlanadigan kodni qisqartiriş mumkin.

Moduldagi barça *path operation* lar uçun quyidagi sozlamalar umumiy:

* Path uçun `prefix` — `/items`.
* `tags` röyxatida bitta `items` tag i bor.
* Qöşimça `responses`.
* `dependencies` — barçasiga avval yozgan `X-Token` dependency si kerak.

Bularni har bir *path operation* da qayta yoziş örniga `APIRouter` da bir marta belgilaymiz.

{* ../../docs_src/bigger_applications/app/routers/items.py hl[5:10,16,21] title["app/routers/items.py"] *}

Har bir *path operation* ning yöli quyidagi misoldagi kabi `/` bilan boşlanadi:

```Python hl_lines="1"
@router.get("/{item_id}")
async def read_item(item_id: str): ...
```

Şuning uçun prefiks oxiriga `/` qöyilmaydi.

Misolimizda prefiks — `/items`.

Router içidagi barça *path operation* larga qöllanadigan `tags` röyxati va qöşimça `responses` ni ham körsatiş mumkin.

Router ga `dependencies` röyxatini bersangiz, u barça *path operation* larga qöllanadi. Ulardan biriga request kelganida röyxatdagi dependency lar bajariladi.

/// tip | Maslahat

[Decorator da berilgan dependency lar](dependencies/dependencies-in-path-operation-decorators.md) kabi, bularning qiymati ham *path operation function* ga uzatilmaydi.

///

Natijada elementlar uçun quyidagi manzillar hosil böladi:

* `/items/`
* `/items/{item_id}`

Biz aynan şu manzillarni közlagan edik.

* Ikkalasining tag lar röyxatida bitta `"items"` satri böladi.
    * OpenAPI asosida yaratiladigan interaktiv hujjatlarda şu tag lar yordamida operation lar guruhlanadi.
* Ikkalasining hujjatlarida ham oldindan körsatgan `responses` paydo böladi.
* Har bir *path operation* dan oldin `dependencies` röyxatidagi amallar bajariladi.
    * Muayyan *path operation* ga yana dependency qöşsangiz, **u ham bajariladi**.
    * Avval router dependency lari, keyin [decorator içidagi `dependencies`](dependencies/dependencies-in-path-operation-decorators.md), söng funksiya parametrlaridagi odatiy dependency lar bajariladi.
    * [`scopes` bilan `Security` dependency larini](../advanced/security/oauth2-scopes.md) ham qöşiş mumkin.

/// tip | Maslahat

Masalan, `APIRouter` ga `dependencies` berib, butun *path operation* guruhi uçun authentication talab qiliş mumkin. Uni har biriga alohida qöşib çiqiş şart emas.

///

/// tip | Maslahat

**FastAPI** dagi `prefix`, `tags`, `responses` va `dependencies` parametrlari bir xil kodni takrorlamaslik uçun xizmat qiladi.

///

### Dependency larni import qiliş { #import-the-dependencies }

Hozirgi kod `app.routers.items` modulida, ya’ni `app/routers/items.py` faylida.

Kerakli dependency funksiyasi esa `app.dependencies` modulida — `app/dependencies.py` faylida.

Uni `..` bilan relative import orqali olamiz:

{* ../../docs_src/bigger_applications/app/routers/items.py hl[3] title["app/routers/items.py"] *}

#### Relative import qanday işlaydi? { #how-relative-imports-work }

/// tip | Maslahat

Python import qoidalari sizga taniş bölsa, keyingi bölimga ötişingiz mumkin.

///

Quyidagi kabi bitta nuqta (`.`) yozilsa:

```Python
from .dependencies import get_token_header
```

Python quyidagi qadamlarni bajaradi:

* Joriy modul (`app/routers/items.py`) joylaşgan package dan, ya’ni `app/routers/` katalogidan boşlaydi.
* Şu yerdan `dependencies` modulini (ya’ni `app/routers/dependencies.py` degan faylni) qidiradi.
* Söng undan `get_token_header` funksiyasini import qiladi.

Ammo bunday fayl yöq: bizning dependency lar `app/dependencies.py` da.

Ilovaning fayl tuzilişini eslang:

<img src="/img/tutorial/bigger-applications/package.drawio.svg">

---

Quyidagidek ikkita nuqta (`..`) yozilsa:

```Python
from ..dependencies import get_token_header
```

Python quyidagiça iş tutadi:

* Joriy modul (`app/routers/items.py`) joylaşgan package dan, ya’ni `app/routers/` katalogidan boşlaydi.
* Bir poğona yuqoridagi package ga (`app/` katalogiga) ötadi.
* Öşa yerdan `dependencies` modulini (`app/dependencies.py` faylini) topadi.
* Söng undan `get_token_header` funksiyasini import qiladi.

Bu import töğri işlaydi! 🎉

---

Uçta nuqta (`...`) işlatib köraylik:

```Python
from ...dependencies import get_token_header
```

Bunda Python quyidagi manzilni izlaydi:

* Joriy modul (`app/routers/items.py`) joylaşgan package dan, ya’ni `app/routers/` katalogidan boşlaydi.
* Bir poğona yuqoridagi package ga (`app/` katalogiga) ötadi.
* Yana bir poğona yuqoridagi package ga ötmoqçi böladi. Lekin `app` eng yuqori package, uning ustida boşqa package yöq. 😱
* Öşa yerdan `dependencies` modulini (`app/dependencies.py` faylini) topadi.
* Söng undan `get_token_header` funksiyasini import qiladi.

Bu import `app/` dan yuqorida yana öz `__init__.py` fayli bor package bölişini talab qiladi. Misolimizda u yöq, demak xato kelib çiqadi. 🚨

Endi relative import qanday işlaşini bilasiz. Undan tuzilişi murakkab ilovalarda ham foydalanişingiz mumkin. 🤓

### Alohida `tags`, `responses` va `dependencies` qöşiş { #add-some-custom-tags-responses-and-dependencies }

`/items` prefiksi va `tags=["items"]` allaqaçon `APIRouter` da belgilangan. Ularni har bir *path operation* da takrorlamaymiz.

Muayyan *path operation* ga esa yana _qöşimça_ `tags` yoki faqat unga tegişli `responses` beriş mumkin:

{* ../../docs_src/bigger_applications/app/routers/items.py hl[30:31] title["app/routers/items.py"] *}

/// tip | Maslahat

Oxirgi path operation ning tag lari birlaşib, `["items", "custom"]` böladi.

Hujjatlarida ham ikkala javob körinadi: biri `404`, ikkinçisi `403` uçun.

///

## Asosiy `FastAPI` ilovasi { #the-main-fastapi }

Endi `app/main.py` moduliga ötamiz.

`FastAPI` class ini şu yerda import qilib işlatasiz.

Ilovaning barça qismlarini birlaştiradigan asosiy fayl şu böladi.

Asosiy mantiq tegişli modullarga ajratilgani uçun bu fayl sodda bölib qoladi.

### `FastAPI` ni import qiliş { #import-fastapi }

Odatdagidek, `FastAPI` ni import qiling va undan obyekt yarating.

[Global dependency lar](dependencies/global-dependencies.md) ham e’lon qila olasiz. Ular har bir `APIRouter` ning dependency lari bilan birga qöllanadi:

{* ../../docs_src/bigger_applications/app/main.py hl[1,3,7] title["app/main.py"] *}

### `APIRouter` ni import qiliş { #import-the-apirouter }

Endi `APIRouter` bor submodule larni import qilamiz:

{* ../../docs_src/bigger_applications/app/main.py hl[4:5] title["app/main.py"] *}

`app/routers/users.py` va `app/routers/items.py` bitta `app` package iga tegişli. Şu sababli ularni bitta nuqta (`.`) bilan relative import qila olamiz.

### Bu import qanday işlaydi? { #how-the-importing-works }

Mana bu qatorni olaylik:

```Python
from .routers import items, users
```

Python uni quyidagiça talqin qiladi:

* Joriy modul (`app/main.py`) joylaşgan package dan, ya’ni `app/` katalogidan boşlaydi.
* `routers` subpackage ini (`app/routers/` katalogini) qidiradi.
* Undan `items` (`app/routers/items.py`) va `users` (`app/routers/users.py`) submodule larini import qiladi.

`items` modulining `router` özgaruvçisiga `items.router` orqali murojaat qilasiz. Bu aynan `app/routers/items.py` faylida yaratgan `APIRouter` obyektimiz.

`users` moduli bilan ham xuddi şunday işlaymiz.

Ularni quyidagiça ham import qiliş mumkin:

```Python
from app.routers import items, users
```

/// note | Eslatma

Birinçi usul — *relative import*:

```Python
from .routers import items, users
```

Ikkinçi usul — *absolute import*:

```Python
from app.routers import items, users
```

Python package va modullari haqida [Python ning rasmiy hujjatlarida](https://docs.python.org/3/tutorial/modules.html) batafsil öqing.

///

### Nomlar töqnaşuvining oldini oliş { #avoid-name-collisions }

`items` modulidan faqat `router` özgaruvçisini oliş örniga modulning özini import qilyapmiz.

Sababi `users` modulida ham `router` nomli özgaruvçi bor.

Ularni ketma-ket quyidagiça import qilsak:

```Python
from .routers.items import router
from .routers.users import router
```

`users` dan olingan `router` nomi `items` dan olinganini almaştirib qöyardi. Ikkalasiga bir vaqtda murojaat qila olmas edik.

Bitta faylda ikkalasini ham işlatiş uçun submodule larning özini import qilamiz:

{* ../../docs_src/bigger_applications/app/main.py hl[5] title["app/main.py"] *}

### `users` va `items` router larini ilovaga qöşiş { #include-the-apirouters-for-users-and-items }

`users` va `items` submodule laridagi `router` obyektlarini qöşing:

{* ../../docs_src/bigger_applications/app/main.py hl[10:11] title["app/main.py"] *}

/// note | Eslatma

`users.router` — `app/routers/users.py` faylida joylaşgan `APIRouter`.

`items.router` esa `app/routers/items.py` faylidagi `APIRouter`.

///

Har bir `APIRouter` ni asosiy `FastAPI` ilovasiga `app.include_router()` orqali qöşamiz.

Şu bilan router dagi barça route lar ilovaning qismiga aylanadi.

/// note | Texnik tafsilotlar

Router asosiy ilovaga qöşilganda FastAPI dastlabki `APIRouter` va uning `APIRoute` obyektlarini faol holda saqlaydi.

Demak, `APIRouter` yoki `APIRoute` dan meros olgan öz class laringiz router qöşilgandan keyin ham işlaşda davom etadi.

///

/// tip | Maslahat

Router larni qöşişda unumdorlikdan xavotir olmang.

Bu amal yengil qilib loyihalangan. Har bir request ga qöşimça yuk qöşmaydi.

Şuning uçun unumdorlikka ta’sir qilmaydi. ⚡

///

### `APIRouter` ni qöşayotganda `prefix`, `tags`, `responses` va `dependencies` beriş { #include-an-apirouter-with-a-custom-prefix-tags-responses-and-dependencies }

Tasavvur qiling, taşkilotingiz sizga `app/internal/admin.py` faylini berdi.

Undagi `APIRouter` bir neçta loyihada umumiy işlatiladigan administrator *path operation* larini saqlaydi.

Misolni sodda qoldiramiz. Fayldan boşqa loyihalar ham foydalangani uçun `APIRouter` ning öziga bevosita `prefix`, `dependencies` yoki `tags` qöşa olmaymiz, deylik:

{* ../../docs_src/bigger_applications/app/internal/admin.py hl[3] title["app/internal/admin.py"] *}

Bizning ilovada esa bu router ning barça manzillari `/admin` bilan boşlanişi, loyihadagi `dependencies` orqali himoyalanişi va öz `tags` hamda `responses` qiymatlariga ega bölişi kerak.

Dastlabki `APIRouter` kodini özgartirmasdan, bu parametrlarni `app.include_router()` ga beramiz:

{* ../../docs_src/bigger_applications/app/main.py hl[14:17] title["app/main.py"] *}

Natijada ayni `app/internal/admin.py` faylidan taşkilotdagi boşqa loyihalar ham avvalgidek foydalana oladi.

Bizning ilovada `admin` modulining har bir *path operation* i quyidagilarni oladi:

* `/admin` prefiksi.
* `admin` tag i.
* `get_token_header` dependency si.
* `418` response. 🍵

Bu sozlamalar faqat bizning ilovamizga qöşilgan `APIRouter` ga tegişli.

Masalan, boşqa loyiha aynan şu `APIRouter` bilan boşqa authentication usulini işlata oladi.

### *Path operation* qöşiş { #include-a-path-operation }

*Path operation* ni asosiy `FastAPI` ilovasining öziga ham qöşiş mumkin.

Sinab köraylik 🤷:

{* ../../docs_src/bigger_applications/app/main.py hl[21:23] title["app/main.py"] *}

U `app.include_router()` bilan qöşilgan qolgan *path operation* lar bilan yonma-yon işlaydi.

/// note | Texnik tafsilotlar

**Eslatma**. Bu texnik tafsilotni istasangiz **ötkazib yuborişingiz mumkin**.

---

`APIRouter` larni qöşiş *mount* qilişdan farq qiladi: ular ilovaning qolgan qismi bilan yaxlit işlaydi.

Şu tariqa ularning *path operation* lari umumiy OpenAPI schema va foydalanuvçi interfeyslariga kiradi.

FastAPI dastlabki router va path operation larni faol saqlaydi. Request ni qayta işlaşda va OpenAPI yaratişda router prefikslari, dependency lar, tag lar, response lar va qolgan metadata ni birlaştiradi.

///

## `pyproject.toml` da `entrypoint` ni sozlaş { #configure-the-entrypoint-in-pyproject-toml }

FastAPI ning `app` obyekti `app/main.py` da joylaşgan. Şu sababli `pyproject.toml` faylida `entrypoint` ni quyidagiça körsatasiz:

```toml
[tool.fastapi]
entrypoint = "app.main:app"
```

Bu quyidagi import bilan bir xil:

```python
from app.main import app
```

Endi `fastapi` buyruği ilovangizni qayerdan topişni biladi.

/// note | Eslatma

Fayl yölini buyruqning özida ham beriş mumkin:

```console
$ uv run fastapi dev app/main.py
```

Lekin `fastapi` ni har gal çaqirganda töğri fayl yölini körsatiş kerak böladi.

Bundan taşqari, [VS Code kengaytmasi](../editor-support.md) yoki [FastAPI Cloud](https://fastapicloud.com) kabi vositalar ilovani topa olmasligi mumkin. Şuning uçun `entrypoint` ni `pyproject.toml` faylida körsatiş tavsiya etiladi.

///

## Avtomatik API hujjatlarini tekşiriş { #check-the-automatic-api-docs }

Ilovani işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilida hujjatlarni oçing.

U yerda barça submodule lardan olingan manzillar, ularning prefikslari va tag lari töğri aks etganini körasiz:

<img src="/img/tutorial/bigger-applications/image01.png">

## Bir router ni turli `prefix` bilan bir neçta joyga qöşiş { #include-the-same-router-multiple-times-with-different-prefix }

Ayni router ni turli prefikslar bilan bir neçta marta `.include_router()` orqali qöşiş mumkin.

Masalan, bitta API ni ham `/api/v1`, ham `/api/latest` manzilida taqdim etiş kerak bölsa, şu usul qöl keladi.

Bu murakkabroq holatlarga möljallangan. Zarurat tuğilsa, undan foydalana olasiz.

## Bir `APIRouter` ni boşqasiga qöşiş { #include-an-apirouter-in-another }

`APIRouter` ni `FastAPI` ilovasiga qöşganingiz kabi, uni boşqa `APIRouter` ga ham qöşişingiz mumkin:

```Python
router.include_router(other_router)
```

Buni `router` asosiy `FastAPI` ilovasiga qöşilişidan oldin ham, keyin ham bajara olasiz. Har ikki holatda `other_router` dagi *path operation* lar routing va OpenAPI da qatnaşadi.

Keyinroq router larga qöşiladigan *path operation* lar ham oldindan qilingan şu boğlaniş orqali ilovada körinadi.

/// warning | Texnik tafsilotlar

Router qöşilgandan keyin `router.routes` ni bevosita özgartirmang. FastAPI u bilan jonli aloqani saqlaydi. Dastlabki router va uning route lari routing hamda OpenAPI yaratişda qatnaşişda davom etadi.

Route va router qöşiş uçun hujjatlarda körsatilgan API lardan — path operation decorator lari va `.include_router()` dan foydalaning.

`router.routes` — route ta’riflari va qöşilgan router larni öz içiga olişi mumkin bölgan quyi darajadagi route daraxti. Uni yakuniy path operation larning tekis röyxati deb hisoblamang.

///
