# Muqobil vositalar, ilhom manbalari va taqqoslaş { #alternatives-inspiration-and-comparisons }

**FastAPI** yaratilişiga nimalar turtki böldi? U muqobil vositalardan nimasi bilan farq qiladi va ulardan qaysi ğoyalarni oldi?

## Kiriş { #intro }

Boşqalarning avval qilgan işlari bölmaganda **FastAPI** ham bölmas edi.

Undan oldin yaratilgan köplab vositalar bu loyihaga ilhom berdi.

Bir neça yil yangi framework yaratişga şoşilmadim. Avval **FastAPI** dagi imkoniyatlarni turli framework, plug-in va vositalar yordamida amalga oşirişga urinib körganman.

Oxiri bu imkoniyatlarni bir joyga jamlaydigan vosita yaratiş zarur böldi. Avvalgi loyihalarning eng yaxşi ğoyalarini ilgari mavjud bölmagan til imkoniyatlari (Python 3.6+ type hint lari) bilan birlaştiriş mumkin edi.

## Avvalgi vositalar { #previous-tools }

### [Django](https://www.djangoproject.com/) { #django }

Django eng ommabop Python framework hisoblanadi. Unga köp dasturçilar işonadi, Instagram kabi tizimlar uning yordamida yaratilgan.

Django MySQL va PostgreSQL kabi relyatsion bazalar bilan ança çambarças boğlangan. Şuning uçun Couchbase, MongoDB yoki Cassandra kabi NoSQL bazani asosiy saqlaş tizimi qiliş oson emas.

Django backend da HTML yaratiş uçun işlab çiqilgan. React, Vue.js va Angular kabi zamonaviy frontend yoki <abbr title="Internet of Things">IoT</abbr> qurilmalari kabi boşqa tizimlar foydalanadigan API lar dastlab uning asosiy maqsadi bölmagan.

### [Django REST Framework](https://www.django-rest-framework.org/) { #django-rest-framework }

Django REST Framework Django ning API imkoniyatlarini kengaytirib, uning asosida web API yaratiş uçun moslaşuvçan vositalar töplamini taqdim etdi.

Undan Mozilla, Red Hat va Eventbrite kabi köplab kompaniyalar foydalanadi.

U **avtomatik API hujjatlari** ning dastlabki namunalaridan biri edi. Aynan şu ğoya **FastAPI** ga olib kelgan izlanişlarimga turtki bergan.

/// note | Eslatma

Django REST Framework muallifi — Tom Christie. **FastAPI** tayanadigan Starlette va Uvicorn ni ham u yaratgan.

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

API hujjatlari uçun avtomatik web interfeys taqdim etiş.

///

### [Flask](https://flask.palletsprojects.com) { #flask }

Flask — microframework. Django bilan birga keladigan ma’lumotlar bazasi integratsiyasi va köp imkoniyatlar unda tayyor holda yöq.

Bu soddalik va erkinlik tufayli, masalan, NoSQL bazani asosiy saqlaş tizimi sifatida işlatiş mumkin.

Flask sodda va örganiş oson, lekin hujjatlarining ayrim qismlarida texnik tafsilotlar köpayadi.

Uni ma’lumotlar bazasi, foydalanuvçilarni boşqariş yoki Django da tayyor keladigan boşqa vositalar kerak bölmagan ilovalarda ham köp işlatişadi. Zarur imkoniyatlar plug-in orqali qöşilişi mumkin.

Qismlarning mustaqilligi va microframework ni faqat kerakli imkoniyatlar bilan kengaytira oliş — saqlab qolişni istagan asosiy xususiyatim edi.

Flask ning soddaligi API qurişga mos tuyuldi. Keyingi qadam Flask uçun “Django REST Framework” ga öxşaş vosita izlaş edi.

/// tip | **FastAPI** ga turtki bergan ğoyalar

Microframework sifatida kerakli qismlar va vositalarni erkin birlaştirişga imkon beriş.

Sodda, qulay routing tizimi yaratiş.

///

### [Requests](https://requests.readthedocs.io) { #requests }

**Requests** va **FastAPI** turli vazifalarni hal qiladi. Şu sababli ular bir-birining örnini bosmaydi.

Aksinça, FastAPI ilovasining *içida* Requests ni işlatiş odatiy hol.

Şunday bölsa-da, Requests FastAPI ga ançagina ilhom berdi.

