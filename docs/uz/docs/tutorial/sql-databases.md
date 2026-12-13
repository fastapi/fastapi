# SQL (relyatsion) ma’lumotlar bazalari { #sql-relational-databases }

**FastAPI** bilan SQL bazasidan foydalaniş ixtiyoriy. Loyihangizga mos **istalgan ma’lumotlar bazasini** tanlay olasiz.

Bu bobda [SQLModel](https://sqlmodel.tiangolo.com/) yordamida ilova yaratamiz.

**SQLModel** [SQLAlchemy](https://www.sqlalchemy.org/) va Pydantic asosida qurilgan. Uni **FastAPI** muallifi aynan **SQL bazalari** bilan işlaydigan FastAPI ilovalari uçun yaratgan.

/// tip | Maslahat

Istagan SQL yoki NoSQL kutubxonangizdan foydalanişingiz mumkin. Ularning ayrimlari <abbr title="Object Relational Mapper — class lar SQL jadvallarini, ulardan yaratilgan obyektlar esa jadval qatorlarini ifodalaydigan kutubxona">ORM</abbr> deb ataladi. FastAPI tanlovni özingizga qoldiradi. 😎

///

SQLModel SQLAlchemy ga tayangani sababli **SQLAlchemy qöllaydigan istalgan baza** bilan işlaydi. Masalan:

* PostgreSQL
* MySQL
* SQLite
* Oracle
* Microsoft SQL Server va boşqalar.

Misolda **SQLite** işlatamiz. U butun bazani bitta faylda saqlaydi va Python ning özida SQLite bilan işlaş imkoniyati bor. Şuning uçun misolni köçirib, darhol işga tuşira olasiz.

Keyin ilovani production muhitiga joylaştirganingizda **PostgreSQL** kabi baza serverini tanlaşingiz mumkin.

/// tip | Maslahat

**FastAPI** va **PostgreSQL** asosida, frontend va qöşimça vositalari bilan loyiha yaratadigan rasmiy şablon bor: [https://github.com/fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template)

///

Bu qisqa kiriş qöllanmasi. Ma’lumotlar bazalari, SQL va murakkabroq imkoniyatlar haqida [SQLModel hujjatlarida](https://sqlmodel.tiangolo.com/) batafsil öqing.

## `SQLModel` ni örnatiş { #install-sqlmodel }

Loyihangizga `sqlmodel` qöşing:

<div class="termy">

```console
$ uv add sqlmodel
---> 100%
```

</div>

## Bitta model bilan ilova yaratiş { #create-the-app-with-a-single-model }

Avval ilovaning eng sodda versiyasini bitta **SQLModel** modeli bilan yaratamiz.

Keyin **bir neçta model** yordamida uni xavfsizroq qilamiz va imkoniyatlarini kengaytiramiz. 🤓

### Model yaratiş { #create-models }

`SQLModel` ni import qiling va baza uçun model yarating:

{* ../../docs_src/sql_databases/tutorial001.py ln[1:11] hl[7:11] *}

`Hero` class i Pydantic modeliga juda öxşaydi. Aslida uning özi ham *Pydantic modeli*.

Bir neçta farqi bor:

* `table=True` bu class *table model* ekanini bildiradi. U SQL bazasidagi **jadvalni** ifodalaydi. Oddiy Pydantic class esa faqat *data model* sifatida işlaydi.

* `Field(primary_key=True)` jadvalning **primary key** maydoni `id` ekanini bildiradi. Primary key haqida SQLModel hujjatlarida batafsil ma’lumot bor.

    **Eslatma.** Python kodida obyektni `id` bermasdan (`id=None`) yarata oliş uçun primary key maydonining tipi `int | None` deb yozilgan. Bazaga saqlanganda `id` ni **bazaning özi yaratadi**. SQLModel buni hisobga olib, baza schema sida ustunni **NULL qabul qilmaydigan `INTEGER`** qilib belgilaydi. [SQLModel ning primary key haqidagi hujjatlari](https://sqlmodel.tiangolo.com/tutorial/create-db-and-table/#primary-key-id).

* `Field(index=True)` SQLModel ga şu ustun uçun **SQL index** yaratişni buyuradi. Ma’lumotni ustun qiymati böyiça qidirganda index kerakli qatorlarni tezroq topişga yordam beradi.

    SQLModel `str` tipidagi maydonga bazada `TEXT` (ayrim bazalarda `VARCHAR`) tipi mos kelişini biladi.

### Engine yaratiş { #create-an-engine }

SQLModel dagi `engine` aslida SQLAlchemy ning `engine` obyektidir. U **baza bilan ulanişlarni** boşqaradi.

Kodingizning barça qismlari ayni bazaga ulanişi uçun **bitta `engine` obyekti** yetarli.

{* ../../docs_src/sql_databases/tutorial001.py ln[14:18] hl[14:15,17:18] *}

`check_same_thread=False` sozlamasi FastAPI ga bir SQLite bazasi bilan turli thread lardan işlaşga imkon beradi. Bunga sabab — **bitta request** qayta işlanganda ham, masalan, dependency lar bajarilayotganda **bir neçta thread** qatnaşişi mumkin.

Quyida kodni har bir request uçun **bittadan SQLModel session** işlatiladigan qilib yozamiz. Şu tariqa `check_same_thread` yordamida közlangan ehtiyot çorasiga amal qilamiz.

### Jadvallarni yaratiş { #create-the-tables }

Endi barça *table model* lar uçun **jadval yaratadigan** funksiya qöşamiz. U `SQLModel.metadata.create_all(engine)` ni çaqiradi.

{* ../../docs_src/sql_databases/tutorial001.py ln[21:22] hl[21:22] *}

### Session beradigan dependency yaratiş { #create-a-session-dependency }

**`Session`** obyektlarni **xotirada saqlaydi**, ma’lumotdagi özgarişlarni kuzatadi va baza bilan muloqot qiliş uçun **`engine` dan foydalanadi**.

`yield` yordamida FastAPI **dependency** yaratamiz. U har bir request ga yangi `Session` beradi. Natijada bir request doirasida bitta session işlatiladi. 🤓

Keyingi kodda bu dependency ni yozib yuriş oson bölişi uçun uni `Annotated` orqali `SessionDep` deb nomlaymiz.

{* ../../docs_src/sql_databases/tutorial001.py ln[25:30]  hl[25:27,30] *}

### Ilova işga tuşayotganda jadvallarni yaratiş { #create-database-tables-on-startup }

Ilova işga tuşganida bazadagi jadvallarni yaratamiz.

{* ../../docs_src/sql_databases/tutorial001.py ln[32:37] hl[35:37] *}

Buning uçun jadval yaratadigan funksiyani startup hodisasiga boğladik.

Production muhitida odatda ilovani işga tuşirişdan oldin migration script bajariladi. 🤓

/// tip | Maslahat

SQLModel da Alembic ustiga qurilgan migration vositalari bölişi rejalaştirilgan. Hozirça [Alembic](https://alembic.sqlalchemy.org/en/latest/) dan bevosita foydalana olasiz.

///

### Qahramon yaratiş { #create-a-hero }

Har bir SQLModel modeli ayni paytda Pydantic modeli hamdir. Şuning uçun uni Pydantic modeli keladigan **type annotation** larda işlatişingiz mumkin.

Masalan, parametr tipi `Hero` bölsa, FastAPI uning qiymatini **JSON body** dan öqiydi.

Uni funksiyaning **return type** i sifatida ham belgilasa böladi. Şunda avtomatik API hujjatlarida qaytadigan ma’lumotning tuzilişi körinadi.

{* ../../docs_src/sql_databases/tutorial001.py ln[40:45] hl[40:45] *}

Bu yerda `SessionDep` orqali olingan `Session` obyektiga yangi `Hero` ni qöşamiz. Özgarişlarni bazaga saqlaymiz (commit), `hero` ni bazadagi qiymatlar bilan yangilaymiz (refresh) va uni qaytaramiz.

### Qahramonlar röyxatini öqiş { #read-heroes }

`select()` yordamida bazadan `Hero` obyektlarini **öqiymiz**. Natijani sahifalarga ajratiş uçun `limit` va `offset` parametrlarini beriş mumkin.

{* ../../docs_src/sql_databases/tutorial001.py ln[48:55] hl[51:52,54] *}

### Bitta qahramonni öqiş { #read-one-hero }

Bazadan bitta `Hero` obyektini ham **öqişimiz** mumkin:

{* ../../docs_src/sql_databases/tutorial001.py ln[58:63] hl[60] *}

### Qahramonni öçiriş { #delete-a-hero }

`Hero` obyektini **öçiriş** ham mumkin:

{* ../../docs_src/sql_databases/tutorial001.py ln[66:73] hl[71] *}

### Ilovani işga tuşiriş { #run-the-app }

Ilovani quyidagi buyruq bilan işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

Keyin `/docs` sahifasini oçing. **FastAPI** ayni **modellardan** API ni **hujjatlaştiriş**, ma’lumotni **tekşiriş** (validation) va **javob formatiga ötkaziş** (serialization) uçun foydalanadi.

<div class="screenshot">
<img src="/img/tutorial/sql-databases/image01.png">
</div>

## Ilovani bir neçta model bilan yangilaş { #update-the-app-with-multiple-models }

Endi ilovani biroz **refactor** qilib, **xavfsizligini** oşiramiz va **imkoniyatlarini** kengaytiramiz.

Avvalgi versiyaning hujjatlarida client yangi `Hero` yaratganda `id` ni özi tanlay olişini körasiz. 😱

Bunga yöl qöymaslik kerak: client bazada allaqaçon band bölgan `id` ni yuborişi mumkin. `id` ni **backend yoki ma’lumotlar bazasi** belgilaşi kerak.

Bundan taşqari, qahramon uçun `secret_name` saqlayapmiz, lekin uni hamma javobda qaytaryapmiz. Bunday ismni **maxfiy** deb bölmaydi. 😅

Bir neçta **qöşimça model** yaratib, ikkala masalani ham hal qilamiz. SQLModel şu yerda ayniqsa qöl keladi. ✨

### Bir neçta model yaratiş { #create-multiple-models }

**SQLModel** da `table=True` bilan e’lon qilingan class — **table model**.

`table=True` siz e’lon qilingani esa **data model**. Bu aslida bir neçta kiçik qöşimça imkoniyatga ega Pydantic modeli. 🤓

SQLModel da **meros oliş** orqali har bir modelda öşa maydonlarni qaytadan yozişning **oldini olamiz**.

#### `HeroBase` — asosiy class { #herobase-the-base-class }

Barça modellarda **umumiy bölgan maydonlarni** `HeroBase` ga joylaştiramiz:

* `name`
* `age`

{* ../../docs_src/sql_databases/tutorial002.py ln[7:9] hl[7:9] *}

#### `Hero` — *table model* { #hero-the-table-model }

Endi bazadagi jadvalni ifodalaydigan `Hero` modelini yaratamiz. Unda boşqa modellarning hammasida ham uçramaydigan **qöşimça maydonlar** bor:

* `id`
* `secret_name`

`Hero` modeli `HeroBase` dan meros olgani uçun undagi **maydonlarga ham ega**. `Hero` ning töliq maydonlar röyxati:

* `id`
* `name`
* `age`
* `secret_name`

{* ../../docs_src/sql_databases/tutorial002.py ln[7:14] hl[12:14] *}

#### `HeroPublic` — clientga qaytariladigan *data model* { #heropublic-the-public-data-model }

Keyingi model — `HeroPublic`. API clientlariga **qaytadigan** ma’lumotni şu model belgilaydi.

`HeroBase` kabi bu modelda ham `secret_name` maydoni yöq.

Endi qahramonlarning asl ismlari sir qoladi! 🥷

Bu yerda `id: int` deb alohida belgilaymiz. Bu API clientlari uçun **kafolat**: javobda `id` doim mavjud, tipi `int` böladi va qiymati heç qaçon `None` bölmaydi.

/// tip | Maslahat

Javob modeli qiymat har doim mavjudligini va tipi `int` bölişini kafolatlasa, client `None` holatini alohida tekşirmaydi. Bu uning kodini soddalaştiradi.

**Avtomatik yaratilgan client** interfeyslari ham soddalaşadi. Şunda dasturçilarga API bilan işlaş osonroq böladi. 😎

///

`HeroPublic` da `HeroBase` maydonlariga qöşimça ravişda tipi faqat `int` böladigan `id` bor:

* `id`
* `name`
* `age`

{* ../../docs_src/sql_databases/tutorial002.py ln[7:18] hl[17:18] *}

#### `HeroCreate` — qahramon yaratiş uçun *data model* { #herocreate-the-data-model-to-create-a-hero }

`HeroCreate` client yuborgan ma’lumotni **tekşiradi**.

Unda `HeroBase` maydonlaridan taşqari `secret_name` ham bor.

Client **yangi qahramon yaratayotganda** `secret_name` ni yuboradi. Bu qiymat bazada saqlanadi, lekin API clientga maxfiy ismni qaytarmaydi.

/// tip | Maslahat

**Parollar** bilan ham xuddi şunday işlang: parolni qabul qiling, lekin API javobida qaytarmang.

Saqlaşdan avval parolning **hash** qiymatini hisoblang. **Parolni heç qaçon oçiq matn körinişida saqlamang.**

///

`HeroCreate` maydonlari:

* `name`
* `age`
* `secret_name`

{* ../../docs_src/sql_databases/tutorial002.py ln[7:22] hl[21:22] *}

#### `HeroUpdate` — qahramonni yangilaş uçun *data model* { #heroupdate-the-data-model-to-update-a-hero }

Ilovaning oldingi versiyasida **qahramonni yangilaş** imkoni yöq edi. **Alohida modellar** bilan uni ham qöşa olamiz. 🎉

`HeroUpdate` da yangi qahramon yaratiş uçun işlatiladigan **barça maydonlar** bor, lekin bu safar **hammasi ixtiyoriy**: har birining standart qiymati bor. Demak, faqat özgartirmoqçi bölgan maydonlarni yubora olasiz.

Har bir maydonning **ta’rifi özgargan**: uning tipi endi `None` ni ham qabul qiladi va standart qiymati `None`. Şu sababli ularni **qayta e’lon qilamiz**.

Hamma maydonni qayta yozganimiz uçun `HeroBase` dan meros oliş majburiy emas. Misolda modellar bir xil uslubda bölişi uçun meros olişni qoldirdik. Bu tanlov özingizga boğliq. 🤷

`HeroUpdate` maydonlari:

* `name`
* `age`
* `secret_name`

{* ../../docs_src/sql_databases/tutorial002.py ln[7:28] hl[25:28] *}

### `HeroCreate` bilan yaratiş va `HeroPublic` qaytariş { #create-with-herocreate-and-return-a-heropublic }

Endi **bir neçta model** bor. Ilovaning ulardan foydalanadigan qismlarini yangilaymiz.

Request body ni `HeroCreate` *data model* orqali qabul qilamiz. Undan `Hero` *table model* obyektini yaratamiz.

Yangi `Hero` modelida client yuborgan maydonlar böladi, `id` qiymatini esa baza yaratadi.

Funksiya `Hero` jadval obyektining özini qaytaradi. `response_model` sifatida `HeroPublic` belgilanganligi uçun **FastAPI** natijani `HeroPublic` asosida tekşiradi va javob formatiga ötkazadi.

{* ../../docs_src/sql_databases/tutorial002.py ln[56:62] hl[56:58] *}

/// tip | Maslahat

Bu safar **return type annotation** sifatida `-> HeroPublic` emas, `response_model=HeroPublic` yozamiz. Sababi, funksiya amalda `HeroPublic` obyektini qaytarmaydi.

`-> HeroPublic` deb yozsak, muharrir va linter xatoni töğri körsatadi: funksiya aslida `Hero` qaytaryapti.

`response_model` orqali **FastAPI** ga javobni qaysi model böyiça tayyorlaşni aytamiz. Bu muharrir va boşqa vositalar foydalanadigan type annotation larga xalaqit bermaydi.

///

### `HeroPublic` bilan qahramonlar röyxatini öqiş { #read-heroes-with-heropublic }

`Hero` obyektlarini avvalgidek **öqiymiz**. Natijani töğri tekşiriş va javob formatiga ötkaziş uçun `response_model=list[HeroPublic]` belgilaymiz.

{* ../../docs_src/sql_databases/tutorial002.py ln[65:72] hl[65] *}

### `HeroPublic` bilan bitta qahramonni öqiş { #read-one-hero-with-heropublic }

Bitta qahramonni **öqiymiz**:

{* ../../docs_src/sql_databases/tutorial002.py ln[75:80] hl[77] *}

### `HeroUpdate` bilan qahramonni yangilaş { #update-a-hero-with-heroupdate }

**Qahramonni yangilaş** uçun HTTP `PATCH` operation dan foydalanamiz.

Client bergan ma’lumotni `dict` körinişida olamiz. Bu yerda **faqat client yuborgan maydonlar** kerak. Yuborilmagan maydonning standart qiymati röyxatga kirib qolmasligi uçun `exclude_unset=True` ni beramiz. 🪄

Söng `hero_db.sqlmodel_update(hero_data)` orqali `hero_db` obyektini `hero_data` dagi qiymatlar bilan yangilaymiz.

{* ../../docs_src/sql_databases/tutorial002.py ln[83:93] hl[83:84,88:89] *}

### Qahramonni öçirişga qaytamiz { #delete-a-hero-again }

Qahramonni **öçiriş** avvalgidek bajariladi.

Bu safar hamma joyini qayta yozavermaymiz. 😅

{* ../../docs_src/sql_databases/tutorial002.py ln[96:103] hl[101] *}

### Ilovani qayta işga tuşiriş { #run-the-app-again }

Ilovani yana işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

`/docs` sahifasida yangilangan API hujjatlarini körasiz. Masalan, qahramon yaratişda endi clientdan `id` söralmaydi.

<div class="screenshot">
<img src="/img/tutorial/sql-databases/image02.png">
</div>

## Xulosa { #recap }

SQL bazasi bilan işlaşda [**SQLModel**](https://sqlmodel.tiangolo.com/) dan foydalanib, *data model* va *table model* orqali kodingizni soddalaştira olasiz.

**SQLModel** hujjatlarida bu mavzu batafsilroq yoritilgan. [SQLModel bilan **FastAPI** ni birga işlatiş qöllanmasini](https://sqlmodel.tiangolo.com/tutorial/fastapi/) ham öqib çiqing. 🚀
