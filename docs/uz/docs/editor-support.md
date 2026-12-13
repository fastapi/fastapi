# Kod muharririda işlaş { #editor-support }

Rasmiy [FastAPI Extension](https://marketplace.visualstudio.com/items?itemName=FastAPILabs.fastapi-vscode) yordamida muharrirning özida *path operation* larni qidiriş, ularning kodiga ötiş, ilovani FastAPI Cloud ga joylaştiriş va loglarni jonli kuzatiş mumkin.

Kengaytma haqida batafsil ma’lumot [GitHub repository](https://github.com/fastapi/fastapi-vscode) dagi README faylida berilgan.

## Sozlaş va örnatiş { #setup-and-installation }

**FastAPI Extension** [VS Code](https://code.visualstudio.com/) va [Cursor](https://www.cursor.com/) uçun mavjud. Muharrirdagi Extensions panelidan “FastAPI” ni qidiring va **FastAPI Labs** çiqargan kengaytmani tanlab örnating. U [vscode.dev](https://vscode.dev) va [github.dev](https://github.dev) kabi brauzerda işlaydigan muharrirlarda ham işlaydi.

### Ilovani topiş { #application-discovery }

Kengaytma odatda workspace içidan `FastAPI()` obyekti yaratiladigan fayllarni qidirib, FastAPI ilovalarini avtomatik topadi. Loyihangiz tuzilişi bunga imkon bermasa, entrypoint ni modul yozuvida (masalan, `myapp.main:app`) körsating. Buning uçun `pyproject.toml` faylidagi `[tool.fastapi]` maydonidan yoki VS Code dagi `fastapi.entryPoint` sozlamasidan foydalaning.

## Imkoniyatlar { #features }

- **Path Operation Explorer** — yon panelda ilovadagi barça <dfn title="routes, endpoints">*path operation*</dfn> lar daraxt körinişida beriladi. Birini bossangiz, tegişli route yoki router e’lon qilingan joyga ötasiz.
- **Route Search** — path, method yoki nom böyiça qidiring: <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>E</kbd> (macOS da <kbd>Cmd</kbd> + <kbd>Shift</kbd> + <kbd>E</kbd>).
- **CodeLens Navigation** — test client çaqiruvlari (masalan, `client.get('/items')`) ustidagi havola tegişli *path operation* ga olib ötadi. Şu tariqa testdan u tekşiradigan kodga tez ötasiz.
- **Deploy to FastAPI Cloud** — ilovani bir marta bosiş bilan [FastAPI Cloud](https://fastapicloud.com/) ga joylaştiradi.
- **Stream Application Logs** — FastAPI Cloud dagi ilova loglarini jonli körsatadi. Ularni daraja böyiça saralaş va matndan qidiriş mumkin.

Imkoniyatlar bilan amalda tanişiş uçun Command Palette ni oçing (<kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd> yoki macOS da <kbd>Cmd</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd>). “Welcome: Open walkthrough...” bandini, söng “Get started with FastAPI” qöllanmasini tanlang.

## Kod yozadigan AI agentlar { #ai-coding-agents }

FastAPI ning rasmiy skill ini örnatiş va işlatiş uçun [AI bilan dastur yaratiş](ai-development.md) bölimiga qarang.
