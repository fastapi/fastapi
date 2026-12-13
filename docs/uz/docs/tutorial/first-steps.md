# Birinçi qadamlar { #first-steps }

Eng sodda FastAPI ilovasini mana bunday yoziş mumkin:

{* ../../docs_src/first_steps/tutorial001.py *}

Kodni `main.py` fayliga köçiring.

/// tip | Maslahat

FastAPI uçun [VS Code rasmiy kengaytmasi](https://marketplace.visualstudio.com/items?itemName=FastAPILabs.fastapi-vscode) bor. U Cursor bilan ham işlaydi. Muharrirdan çiqmasdan path operation röyxatini köriş va qidiriş, CodeLens orqali testdan funksiya ta’rifiga ötiş, ilovani FastAPI Cloud orqali joylaştiriş va loglarni öqiş mumkin.

///

Development server ni işga tuşiring:

<div class="termy">

```console
$ <font color="#4E9A06">uv run fastapi</font> dev

  <span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting development server 🚀

             Searching for package file structure from directories
             with <font color="#3465A4">__init__.py</font> files
             Importing from <font color="#75507B">/home/user/code/</font><font color="#AD7FA8">awesomeapp</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> module </font></span>  🐍 main.py

     <span style="background-color:#007166"><font color="#D3D7CF"> code </font></span>  Importing the FastAPI app object from the module with
             the following code:

             <u style="text-decoration-style:solid">from </u><u style="text-decoration-style:solid"><b>main</b></u><u style="text-decoration-style:solid"> import </u><u style="text-decoration-style:solid"><b>app</b></u>

      <span style="background-color:#007166"><font color="#D3D7CF"> app </font></span>  Using import string: <font color="#3465A4">main:app</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Server started at <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000</u></font>
   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Documentation at <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000/docs</u></font>

      <span style="background-color:#007166"><font color="#D3D7CF"> tip </font></span>  Running in development mode, for production use:
             <b>fastapi run</b>

             Logs:

     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Will watch for changes in these directories:
             <b>[</b><font color="#4E9A06">&apos;/home/user/code/awesomeapp&apos;</font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Uvicorn running on <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000</u></font> <b>(</b>Press CTRL+C
             to quit<b>)</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started reloader process <b>[</b><font color="#34E2E2"><b>383138</b></font><b>]</b> using WatchFiles
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>383153</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
```

</div>

Terminalda quyidagiga öxşaş qator çiqadi:

```hl_lines="4"
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

Bu qatordagi URL orqali kompyuteringizda işlayotgan ilovani oçişingiz mumkin.

### Ilovani tekşiriş { #check-it }

Brauzerda [http://127.0.0.1:8000](http://127.0.0.1:8000) manzilini oçing.

Quyidagi JSON javobni körasiz:

```JSON
{"message": "Hello World"}
```

### Interaktiv API hujjatlari { #interactive-api-docs }

Endi [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manziliga öting.

[Swagger UI](https://github.com/swagger-api/swagger-ui) avtomatik yaratilgan interaktiv API hujjatlarini körsatadi:

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png)

### Hujjatlarning boşqa körinişi { #alternative-api-docs }

[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) manzilini ham oçib köring.

Bu yerda avtomatik hujjatlar [ReDoc](https://github.com/Redocly/redoc) yordamida körsatiladi:

![ReDoc](https://fastapi.tiangolo.com/img/index/index-02-redoc-simple.png)

### OpenAPI { #openapi }

**FastAPI** butun API tavsifini, ya’ni *schema* ni, **OpenAPI** standarti asosida yaratadi.

#### Schema nima? { #schema }

Schema biror narsa qanday tuzilganini tasvirlaydi. Amalga oşiriş tafsilotlari esa kodda böladi.

#### API schema { #api-schema }

[OpenAPI](https://github.com/OAI/OpenAPI-Specification) spetsifikatsiyasi API schema qanday yozilişini belgilaydi.

Unda API dagi path va ular qabul qila oladigan parametrlar kabi ma’lumotlar böladi.

#### Ma’lumot uçun schema { #data-schema }

Schema sözi ma’lumot qanday tuzilganini bildiriş uçun ham işlatiladi. Masalan, JSON tarkibini olaylik.

Bu holda schema JSON obyektida qanday atributlar borligi va ularning tipi qanday bölişini körsatadi.

#### OpenAPI va JSON Schema { #openapi-and-json-schema }

OpenAPI butun API uçun schema belgilaydi. Uning içida API yuboradigan va qabul qiladigan ma’lumot ham tavsiflanadi. Bu tavsiflar JSON ma’lumotlari uçun möljallangan **JSON Schema** standartida yoziladi.

#### `openapi.json` faylini köriş { #check-the-openapi-json }

OpenAPI schema aslida qanday körinişini bilmoqçi bölsangiz, FastAPI butun API tavsifini JSON körinişida avtomatik yaratadi.

Uni [http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json) manzilida bevosita köriş mumkin.

JSON taxminan şunday boşlanadi:

```JSON
{
    "openapi": "3.1.0",
    "info": {
        "title": "FastAPI",
        "version": "0.1.0"
    },
    "paths": {
        "/items/": {
            "get": {
                "responses": {
                    "200": {
                        "description": "Successful Response",
                        "content": {
                            "application/json": {



...
```

#### OpenAPI nima uçun kerak? { #what-is-openapi-for }

Yuqoridagi ikkala interaktiv hujjat tizimi ham OpenAPI schema asosida işlaydi.

OpenAPI asosida işlaydigan yana önlab vositalar bor. Ulardan istaganingizni **FastAPI** ilovasiga qöşa olasiz.

Şu schema yordamida API bilan boğlanadigan client kodini ham avtomatik yaratiş mumkin. Masalan, frontend, mobil yoki IoT ilovasi uçun.

### `pyproject.toml` faylida ilova uçun `entrypoint` belgilaş { #configure-the-app-entrypoint-in-pyproject-toml }

Ilovani qayerdan yuklaş kerakligini `pyproject.toml` faylida körsata olasiz:

```toml
[tool.fastapi]
entrypoint = "main:app"
```

Şu `entrypoint` orqali `fastapi` buyruği ilovani quyidagiça import qiliş kerakligini biladi:

```python
from main import app
```

Kod quyidagi tuzilişda bölsa:

```
.
├── backend
│   ├── main.py
│   ├── __init__.py
```

`entrypoint` ni bunday belgilaysiz:

```toml
[tool.fastapi]
entrypoint = "backend.main:app"
```

Bu quyidagi import bilan bir xil:

```python
from backend.main import app
```

### `fastapi dev` buyruğiga fayl yöli yoki `--entrypoint` beriş { #fastapi-dev-with-path-or-with-entrypoint-cli-option }

`fastapi dev` buyruğiga fayl yölini ham beriş mumkin. Şunda buyruq fayldan FastAPI ilovasini özi topişga harakat qiladi:

```console
$ uv run fastapi dev main.py
```

Yoki `fastapi dev` bilan `--entrypoint` opsiyasini işlatişingiz mumkin:

```console
$ uv run fastapi dev --entrypoint main:app
```

Bunda `fastapi` buyruğini har safar çaqirganingizda töğri fayl yöli yoki entrypoint ni körsatişingiz kerak.

Bundan taşqari, [VS Code kengaytmasi](../editor-support.md) yoki [FastAPI Cloud](https://fastapicloud.com) kabi vositalar ilovani topa olmasligi mumkin. Şuning uçun `entrypoint` ni `pyproject.toml` faylida körsatiş tavsiya etiladi.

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

## Qadamlarni birma-bir körib çiqamiz { #recap-step-by-step }

### 1-qadam. `FastAPI` ni import qiliş { #step-1-import-fastapi }

{* ../../docs_src/first_steps/tutorial001.py hl[1] *}

`FastAPI` — API yaratiş uçun kerakli imkoniyatlarni taqdim etadigan Python class.

/// note | Texnik tafsilotlar

`FastAPI` bevosita `Starlette` dan meros oladi.

Şuning uçun [Starlette](https://starlette.dev/) imkoniyatlarining barçasidan `FastAPI` bilan ham foydalana olasiz.

///

### 2-qadam. `FastAPI` instance yaratiş { #step-2-create-a-fastapi-instance }

{* ../../docs_src/first_steps/tutorial001.py hl[3] *}

Bu yerda `app` özgaruvçisiga `FastAPI` class asosida yaratilgan obyekt (instance) beriladi.

Butun API ni yaratganda asosan şu obyekt bilan işlaysiz.

### 3-qadam. *Path operation* yaratiş { #step-3-create-a-path-operation }

#### Path { #path }

Bu yerda *path* — URL manzilida host nomidan keyin birinçi `/` bilan boşlanadigan qism.

Masalan, quyidagi URL manzilida:

```
https://example.com/items/foo
```

path şu qismdan iborat:

```
/items/foo
```

/// note | Eslatma

Path uçun *endpoint* yoki *route* atamalarini ham uçratasiz.

///

API da turli vazifalar va resurslarni bir-biridan ajratişning asosiy usuli — ular uçun alohida path belgilaş.

#### Operation { #operation }

Bu yerda *operation* deganda HTTP method nazarda tutiladi.

Masalan:

* `POST`
* `GET`
* `PUT`
* `DELETE`

Kamroq uçraydiganlari ham bor:

* `OPTIONS`
* `HEAD`
* `PATCH`
* `TRACE`

HTTP protokolida har bir path ga şu methodlardan biri yoki bir neçtasi orqali murojaat qiliş mumkin.

---

API yaratişda har bir amal uçun odatda muayyan HTTP method tanlanadi.

Keng tarqalgan qöllanişi:

* `POST` — ma’lumot yaratiş.
* `GET` — ma’lumotni öqiş.
* `PUT` — ma’lumotni yangilaş.
* `DELETE` — ma’lumotni öçiriş.

OpenAPI da şu HTTP methodlarning har biri *operation* deb ataladi.

Biz ham **operation** atamasini işlatamiz.

#### *Path operation decorator* ni belgilaş { #define-a-path-operation-decorator }

{* ../../docs_src/first_steps/tutorial001.py hl[6] *}

`@app.get("/")` orqali **FastAPI** quyidagi request bilan qaysi funksiya işlaşini biladi. Bevosita decorator ostidagi funksiya çaqiriladi, agar:

* path `/` bölsa;
* <dfn title="HTTP GET method"><code>get</code> operation</dfn> işlatilsa.

/// note | `@decorator` haqida

Python tilidagi `@something` yozuvi *decorator* deb ataladi.

U funksiya ustiga yoziladi. Xuddi bezakli qalpoqdek (balki nomi ham şundan kelib çiqqandir).

Decorator özidan keyin yozilgan funksiyani qabul qiladi va u bilan biror amal bajaradi.

Bizning misolda decorator **FastAPI** ga quyidagi funksiya `/` **path** va `get` **operation** uçun javob berişini bildiradi.

Şu sababli uni **path operation decorator** deymiz.

///

Boşqa operation uçun ham mos decorator bor:

* `@app.post()`
* `@app.put()`
* `@app.delete()`

Kamroq uçraydiganlari:

* `@app.options()`
* `@app.head()`
* `@app.patch()`
* `@app.trace()`

/// tip | Maslahat

Har bir operation (HTTP method) dan ehtiyojingizga qarab foydalanişingiz mumkin.

**FastAPI** ularga muayyan ma’no yuklamaydi.

Yuqorida ularning odatiy qöllanişi tavsiya sifatida berildi.

Masalan, GraphQL bilan işlaganda odatda barça amallar uçun faqat `POST` işlatiladi.

///

### 4-qadam. **Path operation function** ni e’lon qiliş { #step-4-define-the-path-operation-function }

Misolimizdagi **path operation function** quyidagi qismlarga boğlangan:

* **path** — `/`.
* **operation** — `get`.
* **function** — decorator ostida, ya’ni `@app.get("/")` dan keyin yozilgan funksiya.

{* ../../docs_src/first_steps/tutorial001.py hl[7] *}

Bu oddiy Python funksiyasi.

**FastAPI** `/` manziliga `GET` request kelgan har safar şu funksiyani çaqiradi.

Bu misolda u `async` funksiya.

---

Uni `async def` örniga oddiy funksiya sifatida ham yoza olasiz:

{* ../../docs_src/first_steps/tutorial003.py hl[7] *}

/// note | Eslatma

Farqi hali taniş bölmasa, [Async bobidagi “Vaqtingiz kammi?”](../async.md#in-a-hurry) bölimiga qarang.

///

### 5-qadam. Natijani qaytariş { #step-5-return-the-content }

{* ../../docs_src/first_steps/tutorial001.py hl[8] *}

Funksiya `dict`, `list` yoki `str`, `int` kabi alohida qiymatlarni qaytarişi mumkin.

Pydantic modellarini ham qaytariş mumkin. Bu haqda keyinroq bilib olasiz.

ORM obyektlari va yana köp boşqa obyekt hamda modellar avtomatik ravişda JSON ga ötkaziladi. Özingiz köp işlatadiganlarini sinab köring — ular ham qöllab-quvvatlanişi ehtimoli katta.

### 6-qadam. Ilovani joylaştiriş { #step-6-deploy-it }

`fastapi deploy` buyruği bilan ilovangizni **[FastAPI Cloud](https://fastapicloud.com)** platformasiga joylaştiring. 🎉

#### FastAPI Cloud haqida { #about-fastapi-cloud }

**[FastAPI Cloud](https://fastapicloud.com)** platformasini **FastAPI** muallifi va jamoasi yaratgan.

U API ni **yaratiş**, **joylaştiriş** va undan **foydalaniş** jarayonini soddalaştiradi.

FastAPI bilan ilova yoziş qançalik qulay bölsa, uni bulutga joylaştiriş ham şunçalik qulay bölişini közlaydi. 🎉

FastAPI Cloud — *FastAPI and friends* oçiq kodli loyihalarining asosiy homiysi va mablağ manbai. ✨

#### Boşqa cloud provider orqali joylaştiriş { #deploy-to-other-cloud-providers }

FastAPI oçiq kodli va standartlarga asoslangan. Ilovangizni istalgan cloud provider platformasiga joylaştira olasiz.

Buning uçun tanlagan cloud provider qöllanmasiga amal qiling. 🤓

## Xulosa { #recap }

* `FastAPI` ni import qiling.
* `app` instance yarating.
* `@app.get("/")` kabi decorator yordamida **path operation decorator** yozing.
* **Path operation function** e’lon qiling. Masalan, `def root(): ...`.
* `fastapi dev` buyruği orqali development server ni işga tuşiring.
* Xohlasangiz, `fastapi deploy` bilan ilovani joylaştiring.