**Requests** — API bilan *aloqa qiliş* uçun client kutubxonasi. **FastAPI** esa server tomonida API *yaratiş* uçun kutubxona.

Ular bir aloqaning ikki uçida işlaydi va bir-birini töldiradi.

Requests dan foydalaniş oson. Standart sozlamalari örinli, kerak bölsa xatti-harakatini batafsil özgartiriş ham mumkin.

Rasmiy saytda ham şu sababli quyidagi fikr keltirilgan:

> Requests — Python tarixida eng köp yuklab olingan paketlardan biri.

Masalan, `GET` request yuboriş uçun juda oz kod yetadi:

```Python
response = requests.get("http://example.com/some/url")
```

FastAPI tomonida unga mos *path operation* quyidagiça körinadi:

```Python hl_lines="1"
@app.get("/some/url")
def read_url():
    return {"message": "Hello World"}
```

`requests.get(...)` va `@app.get(...)` yozuvlari qançalik öxşaşligiga qarang.

/// tip | **FastAPI** ga turtki bergan ğoyalar

* API ni sodda va tuşunarli qiliş.
* HTTP method nomlarini (operation larni) bevosita va oson anglaşiladigan tarzda işlatiş.
* Oqilona standart qiymatlar bilan birga keng sozlaş imkonini beriş.

///

### [Swagger](https://swagger.io/) / [OpenAPI](https://github.com/OAI/OpenAPI-Specification/) { #swagger-openapi }

Django REST Framework da menga eng kerakli imkoniyat avtomatik API hujjatlari edi.

Keyin API ni JSON yoki YAML (JSON ning kengaytmasi) bilan hujjatlaştiriş uçun Swagger nomli standart borligini bildim.

Swagger asosidagi API lar uçun tayyor web interfeys ham bor edi. Demak, API uçun Swagger hujjatini yaratgan zahoti öşa interfeysdan ham foydalaniş mumkin edi.

Keyinroq Swagger Linux Foundation ga topşirildi va OpenAPI deb qayta nomlandi.

Şu sababli 2.0 versiyasi haqida gapirganda “Swagger”, 3 va undan yuqori versiyalar uçun esa “OpenAPI” deyiş keng tarqalgan.

/// tip | **FastAPI** ga turtki bergan ğoyalar

API spetsifikatsiyalari uçun oçiq standartni qabul qiliş.

Standartga tayangan hujjat interfeyslarini qöşiş:

