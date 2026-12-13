# Serverni qölda işga tuşiriş { #run-a-server-manually }

## `fastapi run` buyruği { #use-the-fastapi-run-command }

FastAPI ilovangizni serverda işga tuşiriş uçun `fastapi run` buyruğini bajaring:

<div class="termy">

```console
$ <font color="#4E9A06">fastapi</font> run <u style="text-decoration-style:solid">main.py</u>

  <span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting production server 🚀

             Searching for package file structure from directories
             with <font color="#3465A4">__init__.py</font> files
             Importing from <font color="#75507B">/home/user/code/</font><font color="#AD7FA8">awesomeapp</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> module </font></span>  🐍 main.py

     <span style="background-color:#007166"><font color="#D3D7CF"> code </font></span>  Importing the FastAPI app object from the module with
             the following code:

             <u style="text-decoration-style:solid">from </u><u style="text-decoration-style:solid"><b>main</b></u><u style="text-decoration-style:solid"> import </u><u style="text-decoration-style:solid"><b>app</b></u>

      <span style="background-color:#007166"><font color="#D3D7CF"> app </font></span>  Using import string: <font color="#3465A4">main:app</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Server started at <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000</u></font>
   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Documentation at <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000/docs</u></font>

             Logs:

     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>2306215</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Uvicorn running on <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000</u></font> <b>(</b>Press CTRL+C
             to quit<b>)</b>
```

</div>

Köp hollarda şu buyruqning özi yetarli. 😎

Masalan, **FastAPI** ilovasini container içida yoki masofadagi serverda şu buyruq bilan işga tuşirişingiz mumkin.

## ASGI serverlari { #asgi-servers }

Endi bu jarayonni batafsilroq körib çiqamiz.

FastAPI Python tilidagi web framework va serverlar uçun işlab çiqilgan <abbr title="Asynchronous Server Gateway Interface">ASGI</abbr> standartiga tayanadi. FastAPI ning özi ham ASGI web framework hisoblanadi.

Masofadagi kompyuterda **FastAPI** ilovasini (yoki boşqa ASGI ilovasini) işga tuşiriş uçun **Uvicorn** kabi ASGI server dasturi kerak. Odatda `fastapi` buyruği Uvicorn ni işga tuşiradi.

Tanlaş uçun bir qança server dasturlari bor:

* [Uvicorn](https://uvicorn.dev) — yuqori unumdorlikka ega ASGI server.
* [Hypercorn](https://hypercorn.readthedocs.io/) — HTTP/2 va Trio bilan ham işlaydigan ASGI server.
* [Daphne](https://github.com/django/daphne) — Django Channels uçun yaratilgan ASGI server.
* [Granian](https://github.com/emmett-framework/granian) — Python ilovalari uçun Rust tilida yozilgan HTTP server.

## Server kompyuteri va server dasturi { #server-machine-and-server-program }

Atamalar bilan boğliq bir jihatga e’tibor bering. 💡

**Server** sözi ham masofadagi yoki bulutdagi kompyuterni (jismoniy yoki virtual maşinani), ham unda işlaydigan dasturni (masalan, Uvicorn ni) anglatişi mumkin.

Matnda “server” deyilganda, ma’nosi gap nima haqida ketayotganiga boğliq.

Masofadagi kompyuter uçun **server**, **machine**, **VM** (virtual machine) va **node** atamalari uçraydi. Ularning barçasi dasturlaringizni bajaruvçi, odatda Linux örnatilgan kompyuterni bildirişi mumkin.

## Server dasturini örnatiş { #install-the-server-program }

FastAPI standart paketlari bilan örnatilganda production server — Uvicorn ham keladi. Uni `fastapi run` bilan işga tuşirasiz.

ASGI serverni alohida örnatiş ham mumkin.

Buning uçun server dasturini loyihangizga qöşing.

Masalan, Uvicorn ni örnatiş uçun:

<div class="termy">

```console
$ uv add "uvicorn[standard]"

---> 100%
```

</div>

Boşqa ASGI serverlarni ham şunga öxşaş tarzda örnatasiz.

/// tip | Maslahat

`standard` ni qöşsangiz, Uvicorn tavsiya etilgan qöşimça paketlarni ham örnatadi va işlatadi.

Ular orasida `asyncio` event loop örnida işlaydigan yuqori unumli `uvloop` bor. U bir vaqtda köp vazifa bajarilganda unumdorlikni sezilarli oşiradi.

FastAPI ni `uv add "fastapi[standard]"` bilan qöşgan bölsangiz, `uvicorn[standard]` ham örnatilgan böladi.

///

## Server dasturini işga tuşiriş { #run-the-server-program }

ASGI serverni alohida örnatgan bölsangiz, FastAPI ilovasini qayerdan import qilişni maxsus formatdagi *import string* bilan körsatasiz:

<div class="termy">

```console
$ uv run uvicorn main:app --host 0.0.0.0 --port 80

<span style="color: green;">INFO</span>:     Uvicorn running on http://0.0.0.0:80 (Press CTRL+C to quit)
```

</div>

/// note | Eslatma

`uvicorn main:app` buyruğidagi nomlar:

* `main` — `main.py` fayli (Python moduli).
* `app` — `main.py` içida `app = FastAPI()` qatori yaratgan obyekt.

Bu quyidagi import ga teng:

```Python
from main import app
```

///

Boşqa ASGI serverlarning ham şunga öxşaş buyruği bor. Tafsilotlar har birining hujjatlarida berilgan.

/// warning | Ogohlantiriş

Uvicorn va boşqa serverlarda dastur yozişda qöl keladigan `--reload` opsiyasi bor.

`--reload` köproq resurs sarflaydi va barqarorligi pastroq.

Uni **işlab çiqiş** bosqiçida işlatgan qulay. **Production** muhitida uni öçirilgan holda qoldiring.

///

## Deployment tuşunçalari { #deployment-concepts }

Misollarda server dasturi (masalan, Uvicorn) **bitta process** ni işga tuşiradi. U barça IP manzillarda (`0.0.0.0`) belgilangan portni (masalan, `80`) tinglaydi.

Bu asosiy qadam. Quyidagilarni ham rejalaştiriş kerak böladi:

* Xavfsizlik — HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* Replication (işlayotgan process lar soni)
* Xotira
* Işga tuşirişdan oldingi qadamlar

Keyingi boblarda bu tuşunçalarning har birini misollar bilan körib çiqamiz va ularga mos usullarni tanlaymiz. 🚀
