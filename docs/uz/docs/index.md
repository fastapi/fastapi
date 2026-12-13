---
include_yaml:
  sponsors: data/sponsors.yml
---

# FastAPI { #fastapi }

<style>
.md-content .md-typeset h1 { display: none; }
</style>

<p align="center">
  <a href="https://fastapi.tiangolo.com/uz"><img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" alt="FastAPI"></a>
</p>
<p align="center">
    <em>FastAPI — tez işlaydigan framework. Uni örganiş oson. U bilan kam kod yozib, production uçun tayyor ilovalarni tez yaratiş mumkin.</em>
</p>
<p align="center">
<a href="https://github.com/fastapi/fastapi/actions?query=workflow%3ATest+event%3Apush+branch%3Amaster">
    <img src="https://github.com/fastapi/fastapi/actions/workflows/test.yml/badge.svg?event=push&branch=master" alt="Test">
</a>
<a href="https://coverage-badge.samuelcolvin.workers.dev/redirect/fastapi/fastapi">
    <img src="https://coverage-badge.samuelcolvin.workers.dev/fastapi/fastapi.svg" alt="Test qamrovi">
</a>
<a href="https://pypi.org/project/fastapi">
    <img src="https://img.shields.io/pypi/v/fastapi?color=%2334D058&label=pypi%20package" alt="Paket versiyasi">
</a>
<a href="https://pypi.org/project/fastapi">
    <img src="https://img.shields.io/pypi/pyversions/fastapi.svg?color=%2334D058" alt="Qöllab-quvvatlanadigan Python versiyalari">
</a>
</p>

---