* [Swagger UI](https://github.com/swagger-api/swagger-ui)
* [ReDoc](https://github.com/Redocly/redoc)

Bu ikkalasi ommabop va barqaror bölgani uçun tanlangan. Qidirsangiz **FastAPI** bilan işlatib böladigan yana önlab OpenAPI interfeyslarini topasiz.

///

### Flask asosidagi REST framework lar { #flask-rest-frameworks }

Flask uçun bir neça REST framework bor. Ularni sinçiklab örganganda köpi rivojlantirişdan töxtagani va muhim muammolari yeçilmay qolganini kördim. Bu ularni maqsadimga yaroqsiz qilardi.

### [Marshmallow](https://marshmallow.readthedocs.io/en/stable/) { #marshmallow }

API ga kerakli asosiy imkoniyatlardan biri — ma’lumotni <dfn title="marshalling yoki conversion deb ham ataladi">serialization</dfn> qiliş. Bunda Python kodidagi qiymat tarmoq orqali uzatiladigan körinişga ötkaziladi. Masalan, bazadan olingan obyekt JSON obyektiga, `datetime` qiymati esa satrga aylantiriladi.

Yana biri — validation. Bu qiymatlarning belgilangan talablarga mosligini tekşirişdir. Masalan, maydon tasodifiy satr emas, `int` bölişi kerak. Bu, ayniqsa, kiruvçi ma’lumotda muhim.

Avtomatik validation tizimisiz barça tekşiruvlarni qölda yozişga töğri keladi.

Marshmallow aynan şularni hal qiliş uçun yaratilgan. Bu yaxşi kutubxonadan avval köp foydalanganman.

Lekin Marshmallow Python type hint laridan oldin yaratilgan edi. Har bir <dfn title="ma’lumot tuzilişining ta’rifi">schema</dfn> ni belgilaşda Marshmallow bergan alohida vosita va class lardan foydalaniş kerak.

/// tip | **FastAPI** ga turtki bergan ğoyalar

Ma’lumot tipi va validation ni avtomatik ta’minlaydigan schema larni kodda belgilaş.

///

### [Webargs](https://webargs.readthedocs.io/en/latest/) { #webargs }

API ga kiruvçi request ma’lumotini <dfn title="öqib, Python qiymatiga ötkaziş">parsing</dfn> qiliş ham zarur.

Webargs aynan şu vazifani Flask va yana bir neçta framework bilan bajaradi.

Validation uçun içkarida Marshmallow işlatiladi. Ikki loyihaning mualliflari ham bir.

**FastAPI** dan oldin bu qulay vositadan ham köp foydalanganman.

/// note | Eslatma

Webargs ni Marshmallow mualliflari yaratgan.

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

Kiruvçi request ma’lumotini avtomatik tekşiriş.

///

### [APISpec](https://apispec.readthedocs.io/en/stable/) { #apispec }

Marshmallow va Webargs plug-in sifatida validation, parsing va serialization ni ta’minlaydi.

Hujjat yetişmayotgan edi. Şu vazifa uçun APISpec yaratildi.

U bir neçta framework ga plug-in sifatida ulanadi (Starlette uçun ham varianti bor).

Route ga işlov beradigan har bir funksiya docstring ida schema ni YAML körinişida yozasiz.

APISpec undan OpenAPI schema yaratadi.

Flask, Starlette, Responder va boşqalarda jarayon şunday.

Ammo bu yana Python satri içida alohida sintaksis (katta YAML parçasi) yoziş zaruratini tuğdiradi.

Muharrir bunga deyarli yordam berolmaydi. Parametrlar yoki Marshmallow schema özgarsa-yu, YAML docstring yangilanmasa, avtomatik yaratilgan schema eskirib qoladi.

/// note | Eslatma

APISpec ni ham Marshmallow mualliflari yaratgan.

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

API uçun oçiq standart — OpenAPI ni qöllaş.

///

### [Flask-apispec](https://flask-apispec.readthedocs.io/en/latest/) { #flask-apispec }

Flask-apispec — Webargs, Marshmallow va APISpec ni bir-biriga ulaydigan Flask plug-in.

Webargs va Marshmallow dagi ma’lumotdan foydalanib, APISpec orqali avtomatik OpenAPI schema yaratadi.

Bu yaxşi, lekin yetarli e’tibor olmagan vosita. Köp Flask plug-in laridan ham ommaboproq bölişga arziydi. Balki hujjatlari juda qisqa va mavhum yozilgani bunga sababdir.

Şu integratsiya tufayli Python docstring içida alohida YAML yozişga hojat qolmadi.

**FastAPI** ni qurgunimga qadar Flask, Flask-apispec, Marshmallow va Webargs mening sevimli backend stack im edi.

Uning asosida bir neçta Flask full-stack generator paydo böldi. Men va bir neçta boşqa jamoa foydalangan asosiy stack lar:

* [https://github.com/tiangolo/full-stack](https://github.com/tiangolo/full-stack)
* [https://github.com/tiangolo/full-stack-flask-couchbase](https://github.com/tiangolo/full-stack-flask-couchbase)
* [https://github.com/tiangolo/full-stack-flask-couchdb](https://github.com/tiangolo/full-stack-flask-couchdb)

Ular keyinça [**FastAPI** loyiha generatorlari](project-generation.md) uçun ham asos böldi.

/// note | Eslatma

Flask-apispec ni ham Marshmallow mualliflari yaratgan.

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

Serialization va validation ni belgilaydigan kodning özidan avtomatik OpenAPI schema hosil qiliş.

///

### [NestJS](https://nestjs.com/) va [Angular](https://angular.dev/) { #nestjs-and-angular }

NestJS Python da yozilmagan. U Angular dan ilhomlangan JavaScript (TypeScript) asosidagi NodeJS framework.

Uning ayrim imkoniyatlari Flask-apispec bilan bajariladigan işga öxşaydi.

Angular 2 dan ilhomlangan dependency injection tizimi bor. Bunda men biladigan boşqa şunday tizimlardagi kabi injectables oldindan röyxatga olinadi. Natijada köproq va takroriy kod yoziladi.

Parametrlar Python type hint lariga öxşaş TypeScript tiplari bilan ifodalangani uçun muharrir yordami yaxşi.

Ammo JavaScript ga kompilyatsiyadan keyin TypeScript tip ma’lumoti saqlanmaydi. Validation, serialization va hujjatlar uçun bir xil tipning özi yetmaydi. Buning ustiga ayrim loyiha qarorlari sabab avtomatik schema, validation va serialization uçun köp joyga decorator qöyiş kerak. Yozuv ança uzun çiqadi.

Içma-iç modellar bilan işlaş ham qiyin. Request JSON body içidagi maydon yana bir JSON obyektini saqlasa, uni tölaqonli hujjatlaştirib, tekşirib bölmaydi.

/// tip | **FastAPI** ga turtki bergan ğoyalar

Muharrir yordami uçun Python tiplaridan foydalaniş.

Kuçli dependency injection yaratiş va kod takrorini qisqartiriş.

///

### [Sanic](https://sanic.readthedocs.io/en/latest/) { #sanic }

Sanic `asyncio` asosidagi ilk öta tezkor Python framework laridan biri edi. U Flask ga öxşatib loyihalangan.

/// note | Texnik tafsilotlar

Standart Python `asyncio` event loop örniga [`uvloop`](https://github.com/MagicStack/uvloop) işlatilgani uning tezligiga sabab böldi.

Sanic Uvicorn va Starlette ga ilhom berdi. Oçiq benchmark larda ular Sanic dan tezroq.

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

Juda yuqori unumdorlikka erişiş.

Uçinçi tomon sinovlarida eng tezkor framework sifatida köringan Starlette şu sababli **FastAPI** ning asosiga aylandi.

///

### [Falcon](https://falconframework.org/) { #falcon }

Falcon — yuqori unumdorlikka ega yana bir Python framework. U ixçam bölib, Hug kabi framework lar uçun poydevor vazifasini bajaradi.

Funksiyaga request va response nomli ikkita parametr beriladi. Request dan ma’lumotni öqiysiz, response ga yozasiz. Bunday tuzilişda request parametrlari va body ni standart Python type hint bilan funksiya parametri sifatida e’lon qilib bölmaydi.

Validation, serialization va hujjatlarni qölda yoziş yoki Hug kabi Falcon ustiga qurilgan framework dan foydalaniş kerak. Request va response obyektlarini parametr sifatida beradigan öxşaş framework larda ham şu farq bor.

/// tip | **FastAPI** ga turtki bergan ğoyalar

Yuqori unumdorlikka erişiş yölini topiş.

Hug (özi Falcon ga asoslangan) bilan birga funksiyalarda `response` parametrini e’lon qiliş ğoyasini berdi.

FastAPI da u ixtiyoriy. Asosan header, cookie va muqobil status code beriş uçun işlatiladi.

///

### [Molten](https://moltenframework.com/) { #molten }

**FastAPI** ning dastlabki bosqiçlarida Molten bilan tanişdim. Unda öxşaş ğoyalar bor edi:

* Python type hint lariga tayaniş.
* Şu tiplar asosida validation va hujjatlar yaratiş.
* Dependency Injection tizimi.

Molten ma’lumotni tekşiriş, serialization va hujjatlaştiriş uçun Pydantic kabi taşqi kutubxona örniga öz tizimini işlatadi. Natijada tip e’lonlarini boşqa joyda qayta işlatiş qiyinroq.

U köproq sozlama talab qiladi. ASGI örniga WSGI ga tayangani uçun Uvicorn, Starlette va Sanic kabi vositalarning yuqori unumdorligidan foydalanişga möljallanmagan.

Dependency lar oldindan röyxatga olinadi va e’lon qilingan tipga qarab tanlanadi. Şu tufayli bitta tipni beradigan ikki xil komponentni e’lon qilib bölmaydi.

Route lar bir joyda, ularning funksiyalari esa boşqa joyda e’lon qilinadi. Flask va Starlette dagi kabi funksiya ustiga decorator yozilmaydi. Django ga yaqin bu usul bir-biriga tegişli qismlarni kodda ajratib qöyadi.

/// tip | **FastAPI** ga turtki bergan ğoyalar

Model atributining “standart qiymati” orqali tip uçun qöşimça validation qoidalarini belgilaş. Bu muharrir yordamini yaxşilaydi. Ilgari Pydantic da bunday imkoniyat yöq edi.

Şu ğoya Pydantic ning ayrim qismlarini özgartirişga sabab böldi. Hozir u ham validation ni şu usulda e’lon qiliş imkonini beradi.

///

### [Hug](https://github.com/hugapi/hug) { #hug }

Hug Python type hint bilan API parametr tiplarini e’lon qilişni taklif etgan dastlabki framework lardan edi. Bu ğoyani keyin boşqa vositalar ham qölladi.

Standart Python tiplari örniga öz tiplarini işlatsa ham, bu katta qadam edi.

Butun API ni JSON da ifodalovçi maxsus schema ni avtomatik yaratgan ilk framework lardan biri ham Hug edi.

Bu schema OpenAPI yoki JSON Schema standartlariga tayanmagani uçun Swagger UI kabi vositalar bilan boğlaş oson emas edi. Şunga qaramay, ğoya juda yangiça edi.

Hug ning kam uçraydigan xususiyati — bir framework bilan API va CLI yaratiş mumkin.

Sinxron Python web framework lari uçun avvalgi WSGI standartiga tayangani sababli WebSocket va ayrim boşqa imkoniyatlar mavjud emas. Unumdorligi esa yuqori.

/// note | Eslatma

Hug va Python fayllaridagi importlarni avtomatik tartiblaydigan [`isort`](https://github.com/PyCQA/isort) vositasi muallifi — Timothy Crosley.

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

Hug APIStar ning ayrim qismlariga ilhom berdi. Şu ikkisi menga eng istiqbolli vositalar bölib tuyulgandi.

Hug ta’sirida **FastAPI** parametrlari Python type hint bilan e’lon qilinadi va API tavsiflovçi schema avtomatik yaratiladi.

Funksiyaga `response` parametrini berib, header va cookie örnatiş ğoyasi ham Hug dan kelgan.

///

### [APIStar](https://github.com/encode/apistar) (<= 0.5) { #apistar-0-5 }

**FastAPI** ni yaratişga qaror qilişimdan sal oldin **APIStar** serverini topdim. Dizayni puxta edi, izlagan imkoniyatlarimning deyarli hammasi bor edi.

NestJS va Molten dan avval körgan ilk misollarimdan biri şu edi: parametr va request lar Python type hint bilan e’lon qilinardi. U bilan Hug ni bir vaqtda topdim. APIStar esa OpenAPI standartini işlatardi.

Bir xil type hint lar validation, serialization va OpenAPI schema yaratiş uçun turli joylarda işlatilardi.

Body schema ni e’lon qiliş Pydantic dagi kabi Python type hint ga tayanmasdi, Marshmallow ga öxşardi. Muharrir yordami içkarida sustroq edi, ammo APIStar baribir eng yaxşi tanlov edi.

Öşa paytda benchmark larda undan faqat Starlette tezroq edi.

Dastlab avtomatik hujjatlar web interfeysi yöq edi. Lekin Swagger UI ni qöşa olişimni bilardim.

Unda dependency injection bor edi. Yuqoridagi ayrim vositalar kabi komponentlarni oldindan röyxatga oliş talab qilinardi. Şunday bölsa ham bu katta qulaylik edi.

Uni töliq loyihada işlata olmadim. Xavfsizlik integratsiyasi yetişmagani uçun Flask-apispec asosidagi full-stack generatorlarimni töla almaştira olmasdi. Bu imkoniyatni qöşadigan pull request tayyorlaş navbatdagi rejalarimdan biri edi.

Keyin loyihaning yönalişi özgardi.

Muallif butun e’tiborini Starlette ga qaratişi kerak böldi. APIStar web API framework sifatida rivojlantirilmay qoldi.

Hozir APIStar — OpenAPI spetsifikatsiyalarini tekşiradigan vositalar töplami.

/// note | Eslatma

APIStar muallifi Tom Christie quyidagilarni ham yaratgan:

* Django REST Framework
* **FastAPI** tayanadigan Starlette
* Starlette va **FastAPI** foydalanadigan Uvicorn

///

/// tip | **FastAPI** ga turtki bergan ğoyalar

**FastAPI** ning özi yaralişiga turtki böldi.

Bitta Python tipi orqali validation, serialization va hujjatlarni e’lon qiliş hamda bir vaqtda muharrir yordamini oliş menga juda ajoyib ğoya bölib tuyuldi.

Öxşaş framework ni uzoq qidirib, köp variantlarni sinab körganimdan keyin APIStar eng yaxşi tanlov edi.

APIStar server sifatida faoliyatini tugatdi. Uning örniga bunday tizim uçun yaxşiroq asos böla oladigan Starlette paydo böldi. Bu **FastAPI** ni yaratişga oxirgi turtki edi.

Men **FastAPI** ni APIStar ning ma’naviy davomçisi deb bilaman. Avvalgi vositalardan olingan saboqlar asosida imkoniyatlar, tip tizimi va boşqa qismlar rivojlantirildi va kengaytirildi.

///

## **FastAPI** foydalanadigan vositalar { #used-by-fastapi }

### [Pydantic](https://pydantic.dev/docs/) { #pydantic }

Pydantic — Python type hint asosida validation, serialization va hujjatlarni (JSON Schema orqali) e’lon qiliş uçun kutubxona.

Şu sababli uni örganiş oson.

U Marshmallow ga öxşaydi, biroq benchmark larda tezroq işlaydi. Standart Python type hint lariga tayangani sababli muharrir ham yaxşi yordam beradi.

/// tip | **FastAPI** undan qanday foydalanadi?

Ma’lumotni tekşiriş, serialization va modellarning avtomatik hujjatlarini (JSON Schema asosida) yaratiş.

**FastAPI** boşqa vazifalar bilan birga öşa JSON Schema ma’lumotini OpenAPI tarkibiga qöşadi.

///

### [Starlette](https://starlette.dev/) { #starlette }

Starlette — ixçam <dfn title="Asinxron Python web ilovalarini yaratiş standarti">ASGI</dfn> framework va vositalar töplami. U yuqori unumdor asyncio xizmatlarini yaratişga mos.

Starlette sodda, tuşunarli, modullarga bölingan va oson kengaytiriladi.

Unda quyidagilar bor:

* Yuqori unumdorlik.
* WebSocket bilan işlaş.
* Jarayon içida bajariladigan background task.
* Startup va şutdown hodisalari.
* HTTPX asosidagi test client.
* CORS, GZip, statik fayllar va streaming response.
* Session va cookie bilan işlaş.
* 100% test coverage.
* Butun kodda type annotation.
* Majburiy dependency lar soni kam.

Sinovdan ötgan Python framework lari orasida Starlette eng tezkori edi. Undan faqat server sifatida işlaydigan Uvicorn tezroq.

Starlette web microframework ning barça asosiy imkoniyatlarini beradi.

Avtomatik validation, serialization yoki hujjatlaştiriş uning özida yöq.

Mana şularni **FastAPI** Pydantic va Python type hint orqali qöşadi. Şuningdek, dependency injection, xavfsizlik vositalari va OpenAPI schema generatsiyasini taqdim etadi.

/// note | Texnik tafsilotlar

ASGI — Django asosiy jamoasi a’zolari işlab çiqayotgan yangi standart. U hali PEP sifatidagi Python standarti emas, ammo şu maqsadda iş olib borilmoqda.

Şunga qaramay, bir neçta vosita ASGI ni allaqaçon standart deb qöllaydi. Bu vositalar mosligini oşiradi. Masalan, Uvicorn örniga Daphne yoki Hypercorn kabi boşqa ASGI server işlatiş yoki `python-socketio` kabi ASGI bilan mos vosita qöşiş mumkin.

///

/// tip | **FastAPI** undan qanday foydalanadi?

Web qismidagi asosiy vazifalarni bajaradi. FastAPI unga qöşimça imkoniyatlar qöşadi.

`FastAPI` class ning özi bevosita `Starlette` dan meros oladi.

Şu sababli Starlette da bajariladigan istalgan vazifani **FastAPI** bilan ham bajara olasiz.

///

### [Uvicorn](https://uvicorn.dev) { #uvicorn }

Uvicorn — uvloop va httptools asosida yaratilgan öta tezkor ASGI server.

U server, web framework emas. Masalan, path böyiça routing vositasini uning ustida Starlette yoki **FastAPI** kabi framework beradi.

Uvicorn — Starlette va **FastAPI** uçun tavsiya qilingan server.

/// tip | **FastAPI** uni nima uçun tavsiya qiladi?

**FastAPI** ilovalarini işga tuşiradigan asosiy web server.

Asinxron, bir neçta jarayon bilan işlaydigan server uçun buyruq qatorida `--workers` ni ham beriş mumkin.

Tafsilotlarni [Deployment](deployment/index.md) bölimida öqing.

///

## Benchmark va tezlik { #benchmarks-and-speed }

Uvicorn, Starlette va FastAPI örtasidagi farqlar va unumdorlik natijalarini soliştiriş uçun [Benchmark](benchmarks.md) bölimini köring.
