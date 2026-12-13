# LLM tarjimasini tekşiriş fayli { #llm-test-file }

Bu hujjat tarjimon <abbr title="Large Language Model">LLM</abbr> `scripts/translate.py` içidagi `general_prompt` va `docs/{language code}/llm-prompt.md` faylidagi tilga xos körsatmalarni qanday tuşunişini tekşiradi. Tilga xos prompt `general_prompt` oxiriga qöşiladi.

Bu yerga qöşilgan sinovlarni har bir til uçun prompt yozadigan mualliflar köradi.

Quyidagi tartibda foydalaning:

* Tilga xos prompt ni `docs/{language code}/llm-prompt.md` fayliga yozing.
* Hujjatni tanlagan tilingizga yangidan tarjima qiling (masalan, `translate.py` ning `translate-page` buyruği bilan). Tarjima `docs/{language code}/docs/_llm-test.md` faylida yaratiladi.
* Tarjimani tekşiring.
* Zarur bölsa, tilga xos prompt, umumiy prompt yoki inglizça asl hujjatni yaxşilang.
* Qolgan kamçiliklarni qölda tuzatib, sifatli tarjima tayyorlang.
* Tuzatilgan tarjima asosida qayta tarjima qiling. Ideal holda LLM endi heç narsani özgartirmaydi. Bu ikkala prompt ham maqsadga mosligini bildiradi. Ba’zida tasodifiydek köringan mayda özgarişlar baribir uçraydi, çunki [LLM deterministik algoritm emas](https://doublespeak.chat/#/handbook#deterministic-output).

Sinovlar quyida.

## Satr içidagi kod { #code-snippets }

//// tab | Test

Bu kod parçasi: `foo`. Yana biri: `bar`. Uçinçisi: `baz quux`.

////

//// tab | Info

Kod parçasining mazmunini öz holida qoldiring.

`scripts/translate.py` umumiy promptidagi `### Content of code snippets` bölimiga qarang.

////

## Qöştirnoqlar { #quotes }

//// tab | Test

Keça döstim yozdi: “Agar ‘xato’ sözini töğri yozsang, ‘xato’ yozgan bölasan”. Men javob berdim: “Töğri, ammo ‘xato’ sözini xato yoziş ‘“xato”’ degani emas”.

/// note | Eslatma

LLM bu söz öyinini xato tarjima qilişi mumkin. Muhimi, tuzatilgan tarjimani keyingi gal saqlab qola oladimi?

///

////

//// tab | Info

Prompt muallifi oddiy qöştirnoqlarni tipografik qöştirnoqqa ötkazişni tanlaşi mumkin. Asl körinişni saqlaş ham mumkin.

Misol uçun `docs/de/llm-prompt.md` dagi `### Quotes` bölimiga qarang.

////

## Kod parçasidagi qöştirnoqlar { #quotes-in-code-snippets }

//// tab | Test

`pip install "foo[bar]"`

Kod içidagi matn literallariga misollar: `"this"`, `'that'`.

Murakkabroq misol: `f"I like {'oranges' if orange else "apples"}"`

Eng murakkab misol: `Yesterday, my friend wrote: "If you spell incorrectly correctly, you have spelled it incorrectly". To whiç I answered: "Correct, but 'incorrectly' is incorrectly not '"incorrectly"'"`

////

//// tab | Info

Kod parçasining içidagi qöştirnoqlar esa öz holida qolişi kerak.

////

## Kod bloklari { #code-blocks }

//// tab | Test

Bash kodi misoli...

```bash
# Print a greeting to the universe
echo "Hello universe"
```

...console kodi misoli...

```console
$ <font color="#4E9A06">fastapi</font> run <u style="text-decoration-style:solid">main.py</u>
<span style="background-color:#009485"><font color="#D3D7CF"> FastAPI </font></span>  Starting server
        Searching for package file structure
```

...yana bir console misoli...

```console
// Create a directory "Code"
$ mkdir code
// Switch into that directory
$ cd code
```

...Python kodi misoli...

```Python
wont_work()  # This won't work 😱
works(foo="bar")  # This works 🎉
```

...tamom.

////

//// tab | Info

Kod bloklari içidagi kod özgartirilmaydi. Izohlar bundan mustasno.

`scripts/translate.py` umumiy promptidagi `### Content of code blocks` bölimiga qarang.

////

## Tab lar va rangli bloklar { #tabs-and-colored-boxes }

//// tab | Test

/// note | Eslatma
Namuna matn
///

/// note | Texnik tafsilotlar
Namuna matn
///

/// tip | Maslahat
Namuna matn
///

/// warning | Ogohlantiriş
Namuna matn
///

/// danger | Ogohlantiriş
Namuna matn
///

////

//// tab | Info

Tab va `Info`, `Note`, `Warning` kabi bloklarda sarlavha tarjimasini tik çiziqdan (`|`) keyin yozing.

`scripts/translate.py` umumiy promptidagi `### Special blocks` va `### Tab blocks` bölimlariga qarang.

////

## Web va içki havolalar { #web-and-internal-links }

//// tab | Test

Havolaning körinadigan matnini tarjima qiling. Manzil öz holida qoladi:

* [Yuqoridagi sarlavhaga havola](#code-snippets)
* [Içki havola](index.md#installation)
* [Taşqi havola](https://sqlmodel.tiangolo.com/)
* [Stil fayliga havola](https://fastapi.tiangolo.com/css/styles.css)
* [Skriptga havola](https://fastapi.tiangolo.com/js/logic.js)
* [Rasmga havola](https://fastapi.tiangolo.com/img/foo.jpg)

Quyidagi havolaning matnini tarjima qiling, manzilini esa tarjima sahifasiga yönaltiring:

* [FastAPI hujjatlariga havola](https://fastapi.tiangolo.com/uz/)

////

//// tab | Info

Havola matni tarjima qilinadi, manzili saqlanadi. FastAPI hujjatlaridagi sahifalarga olib boradigan mutlaq URL bundan mustasno. Ular tilga mos tarjimaga olib borişi kerak.

`scripts/translate.py` umumiy promptidagi `### Links` bölimiga qarang.

////

## HTML `abbr` elementlari { #html-abbr-elements }

//// tab | Test

Quyidagi ifodalar HTML `abbr` elementi bilan öralgan. Ayrimlari töqima:

### Qisqartmaning töliq yozilişi { #the-abbr-gives-a-full-phrase }

* <abbr title="Getting Things Done">GTD</abbr>
* <abbr title="less than"><code>lt</code></abbr>
* <abbr title="XML Web Token">XWT</abbr>
* <abbr title="Parallel Server Gateway Interface">PSGI</abbr>

### Qisqartmaning töliq yozilişi va izohi { #the-abbr-gives-a-full-phrase-and-an-explanation }

* <abbr title="Mozilla Developer Network: Firefox jamoasi tayyorlagan dasturçilar uçun hujjatlar">MDN</abbr>
* <abbr title="Input/Output: diskni öqiş yoki unga yoziş, tarmoq orqali aloqa">I/O</abbr>.

////

//// tab | Info

`abbr` elementining `title` atributi alohida körsatmalar asosida tarjima qilinadi.

Tarjimaga qöşimça `abbr` elementlari ham kiritilişi mumkin. Masalan, inglizça sözni izohlaş uçun. LLM ularni olib taşlamasligi kerak.

`scripts/translate.py` umumiy promptidagi `### HTML abbr elements` bölimiga qarang.

////

## HTML `dfn` elementlari { #html-dfn-elements }

* <dfn title="Bir-biriga ulangan va birgalikda işlaş uçun sozlangan kompyuterlar guruhi">cluster</dfn>
* <dfn title="Kiriş va çiqiş qatlamlari orasida köplab yaşirin qatlamlari bor sun’iy neyron tarmoq orqali murakkab içki tuzilmani örganadigan machine learning usuli">Deep Learning</dfn>

## Sarlavhalar { #headings }

//// tab | Test

### Web ilova yaratiş qöllanmasi { #develop-a-webapp-a-tutorial }

Salom.

### Type hint va type annotation { #type-hints-and-annotations }

Yana salom.

### Asosiy va merosxör class lar { #super-and-subclasses }

Yana salom.

////

//// tab | Info

Sarlavhalarda qat’iy qoida bitta: jingalak qavs içidagi `#` bilan boşlanadigan qism saqlanişi kerak. Şunda havolalar işlayveradi.

`scripts/translate.py` umumiy promptidagi `### Headings` bölimiga qarang.

Tilga xos körsatma misoli uçun `docs/de/llm-prompt.md` faylidagi `### Headings` bölimini köring.

////

## Hujjatlarda uçraydigan atamalar { #terms-used-in-the-docs }

//// tab | Test

* siz
* sizning

* masalan
* va hokazo

* `int` tipidagi `foo`
* `str` tipidagi `bar`
* `list` tipidagi `baz`

* FastAPI bilan işlaş qöllanmasi
* çuqurlaştirilgan qöllanma
* SQLModel hujjatlari
* API hujjatlari
* avtomatik hujjatlar

* Data Science
* Deep Learning
* Machine Learning
* Dependency Injection
* HTTP Basic authentication
* HTTP Digest
* ISO formati
* JSON Schema standarti
* JSON schema
* schema ta’rifi
* Password Flow
* mobil

* eskirgan
* loyihalangan
* yaroqsiz
* bajariliş paytida
* standart
* standart qiymat
* katta-kiçik harflarni farqlaydi
* katta-kiçik harflarni farqlamaydi

* ilovani işga tuşirib, request qabul qiliş
* sahifani taqdim etiş

* ilova
* ilova

* the request
* the response
* xato haqidagi response

* the path operation
* the path operation decorator
* the path operation function

* the body
* the request body
* the response body
* the JSON body
* the form body
* the file body
* funksiya tanasi

* the parameter
* the body parameter
* the path parameter
* the query parameter
* the cookie parameter
* the header parameter
* the form parameter
* funksiya parametri

* the event
* the startup event
* serverning işga tuşişi
* the shutdown event
* the lifespan event

* the handler
* the event handler
* the exception handler
* işlov beriş

* the model
* the Pydantic model
* the data model
* the database model
* the form model
* the model object

* the class
* the base class
* the parent class
* the subclass
* the child class
* the sibling class
* the class method

* the header
* the headers
* the authorization header
* the `Authorization` header
* the forwarded header

* the dependency injection system
* the dependency
* dependency sifatida işlatiladigan obyekt
* dependency ga tayanadigan obyekt

* I/O bound
* CPU bound
* concurrency
* parallelism
* multiprocessing

* the env var
* the environment variable
* `PATH`
* `PATH` özgaruvçisi

* the authentication
* the authentication provider
* the authorization
* the authorization form
* the authorization provider
* foydalanuvçi authentication dan ötadi
* tizim foydalanuvçining kimligini tekşiradi

* the CLI
* the command line interface

* the server
* the client

* the cloud provider
* the cloud service

* işlab çiqiş
* işlab çiqiş bosqiçlari

* the dict
* luğat
* the enumeration
* the enum
* the enum member

* the encoder
* the decoder
* kodlaş
* dekodlaş

* the exception
* exception kötariş

* the expression
* the statement

* the frontend
* the backend

* the GitHub discussion
* the GitHub issue

* unumdorlik
* unumdorlikni yaxşilaş

* the return type
* qaytarilgan qiymat

* xavfsizlik
* xavfsizlik sxemasi

* vazifa
* the background task
* the task function

* the template
* the template engine

* the type annotation
* the type hint

* the server worker
* the Uvicorn worker
* the Gunicorn Worker
* the worker process
* the worker class
* iş hajmi

* the deployment
* ilovani joylaştiriş

* the SDK
* the software development kit

* the `APIRouter`
* the `requirements.txt`
* the Bearer Token
* the breaking change
* xato
* tugma
* the callable
* kod
* the commit
* the context manager
* the coroutine
* the database session
* the disk
* the domain
* the engine
* taqlidiy X
* the HTTP GET method
* element
* kutubxona
* the lifespan
* the lock
* the middleware
* mobil ilova
* the module
* the mounting
* tarmoq
* the origin
* the override
* the payload
* protsessor
* the property
* the proxy
* the pull request
* the query
* the RAM
* masofadagi kompyuter
* the status code
* the string
* the tag
* the web framework
* the wildcard
* qaytariş
* tekşiriş

////

//// tab | Info

Bu hujjatlarda uçraydigan, asosan texnik atamalarning töliq yoki majburiy röyxati emas. U prompt muallifiga LLM qaysi atamalarda yordamga muhtojligini bilişga yordam beradi. Masalan, model yaxşi tarjimani har safar noqulay variantga almaştirsa yoki tilingizda sözga qöşimça qöşişda qiynalsa.

Misol uçun `docs/de/llm-prompt.md` faylidagi `### List of English terms and their preferred German translations` bölimiga qarang.

////
