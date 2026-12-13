# Uvicorn serverini bir neçta worker bilan işga tuşiriş { #server-workers-uvicorn-with-workers }

Deployment uçun oldin sanab ötilgan masalalarni eslaylik:

* Xavfsizlik — HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* **Replication (işlayotgan process lar soni)**
* Xotira
* Işga tuşirişdan oldingi qadamlar

Şu paytgaça qöllanmadagi misollarda **server dasturi** odatda **bitta process** da işlagan. Masalan, `fastapi` buyruği Uvicorn ni şunday işga tuşiradi.

Ilovani joylaştirganda CPU ning **bir neçta yadrosidan** foydalaniş va köproq request qabul qiliş uçun **bir neçta process** işga tuşirişingiz mumkin.

[Deployment tuşunçalari](concepts.md) bobida körganingizdek, buning bir neçta usuli bor.

Bu yerda **Uvicorn** ni bir neçta **worker process** bilan `fastapi` yoki bevosita `uvicorn` buyruği orqali işga tuşiramiz.

/// note | Eslatma

Docker yoki Kubernetes kabi container vositalari bilan işlaşni keyingi [FastAPI va Docker](docker.md) bobida körib çiqamiz.

Xususan, **Kubernetes** da odatda bir container içida bir neçta worker işga tuşiriş örniga **har bir container da bittadan Uvicorn process** işlatiladi. Buning sababini keyingi bobda körib çiqamiz.

///

## Bir neçta worker { #multiple-workers }

Bir neçta worker ni işga tuşiriş uçun buyruq qatorida `--workers` opsiyasini bering:

//// tab | `fastapi`

`fastapi` buyruği bilan:

<div class="termy">

```console
$ <font color="#4E9A06">fastapi</font> run --workers 4 <u style="text-decoration-style:solid">main.py</u>

  <span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting production server 🚀

             Searching for package file structure from directories with
             <font color="#3465A4">__init__.py</font> files
             Importing from <font color="#75507B">/home/user/code/</font><font color="#AD7FA8">awesomeapp</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> module </font></span>  🐍 main.py

     <span style="background-color:#007166"><font color="#D3D7CF"> code </font></span>  Importing the FastAPI app object from the module with the
             following code:

             <u style="text-decoration-style:solid">from </u><u style="text-decoration-style:solid"><b>main</b></u><u style="text-decoration-style:solid"> import </u><u style="text-decoration-style:solid"><b>app</b></u>

      <span style="background-color:#007166"><font color="#D3D7CF"> app </font></span>  Using import string: <font color="#3465A4">main:app</font>

   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Server started at <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000</u></font>
   <span style="background-color:#007166"><font color="#D3D7CF"> server </font></span>  Documentation at <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000/docs</u></font>

             Logs:

     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Uvicorn running on <font color="#729FCF"><u style="text-decoration-style:solid">http://0.0.0.0:8000</u></font> <b>(</b>Press CTRL+C to
             quit<b>)</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started parent process <b>[</b><font color="#34E2E2"><b>27365</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27368</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27369</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27370</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Started server process <b>[</b><font color="#34E2E2"><b>27367</b></font><b>]</b>
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Waiting for application startup.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
     <span style="background-color:#007166"><font color="#D3D7CF"> INFO </font></span>  Application startup complete.
```

</div>

////

//// tab | `uvicorn`

Bevosita `uvicorn` buyruği bilan:

<div class="termy">

```console
$ uv run uvicorn main:app --host 0.0.0.0 --port 8080 --workers 4
<font color="#A6E22E">INFO</font>:     Uvicorn running on <b>http://0.0.0.0:8080</b> (Press CTRL+C to quit)
<font color="#A6E22E">INFO</font>:     Started parent process [<font color="#A1EFE4"><b>27365</b></font>]
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27368</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27369</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27370</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
<font color="#A6E22E">INFO</font>:     Started server process [<font color="#A1EFE4">27367</font>]
<font color="#A6E22E">INFO</font>:     Waiting for application startup.
<font color="#A6E22E">INFO</font>:     Application startup complete.
```

</div>

////

Bu yerdagi yagona yangi opsiya — `--workers`. U Uvicorn ga törtta worker process ni işga tuşirişni buyuradi.

Natijada har bir process ning **PID** raqami körinadi. `27365` — asosiy process (**process manager**), `27368`, `27369`, `27370` va `27367` esa worker process lar raqamlari.

## Deployment tuşunçalari { #deployment-concepts }

Bir neçta **worker** ilovani **parallel** işlatadi. Şunda CPU ning **bir neçta yadrosi** qatnaşadi va server **köproq request** ga xizmat körsata oladi.

Yuqoridagi röyxatdan worker lar asosan **replication** masalasini, qisman esa **qayta işga tuşiriş** masalasini hal qiladi. Qolganlarini ham hisobga oliş kerak:

* **Xavfsizlik — HTTPS**
* **Tizim yoqilganda işga tuşiriş**
* ***Qayta işga tuşiriş***
* Replication (işlayotgan process lar soni)
* **Xotira**
* **Işga tuşirişdan oldingi qadamlar**

## Container va Docker { #containers-and-docker }

Keyingi [FastAPI va Docker](docker.md) bobida **deployment** bilan boğliq qolgan masalalarni qanday hal qiliş mumkinligini körib çiqamiz.

Bitta Uvicorn process ni işga tuşiriş uçun **öz container image ingizni boşidan yaratamiz**. Bu oson va **Kubernetes** kabi taqsimlangan container tizimlarida odatda aynan şu usul qöl keladi.

## Xulosa { #recap }

`fastapi` yoki `uvicorn` buyruğidagi `--workers` opsiyasi **bir neçta process ni parallel** işga tuşirib, **köp yadroli CPU** dan foydalaniş imkonini beradi.

**Öz deployment tizimingizni** qurayotganda şu vositalardan foydalanişingiz va deployment ning qolgan jihatlarini özingiz boşqarişingiz mumkin.

Keyingi bobda **FastAPI** ni container lar (masalan, Docker va Kubernetes) bilan işlatamiz. Bu vositalar **deployment** bilan boğliq boşqa masalalarga ham sodda yeçimlar taqdim etadi. ✨