**Hujjatlar**: [https://fastapi.tiangolo.com](https://fastapi.tiangolo.com/uz)

**Manba kodi**: [https://github.com/fastapi/fastapi](https://github.com/fastapi/fastapi)

---

FastAPI — Python bilan API yaratiş uçun zamonaviy va tezkor web framework. U Python tilidagi standart type hint, ya’ni qiymatning kutilgan tipini körsatuvçi yozuvlarga asoslanadi.

<!-- agent-banner -->

Asosiy imkoniyatlari:

* **Tez işlaydi**. Starlette va Pydantic tufayli unumdorligi **NodeJS** va **Go** bilan bir darajada. [Python uçun eng tezkor frameworklardan biri](#performance).
* **Tez kod yozasiz**. Yangi imkoniyatlarni işlab çiqiş tezligi taxminan 200–300% ga oşadi. *
* **Xatolar kamayadi**. Dasturçi yöl qöyadigan xatolar taxminan 40% ga kamayadi. *
* **Muharrir yordam beradi**. Kod yozayotganda deyarli hamma joyda <dfn title="auto-complete, autocompletion yoki IntelliSense deb ham ataladi">completion</dfn> taklif qilinadi. Xato qidirişga kamroq vaqt ketadi.
* **Örganiş oson**. FastAPI ni örganiş ham, işlatiş ham qulay. Hujjat öqişga kamroq vaqt sarflaysiz.
* **Kod ixçam**. Bir xil kodni takrorlaş kamayadi. Parametrni bir marta e’lon qilib, bir neçta imkoniyatdan foydalanasiz. Xatolar ham kamayadi.
* **Işonçli**. Kod production uçun tayyor böladi, interaktiv hujjatlar esa avtomatik yaratiladi.
* **Standartlarga asoslangan**. API uçun oçiq standartlar — [OpenAPI](https://github.com/OAI/OpenAPI-Specification) (ilgarigi nomi Swagger) va [JSON Schema](https://json-schema.org/) bilan töliq mos.

<small>* Bu taxminlar production ilovalarini yaratuvçi içki dasturçilar jamoasi ötkazgan sinovlarga asoslangan.</small>

## Homiylar { #sponsors }

<!-- sponsors -->

### Boş homiy { #keystone-sponsor }

<div class="fastapi-sponsors fastapi-sponsors--keystone">
{% for sponsor in sponsors.keystone -%}
<a class="fastapi-sponsors__card fastapi-sponsors__card--keystone" href="{{ sponsor.url }}" title="{{ sponsor.title }}"><img class="fastapi-sponsors__banner" src="{{ sponsor.img }}" alt="{{ sponsor.title }}"></a>
{% endfor -%}
</div>

### Oltin darajadagi homiylar { #gold-sponsors }

<div class="fastapi-sponsors fastapi-sponsors--gold">
{% for sponsor in sponsors.gold -%}
<a class="fastapi-sponsors__card fastapi-sponsors__card--gold" href="{{ sponsor.url }}" title="{{ sponsor.title }}"><img class="fastapi-sponsors__banner" src="{{ sponsor.img }}" alt="{{ sponsor.title }}" loading="lazy"></a>
{% endfor -%}
</div>

### Kumuş darajadagi homiylar { #silver-sponsors }

<div class="fastapi-sponsors fastapi-sponsors--silver">
{% for sponsor in sponsors.silver -%}
<a class="fastapi-sponsors__card fastapi-sponsors__card--silver" href="{{ sponsor.url }}" title="{{ sponsor.title }}"><img class="fastapi-sponsors__banner" src="{{ sponsor.img }}" alt="{{ sponsor.title }}" loading="lazy"></a>
{% endfor %}
</div>

<!-- /sponsors -->

[Boşqa homiylar](https://fastapi.tiangolo.com/uz/fastapi-people/#sponsors)

## FastAPI haqida fikrlar { #opinions }

<!-- only-mkdocs -->
<div class="fastapi-opinions" data-fastapi-opinions>
  <div class="fastapi-opinions__tabs" role="tablist" aria-label="FastAPI dan foydalanadigan kompaniyalar">
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-microsoft" aria-controls="fo-panel-microsoft" aria-selected="true" tabindex="0">
      <span class="fastapi-opinions__mark"><img src="/img/logos/microsoft.svg" alt="Microsoft" loading="lazy"></span>
    </button>
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-uber" aria-controls="fo-panel-uber" aria-selected="false" tabindex="-1">
      <span class="fastapi-opinions__mark"><img src="/img/logos/uber.svg" alt="Uber" loading="lazy"></span>
    </button>
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-netflix" aria-controls="fo-panel-netflix" aria-selected="false" tabindex="-1">
      <span class="fastapi-opinions__mark"><img src="/img/logos/netflix.svg" alt="Netflix" loading="lazy"></span>
    </button>
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-cisco" aria-controls="fo-panel-cisco" aria-selected="false" tabindex="-1">
      <span class="fastapi-opinions__mark"><img src="/img/logos/cisco.svg" alt="Cisco" loading="lazy"></span>
    </button>
  </div>

  <div class="fastapi-opinions__panel" id="fo-panel-microsoft" role="tabpanel" aria-labelledby="fo-tab-microsoft" tabindex="0">
    <blockquote class="fastapi-opinions__quote">“Şu kunlarda <strong>FastAPI</strong> dan köp foydalanyapman. <strong>Microsoft</strong> dagi jamoamning barça <strong>ML xizmatlari</strong> uçun uni işlatişni reja qilyapman. Bu xizmatlarning ayrimlari <strong>Windows</strong> ning asosiy mahsulotiga va ba’zi <strong>Office</strong> mahsulotlariga qöşilyapti.”</blockquote>
    <div class="fastapi-opinions__attr">— Kabir Khan, <strong>Microsoft</strong> <a href="https://github.com/fastapi/fastapi/pull/26">(manba)</a></div>
  </div>
  <div class="fastapi-opinions__panel" id="fo-panel-uber" role="tabpanel" aria-labelledby="fo-tab-uber" tabindex="0" hidden>
    <blockquote class="fastapi-opinions__quote">“<strong>FastAPI</strong> kutubxonasi yordamida <strong>REST</strong> server işga tuşirdik. Unga request yuborib, modelning <strong>başoratlarini</strong> oliş mumkin.” <em>[Ludwig uçun]</em></blockquote>
    <div class="fastapi-opinions__attr">— Piero Molino, Yaroslav Dudin, Sai Sumanth Miryala, <strong>Uber</strong> <a href="https://www.uber.com/us/en/blog/ludwig-v0-2/">(manba)</a></div>
  </div>
  <div class="fastapi-opinions__panel" id="fo-panel-netflix" role="tabpanel" aria-labelledby="fo-tab-netflix" tabindex="0" hidden>
    <blockquote class="fastapi-opinions__quote">“<strong>Netflix</strong> inqirozli vaziyatlarni boşqariş uçun yaratgan <strong>Dispatch</strong> orchestration framework kodini oçiq e’lon qilişdan mamnun!” <em>[FastAPI bilan yaratilgan]</em></blockquote>
    <div class="fastapi-opinions__attr">— Kevin Glisson, Marc Vilanova, Forest Monsen, <strong>Netflix</strong> <a href="https://netflixtechblog.com/introducing-dispatch-da4b8a2a8072">(manba)</a></div>
  </div>
  <div class="fastapi-opinions__panel" id="fo-panel-cisco" role="tabpanel" aria-labelledby="fo-tab-cisco" tabindex="0" hidden>
    <blockquote class="fastapi-opinions__quote">“Python bilan production uçun API yaratmoqçi bölganlarga <strong>FastAPI</strong> ni tavsiya qilaman. U <strong>puxta loyihalangan</strong>, undan <strong>foydalaniş oson</strong> va uni <strong>kengaytiriş qulay</strong>. FastAPI bizning API-first strategiyamizda <strong>asosiy örinlardan birini</strong> egalladi.”</blockquote>
    <div class="fastapi-opinions__attr">— Deon Pillsbury, <strong>Cisco</strong> <a href="https://www.linkedin.com/posts/deonpillsbury_cisco-cx-python-activity-6963242628536487936-trAp/">(manba)</a></div>
  </div>
</div>
<!-- /only-mkdocs -->

<div class="only-github" markdown="1">

“_[...] Şu kunlarda **FastAPI** dan köp foydalanyapman. [...] **Microsoft** dagi jamoamning barça **ML xizmatlari** uçun uni işlatişni reja qilyapman. Bu xizmatlarning ayrimlari **Windows** ning asosiy mahsulotiga va ba’zi **Office** mahsulotlariga qöşilyapti._”

<div style="text-align: right; margin-right: 10%;">Kabir Khan - <strong>Microsoft</strong> <a href="https://github.com/fastapi/fastapi/pull/26"><small>(manba)</small></a></div>

---

“_**FastAPI** kutubxonasi yordamida **REST** server işga tuşirdik. Unga request yuborib, modelning **başoratlarini** oliş mumkin. [Ludwig uçun]_”

<div style="text-align: right; margin-right: 10%;">Piero Molino, Yaroslav Dudin va Sai Sumanth Miryala - <strong>Uber</strong> <a href="https://www.uber.com/us/en/blog/ludwig-v0-2/"><small>(manba)</small></a></div>

---

“_**Netflix** inqirozli vaziyatlarni boşqariş uçun yaratgan **Dispatch** orchestration framework kodini oçiq e’lon qilişdan mamnun! [**FastAPI** bilan yaratilgan]_”

<div style="text-align: right; margin-right: 10%;">Kevin Glisson, Marc Vilanova, Forest Monsen - <strong>Netflix</strong> <a href="https://netflixtechblog.com/introducing-dispatch-da4b8a2a8072"><small>(manba)</small></a></div>

---

“_Python bilan production uçun API yaratmoqçi bölganlarga **FastAPI** ni tavsiya qilaman. U **puxta loyihalangan**, undan **foydalaniş oson** va uni **kengaytiriş qulay**. FastAPI bizning API-first strategiyamizda **asosiy örinlardan birini** egalladi. Virtual TAC Engineer kabi qator xizmat va avtomatlaştirilgan tizimlarimiz unga tayanadi._”

<div style="text-align: right; margin-right: 10%;">Deon Pillsbury - <strong>Cisco</strong> <a href="https://www.linkedin.com/posts/deonpillsbury_cisco-cx-python-activity-6963242628536487936-trAp/"><small>(manba)</small></a></div>

---

</div>

## FastAPI haqida qisqa hujjatli film { #fastapi-mini-documentary }

2025-yil oxirida [FastAPI haqida qisqa hujjatli film](https://www.youtube.com/watch?v=mpR8ngthqiE) çiqdi. Uni onlayn tomoşa qilişingiz mumkin:

<a class="fastapi-feature-banner" href="https://www.youtube.com/watch?v=mpR8ngthqiE"><img src="https://fastapi.tiangolo.com/img/fastapi-documentary.jpg" alt="FastAPI haqida qisqa hujjatli film"></a>

## **Typer** — CLI ilovalari uçun FastAPI { #typer-the-fastapi-of-clis }

<a href="https://typer.tiangolo.com"><img src="https://typer.tiangolo.com/img/logo-margin/logo-margin-vector.svg" style="width: 20%;"></a>

Agar web API örniga terminalda işlaydigan <abbr title="Command Line Interface">CLI</abbr> ilovasi yaratayotgan bölsangiz, [**Typer**](https://typer.tiangolo.com/) bilan tanişing.

**Typer** — FastAPI ning kiçik ukasi. Uning maqsadi — **CLI ilovalari uçun FastAPI** böliş. ⌨️ 🚀

## Talablar { #requirements }

FastAPI quyidagi loyihalarga tayanadi:

* [Starlette](https://starlette.dev/) — web qismi uçun.
* [Pydantic](https://pydantic.dev/docs/) — ma’lumotlar bilan işlaş uçun.

## Örnatiş { #installation }

Avval [`uv` ni örnating](https://docs.astral.sh/uv/getting-started/installation/), söng loyihangizga FastAPI qöşing:

<div class="termy">

```console
$ uv add "fastapi[standard]"

---> 100%
```

</div>

**Eslatma**. Buyruq barça terminallarda işlaşi uçun `"fastapi[standard]"` ni qöştirnoq içida yozing.

`pip` dan foydalanmoqçi bölsangiz, `fastapi[standard]` ni virtual environment içida örnating. Qadamlar [örnatiş qöllanmasida](tutorial/#install-fastapi) berilgan.

## Misol { #example }

### Ilovani yaratiş { #create-it }

`main.py` faylini yarating va unga şu kodni yozing:

```Python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

<details markdown="1">
<summary><code>async def</code> bilan ham yoziş mumkin...</summary>

Kodingizda `async` / `await` işlatilsa, funksiyani `async def` bilan yozing:

```Python hl_lines="7  12"
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

**Eslatma**

Qaysi birini tanlaşni bilmasangiz, [`async` va `await` haqidagi bobning “Vaqtingiz kammi?” bölimini](https://fastapi.tiangolo.com/uz/async/#in-a-hurry) öqing.

</details>

### Ilovani işga tuşiriş { #run-it }

Serverni şu buyruq bilan işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

 ╭────────── FastAPI CLI - Development mode ───────────╮
 │                                                     │
 │  Serving at: http://127.0.0.1:8000                  │
 │                                                     │
 │  API docs: http://127.0.0.1:8000/docs               │
 │                                                     │
 │  Running in development mode, for production use:   │
 │                                                     │
 │  fastapi run                                        │
 │                                                     │
 ╰─────────────────────────────────────────────────────╯

INFO:     Will watch for changes in these directories: ['/home/user/code/awesomeapp']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [2248755] using WatchFiles
INFO:     Started server process [2248757]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

</div>

<details markdown="1">
<summary><code>fastapi dev</code> buyruği haqida...</summary>

`fastapi dev` avtomatik ravişda `main.py` faylini öqiydi, undagi **FastAPI** ilovasini topadi va [Uvicorn](https://uvicorn.dev) orqali serverni işga tuşiradi.

`fastapi dev` bilan kompyuteringizda işlayotganda auto-reload odatda yoqilgan böladi. Kod özgarsa, server qayta yuklanadi.

Tafsilotlar [FastAPI CLI hujjatlarida](https://fastapi.tiangolo.com/uz/fastapi-cli/) berilgan.

</details>

### Natijani tekşiriş { #check-it }

Brauzerda [http://127.0.0.1:8000/items/5?q=somequery](http://127.0.0.1:8000/items/5?q=somequery) manzilini oçing.

Quyidagi JSON javobni körasiz:

```JSON
{"item_id": 5, "q": "somequery"}
```

Hozirgina yaratgan API quyidagiça işlaydi:

* `/` va `/items/{item_id}` manzillarida (*path*) HTTP request qabul qiladi.
* Har ikki *path* uçun `GET` <em>operation</em> (HTTP method) belgilangan.
* `/items/{item_id}` manzilida `item_id` — tipi `int` bölgan *path parameter*. Uning qiymati manzilning özidan olinadi.
* Şu `/items/{item_id}` manzili ixtiyoriy `q` *query parameter* qiymatini ham qabul qiladi. Uning tipi `str`.

### Interaktiv API hujjatlari { #interactive-api-docs }

Endi [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manziliga öting.

[Swagger UI](https://github.com/swagger-api/swagger-ui) avtomatik yaratilgan interaktiv API hujjatlarini körsatadi:

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png)

### Hujjatlarning boşqa körinişi { #alternative-api-docs }

[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) manzilini ham oçing.

Bu yerda avtomatik hujjatlar [ReDoc](https://github.com/Redocly/redoc) yordamida körsatiladi:

![ReDoc](https://fastapi.tiangolo.com/img/index/index-02-redoc-simple.png)

## Misolni kengaytiriş { #example-upgrade }

Endi `main.py` faylini özgartiring. Ilova `PUT` request bilan keladigan body ni qabul qilsin.

Pydantic yordamida body tuzilişini standart Python tiplari bilan ifodalay olasiz.

```Python hl_lines="2  7-10 23-25"
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}
```

`fastapi dev` serveri öz-özidan qayta yuklanişi kerak.

### Yangilangan interaktiv API hujjatlari { #interactive-api-docs-upgrade }

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manziliga öting.

* Interaktiv API hujjatlari avtomatik yangilanadi. Yangi body ham körinadi:

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-03-swagger-02.png)

* “Try it out” tugmasini bosing. Parametrlarni töldirib, API ni şu yerning özida sinab körasiz:

![Swagger UI orqali parametrlarni kiritiş](https://fastapi.tiangolo.com/img/index/index-04-swagger-03.png)

* Söng “Execute” tugmasini bosing. Swagger UI parametrlarni API ga yuboradi, natijani qabul qiladi va ekranda körsatadi:

![Swagger UI orqali natijani köriş](https://fastapi.tiangolo.com/img/index/index-05-swagger-04.png)

### ReDoc hujjatlaridagi özgarişlar { #alternative-api-docs-upgrade }

[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) manzilini oçing.

* Bu hujjatlarda ham yangi query parameter va body aks etadi:

![ReDoc](https://fastapi.tiangolo.com/img/index/index-06-redoc-02.png)

### Xulosa { #recap }

Parametrlar, body va boşqa qiymatlarning tipini funksiya parametrlarida **bir marta** körsatasiz.

Buning uçun Python tilining özidagi zamonaviy tiplardan foydalanasiz.

Yangi sintaksis yoki alohida bir kutubxonaga xos method va classlarni örganiş şart emas.

Oddiy **Python** yetarli.

Masalan, `int` uçun:

```Python
item_id: int
```

Murakkabroq `Item` modeli uçun esa:

```Python
item: Item
```

Şu birgina e’lon bir neçta imkoniyat beradi:

* Kod muharririda yordam:
    * Completion.
    * Tiplarni tekşiriş.
* Ma’lumotni tekşiriş (validation):
    * Qiymat yaroqsiz bölsa, tuşunarli xato xabari avtomatik qaytadi.
    * Içma-iç joylaşgan JSON obyektlari ham tekşiriladi.
* Tarmoqdan kelgan ma’lumotni Python qiymatlari va tiplariga <dfn title="serialization, parsing yoki marshalling deb ham ataladi">ötkaziş</dfn>. Ma’lumot quyidagi manbalardan öqiladi:
    * JSON.
    * Path parameter.
    * Query parameter.
    * Cookie.
    * Header.
    * Forma.
    * Fayl.
* Çiquvçi ma’lumotni <dfn title="serialization, parsing yoki marshalling deb ham ataladi">ötkaziş</dfn>. Python qiymatlari tarmoq orqali yuboriladigan JSON körinişiga keltiriladi:
    * Python tiplari (`str`, `int`, `float`, `bool`, `list` va boşqalar).
    * `datetime` obyektlari.
    * `UUID` obyektlari.
    * Ma’lumotlar bazasi modellari.
    * Va yana köp boşqa qiymatlar.
* Ikki xil interfeysga ega avtomatik interaktiv API hujjatlari:
    * Swagger UI.
    * ReDoc.

---

Yuqoridagi misolga qaytsak, **FastAPI** quyidagi işlarni bajaradi:

* `GET` va `PUT` request manzilida `item_id` borligini tekşiradi.
* Ikkala holatda ham `item_id` tipi `int` bölişini tekşiradi.
    * Qiymat mos kelmasa, client tuşunarli xato xabarini oladi.
* `GET` request uçun ixtiyoriy `q` query parameter berilganini tekşiradi (masalan, `http://127.0.0.1:8000/items/foo?q=somequery`).
    * `q` uçun `= None` berilgan, demak uni yubormaslik mumkin.
    * `None` standart qiymati bölmasa, `q` ham `PUT` dagi body kabi majburiy bölardi.
* `/items/{item_id}` manziliga kelgan `PUT` request body sini JSON sifatida öqiydi:
    * Majburiy `name` atributi borligini va tipi `str` ekanini tekşiradi.
    * Majburiy `price` atributi borligini va tipi `float` ekanini tekşiradi.
    * Ixtiyoriy `is_offer` atributi berilgan bölsa, tipi `bool` ekanini tekşiradi.
    * Içma-iç joylaşgan JSON obyektlari uçun ham şu qoidalar işlaydi.
* Qiymatlarni avtomatik ravişda JSON ga va JSON dan Python tiplariga ötkazadi.
* API ni OpenAPI orqali hujjatlaştiradi. Bu tavsifdan quyidagilar foydalana oladi:
    * Interaktiv hujjat tizimlari.
    * Turli tillarda client kodini avtomatik yaratadigan vositalar.
* Ikkita interaktiv web interfeys orqali hujjatlarni taqdim etadi.

---

Biz hozirça FastAPI imkoniyatlarining bir qismini kördik. Ularning qanday işlaşini muharrirda ham sinab köriş mumkin.

Quyidagi qatorni özgartirib köring:

```Python
    return {"item_name": item.name, "item_id": item_id}
```

undagi şu ifodani:

```Python
        ... "item_name": item.name ...
```

quyidagiga almaştiring:

```Python
        ... "item_price": item.price ...
```

Muharrir atributlarni qanday taklif qilişiga va ularning tipini tanişiga e’tibor bering:

![Muharrir atributlarni taklif qilmoqda](https://fastapi.tiangolo.com/img/vscode-completion.png)

Köproq imkoniyatlarni qamrab olgan töliqroq misol uçun <a href="https://fastapi.tiangolo.com/uz/tutorial/">FastAPI bilan işlaş qöllanmasini</a> öqing.

**Qöllanmada yana nimalar bor?**

* **Header**, **cookie**, **forma maydoni** va **fayl** kabi boşqa manbalardan olinadigan **parametrlarni** e’lon qiliş.
* `maximum_length` yoki `regex` kabi **validation constraints** (qiymatga qöyiladigan talablar) ni belgilaş.
* Kuçli va foydalaniş oson bölgan **<dfn title="components, resources, providers, services yoki injectables atamalari ham uçraydi">Dependency Injection</dfn>** tizimi.
* Xavfsizlik va authentication. Jumladan, **JWT token** bilan **OAuth2** hamda **HTTP Basic** auth.
* Pydantic yordamida **içma-iç joylaşgan JSON modellarini** sodda usulda e’lon qiliş.
* [Strawberry](https://strawberry.rocks) va boşqa kutubxonalar bilan **GraphQL** integratsiyasi.
* Starlette orqali qöşimça imkoniyatlar:
    * **WebSockets**
    * HTTPX va `pytest` yordamida oson test yoziş
    * **CORS**
    * **Cookie Sessions**
    * va boşqalar.

### Ilovani joylaştiriş (ixtiyoriy) { #deploy-your-app-optional }

FastAPI ilovasini [FastAPI Cloud](https://fastapicloud.com) platformasiga bitta buyruq bilan joylaştirişingiz mumkin. 🚀

<div class="termy">

```console
$ uv run fastapi deploy

Deploying to FastAPI Cloud...

✅ Deployment successful!

🐔 Ready the chicken! Your app is ready at https://myapp.fastapicloud.dev
```

</div>

CLI FastAPI ilovasini özi topadi va bulutga joylaştiradi. Hisobingizga kirmagan bölsangiz, tizimga kiriş uçun brauzer oçiladi.

Tayyor! Endi ilovani körsatilgan URL orqali oça olasiz. ✨

#### FastAPI Cloud haqida { #about-fastapi-cloud }

**[FastAPI Cloud](https://fastapicloud.com)** platformasini **FastAPI** muallifi va jamoasi yaratgan.

U API ni **yaratiş**, **joylaştiriş** va undan **foydalaniş** jarayonini soddalaştiradi.

FastAPI bilan ilova yoziş qançalik qulay bölsa, uni bulutga joylaştiriş ham şunçalik qulay bölişini közlaydi. 🎉

FastAPI Cloud — *FastAPI and friends* oçiq kodli loyihalarining asosiy homiysi va mablağ manbai. ✨

#### Boşqa cloud provider orqali joylaştiriş { #deploy-to-other-cloud-providers }

FastAPI oçiq kodli va standartlarga asoslangan. Ilovangizni istalgan cloud provider platformasiga joylaştira olasiz.

Buning uçun tanlagan cloud provider qöllanmasiga amal qiling. 🤓

## Unumdorlik { #performance }

Mustaqil TechEmpower sinovlarida Uvicorn bilan işlaydigan **FastAPI** ilovalari [Python uçun eng tezkor frameworklar qatoridan joy olgan](https://www.techempower.com/benchmarks/#section=test&runid=7464e520-0dc2-473d-bd34-dbdfd7e85911&hw=ph&test=query&l=zijzen-7). Ulardan faqat FastAPI ning özi tayanadigan Starlette va Uvicorn oldinda. (*)

Tafsilotlarni [Benchmarks bölimida](https://fastapi.tiangolo.com/uz/benchmarks/) öqing.

## Dependencies { #dependencies }

FastAPI Pydantic va Starlette paketlariga tayanadi.

### `standard` guruhidagi dependencies { #standard-dependencies }

`uv add "fastapi[standard]"` orqali örnatsangiz, `standard` guruhidagi ixtiyoriy paketlar ham örnatiladi:

Pydantic foydalanadigan paket:

* [`email-validator`](https://github.com/JoshData/python-email-validator) — email manzilini tekşiriş uçun.

Starlette foydalanadigan paketlar:

* [`httpx2`](https://pydantic.dev/docs/httpx2/) (yoki `httpx`) — `TestClient` şu paketdan foydalanadi.
* [`jinja2`](https://jinja.palletsprojects.com) — standart template sozlamalari bilan işlaş uçun kerak.
* [`python-multipart`](https://github.com/Kludex/python-multipart) — `request.form()` orqali forma ma’lumotini <dfn title="HTTP request orqali kelgan matnni Python qiymatiga ötkaziş">parsing</dfn> qiliş uçun kerak.

FastAPI foydalanadigan paketlar:

* [`uvicorn`](https://uvicorn.dev) — ilovani yuklab, request qabul qiladigan server. Bunga yuqori unumdorlik uçun zarur paketlarni (masalan, `uvloop`) örnatadigan `uvicorn[standard]` ham kiradi.
* `fastapi-cli[standard]` — `fastapi` buyruğini taqdim etadi.
    * Tarkibidagi `fastapi-cloud-cli` orqali ilovani [FastAPI Cloud](https://fastapicloud.com) platformasiga joylaştira olasiz.

### `standard` guruhisiz örnatiş { #without-standard-dependencies }

Ixtiyoriy `standard` paketlari kerak bölmasa, `uv add "fastapi[standard]"` örniga `uv add fastapi` buyruğini bajaring.

### `fastapi-cloud-cli` siz örnatiş { #without-fastapi-cloud-cli }

Standart paketlarni `fastapi-cloud-cli` siz örnatiş uçun `uv add "fastapi[standard-no-fastapi-cloud-cli]"` buyruğini bajaring.

### Boşqa ixtiyoriy paketlar { #additional-optional-dependencies }

Ehtiyojingizga qarab quyidagi qöşimça paketlarni ham örnatişingiz mumkin.

Pydantic uçun:

* [`pydantic-settings`](https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/) — sozlamalarni boşqariş uçun.
* [`pydantic-extra-types`](https://github.com/pydantic/pydantic-extra-types) — Pydantic bilan qöllanadigan qöşimça tiplar uçun.

FastAPI uçun:

* [`orjson`](https://github.com/ijl/orjson) — `ORJSONResponse` dan foydalaniş uçun kerak.
* [`ujson`](https://github.com/ultrajson/ultrajson) — `UJSONResponse` dan foydalaniş uçun kerak.

## Litsenziya { #license }

Loyiha MIT litsenziyasi şartlari asosida tarqatiladi.
