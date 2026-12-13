# FastAPI CLI { #fastapi-cli }

**FastAPI <abbr title="command line interface">CLI</abbr>** — FastAPI ilovasini işga tuşiriş, loyihani boşqariş va boşqa vazifalarni terminaldan bajariş uçun dastur.

FastAPI ni loyihangizga qöşganingizda (masalan, `uv add "fastapi[standard]"` orqali) terminalda işlatadigan buyruq ham örnatiladi.

Dastur yozayotganda FastAPI ilovasini `fastapi dev` bilan işga tuşiring:

<div class="termy">

```console
$ <font color="#4E9A06">fastapi</font> dev

  <span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting development server 🚀

             Searching for package file structure from directories with
             <font color="#3465A4">__init__.py</font> files
             Importing from <font color="#75507B">/home/user/code/</font><font color="#AD7FA8">awesomeapp</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> module </font></span>  🐍 main.py

     <span style="background-color:#007166"><font color="#D3D7CF"> code </font></span>  Importing the FastAPI app object from the module with the
             following code:

             <u style="text-decoration-style:solid">from </u><u style="text-decoration-style:solid"><b>main</b></u><u style="text-decoration-style:solid"> import </u><u style="text-decoration-style:solid"><b>app</b></u>

      <span style="background-color:#007166"><font color="#D3D7CF"> app </font></span>  Using import string: <font color="#3465A4">main:app</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Server started at <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000</u></font>
   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Documentation at <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000/docs</u></font>

      <span style="background-color:#007166"><font color="#D3D7CF"> tip </font></span>  Running in development mode, for production use:
             <b>fastapi run</b>

             Logs:

     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Will watch for changes in these directories:
             <b>[</b><font color="#4E9A06">&apos;/home/user/code/awesomeapp&apos;</font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Uvicorn running on <font color="#729FCF"><u style="text-decoration-style:solid">http://127.0.0.1:8000</u></font> <b>(</b>Press CTRL+C to
             quit<b>)</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started reloader process <b>[</b><font color="#34E2E2"><b>383138</b></font><b>]</b> using WatchFiles
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>383153</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
```

</div>

/// tip | Maslahat

Production muhitida `fastapi dev` örniga `fastapi run` işlatiladi. 🚀

///

**FastAPI CLI** içkarida [Uvicorn](https://uvicorn.dev) dan foydalanadi. Bu production uçun tayyor, tezkor ASGI server. 😎

`fastapi` CLI işga tuşiriladigan FastAPI ilovasini özi topişga harakat qiladi. Odatda u `main.py` faylida `app` nomli obyektni qidiradi (yana bir neça odatiy variantni ham tekşiradi).

Istasangiz, aynan qaysi ilovani yuklaş kerakligini aniq körsating.

## `pyproject.toml` faylida `entrypoint` ni sozlaş { #configure-the-app-entrypoint-in-pyproject-toml }

Ilova qayerda joylaşganini `pyproject.toml` faylida quyidagiça belgilang:

```toml
[tool.fastapi]
entrypoint = "main:app"
```

Bu `entrypoint` orqali `fastapi` ilovani qanday import qilişni biladi:

```python
from main import app
```

Loyiha quyidagiça tuzilgan bölsa:

```
.
├── backend
│   ├── main.py
│   ├── __init__.py
```

`entrypoint` ni bunday belgilang:

```toml
[tool.fastapi]
entrypoint = "backend.main:app"
```

Bu quyidagi import bilan bir xil:

```python
from backend.main import app
```

### `fastapi dev` ga fayl yöli yoki `--entrypoint` beriş { #fastapi-dev-with-path-or-with-entrypoint-cli-option }

`fastapi dev` ga fayl yölini bersangiz ham böladi. Buyruq fayl içidagi FastAPI ilovasini özi aniqlaydi:

```console
$ uv run fastapi dev main.py
```

Yoki `fastapi dev` bilan `--entrypoint` opsiyasini işlating:

```console
$ uv run fastapi dev --entrypoint main:app
```

Bunda `fastapi` ni har gal çaqirganda töğri fayl yölini yoki entrypoint ni körsatiş kerak.

[VS Code kengaytmasi](editor-support.md) yoki [FastAPI Cloud](https://fastapicloud.com) kabi vositalar ham bu ilovani topolmasligi mumkin. Şuning uçun `entrypoint` ni `pyproject.toml` da belgilaş tavsiya qilinadi.

## `fastapi dev` { #fastapi-dev }

`fastapi dev` ilovani development rejimida işga tuşiradi.

Odatda **auto-reload** yoqilgan böladi: kod özgarsa, server avtomatik qayta yuklanadi. Bu qöşimça resurs sarflaydi va server barqarorligini pasaytirişi mumkin. Uni faqat development uçun işlating. Server `127.0.0.1` manzilini tinglaydi. Bu kompyuter faqat özi bilan boğlana oladigan manzil (`localhost`).

`fastapi dev` ilovani import qilişdan oldin `FASTAPI_ENV` environment variable qiymatini `development` qilib belgilaydi. Agar qiymat oldindan berilgan bölsa, u saqlanadi. Şu orqali ilovaning boşlanğiç kodi development rejimiga mos işlaydi, zarur bölsa `staging` kabi boşqa muhitni ham tanlasa böladi.

`FASTAPI_ENV` uçun odatiy qiymatlar — `development` va `production`. Hozirça `fastapi run` bu özgaruvçini özgartirmaydi. Ilova production rejimini aniqlaşi kerak bölsa, qiymatni özingiz belgilang.

## `fastapi run` { #fastapi-run }

`fastapi run` FastAPI ni production rejimida işga tuşiradi.

Bunda **auto-reload** odatda öçirilgan. Server `0.0.0.0` manzilini, ya’ni kompyuterning barça mavjud IP manzillarini tinglaydi. Kompyuter bilan tarmoq orqali boğlana olganlar ilovaga ham ulana oladi. Odatda production muhitida, masalan, container da, ilova şunday işga tuşiriladi.

Aksariyat hollarda ilova oldida HTTPS bilan işlaydigan *termination proxy* bölişi kerak. Uni provayder taqdim etişi yoki ilovani joylaştiriş usulingizga qarab uni özingiz sozlaşingiz mumkin.

/// tip | Maslahat

Bu haqda [deployment hujjatlarida](deployment/index.md) batafsil öqing.

///
