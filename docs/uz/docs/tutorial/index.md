# FastAPI bilan işlaş qöllanmasi { #tutorial-user-guide }

Bu qöllanmada **FastAPI** imkoniyatlarining aksariyatini misollar orqali bosqiçma-bosqiç örganasiz.

Har bir bölim avvalgisiga tayanadi. Mavzular alohida berilgani uçun API bilan boğliq muayyan masalani hal qilişda kerakli bölimni bevosita oça olasiz.

Keyinroq ham qöllanmaga qaytib, kerakli ma’lumotni oson topişingiz mumkin.

## Kodni işga tuşiriş { #run-the-code }

Har bir kod namunasini köçirib, darhol işlatişingiz mumkin. Namunalar testlardan ötgan Python fayllaridan olingan.

Istalgan misolni sinab köriş uçun kodni `main.py` fayliga köçiring va `uv run` orqali `fastapi dev` buyruğini bajaring:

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

Kodni özingiz yozib yoki köçirib, unga özgartiriş kiritişni va kompyuteringizda işga tuşirişni **albatta sinab köring**.

FastAPI afzalliklari muharrirda kod yozganda yaqqol bilinadi. Ozgina kod kifoya qiladi, muharrir esa tiplarni tekşiradi va autocompletion taklif qiladi.

---

## FastAPI örnatiş { #install-fastapi }

Avval loyiha yarating va unga FastAPI qöşing.

[`uv` ni örnating](https://docs.astral.sh/uv/getting-started/installation/), keyin quyidagi buyruqlarni bajaring:

<div class="termy">

```console
$ uv init awesome-project --bare
$ cd awesome-project
$ uv add "fastapi[standard]"

---> 100%
```

</div>

`uv add` loyiha uçun `.venv` içida virtual environment yaratadi, `pyproject.toml` fayliga FastAPI qöşadi va keyin ham ayni paket versiyalarini örnatiş uçun `uv.lock` faylini yaratadi.

/// details | Bu buyruqlar nima qiladi?

* `uv init` — yangi Python loyihasini yaratadi.
* `awesome-project` — loyiha yaratiladigan yangi katalog nomi.
* `--bare` — faqat zarur ma’lumotlar yozilgan `pyproject.toml` faylini yaratadi. Namunaviy `main.py`, `README.md` va boşqa fayllar yaratilmaydi. Ilova fayllarini keyingi qadamlarda özingiz yaratasiz.

Keyin `cd awesome-project` orqali yangi loyiha katalogiga ötasiz va FastAPI qöşasiz.

`uv` kompyuteringizdagi mos Python versiyasini işlatadi yoki kerak bölsa uni yuklab oladi.

`uv add` FastAPI va unga kerakli barça paketlarning bir-biriga mos versiyalarini tanlaydi. Aniq versiyalar `uv.lock` fayliga yoziladi. Keyin boşqa kompyuterda yoki ilovani joylaştirişda ham aynan şu versiyalarni örnata olasiz.

Bu faylni yaratiş yoki yangilaş [loyiha dependency versiyalarini **locking** qiliş](https://docs.astral.sh/uv/concepts/projects/sync/) deb ataladi. Paket qöşganingizda `uv` buni özi bajaradi.

///

/// details | FastAPI ni örnatiş usullari

`uv add "fastapi[standard]"` bir qança ixtiyoriy standart paketlarni ham örnatadi. Ular orasida ilovani [FastAPI Cloud](https://fastapicloud.com) platformasiga joylaştiriş uçun `fastapi-cloud-cli` ham bor.

Bu qöşimça paketlar kerak bölmasa, `uv add fastapi` buyruğini işlatişingiz mumkin.

Standart paketlarni faqat `fastapi-cloud-cli` siz örnatiş uçun `uv add "fastapi[standard-no-fastapi-cloud-cli]"` buyruğini bajaring.

///

/// details | `pip` orqali örnatiş

Virtual environment va paketlarni özingiz boşqarmoqçi bölsangiz, virtual environment yaratib, uni faollaştiring. Söng `pip install "fastapi[standard]"` orqali FastAPI ni örnating.

Qadamlar [Virtual environment qöllanmasida](https://tiangolo.com/guides/virtual-environments/) batafsil tuşuntirilgan.

///

## AI agent uçun skill { #ai-agent-skills }

FastAPI tarkibida kod yozadigan AI agentlar uçun rasmiy skill bor. U paket bilan birga tarqatiladi. Şuning uçun undagi körsatmalar loyihangizda örnatilgan FastAPI versiyasiga mos keladi va FastAPI bilan birga yangilanadi.

Loyihaga FastAPI örnatilgandan keyin skill ni <a href="https://library-skills.io">Library Skills</a> orqali örnata olasiz:

```bash
uvx library-skills
```

/// note | Eslatma

`uvx` — `uv tool run` buyruğining qisqa nomi. U Library Skills dasturini vaqtinçalik, ajratilgan muhitda işga tuşiradi. Library Skills esa loyihada örnatilgan paketlarni tekşiradi.

///

Bu skill Codex, Claude Code, Cursor, GitHub Copilot, Gemini CLI, Pi, OpenCode va boşqa köplab coding agent bilan işlaydi. Claude Code uçun skill qayerga örnatilişi söralganda `.claude/skills` ni tanlang.

Batafsil ma’lumot uçun [AI bilan dastur yaratiş](../ai-development.md) bölimini öqing.

## Çuqurlaştirilgan qöllanma { #advanced-user-guide }

Şu qöllanmani tugatgaç, **çuqurlaştirilgan qöllanmani** ham öqib çiqişingiz mumkin.

U hozirgi qöllanmadagi tuşunçalarga tayanadi va qöşimça imkoniyatlarni örgatadi.

Avval hozir öqiyotgan **FastAPI bilan işlaş qöllanmasi** bilan tanişib çiqing.

Faqat şu qöllanmadagi bilimlar bilan ham töliq ilova yaratişingiz mumkin. Keyin ehtiyojingizga qarab çuqurlaştirilgan qöllanmadagi ğoyalar bilan uni kengaytirasiz.
