# Imkoniyatlar { #features }

## FastAPI imkoniyatlari { #fastapi-features }

**FastAPI** quyidagi imkoniyatlarni taqdim etadi.

### Oçiq standartlarga asoslangan { #based-on-open-standards }

* [**OpenAPI**](https://github.com/OAI/OpenAPI-Specification) yordamida API yaratiş: <dfn title="endpoint yoki route deb ham ataladi">path</dfn> va <dfn title="POST, GET, PUT, DELETE kabi HTTP method">operation</dfn>, parametrlar, request body, xavfsizlik talablari va boşqalarni e’lon qiliş.
* [**JSON Schema**](https://json-schema.org/) asosida ma’lumot modellari uçun avtomatik hujjatlar. OpenAPI ning özi ham JSON Schema ga tayanadi.
* Standartlar batafsil örganilib, loyiha boşidanoq ular asosida yaratilgan.
* Şu tufayli turli tillarda **client kodini avtomatik yaratiş** mumkin.

### Avtomatik hujjatlar { #automatic-docs }

API ni brauzerda örganiş va sinab köriş uçun interaktiv interfeyslar bor. Framework OpenAPI ga asoslangani uçun variantlar köp. Ikkitasi tayyor holda keladi.

* [**Swagger UI**](https://github.com/swagger-api/swagger-ui) orqali endpoint larni körib çiqiş, API ni brauzerdan çaqiriş va natijani tekşiriş mumkin.

![Swagger UI orqali API ni sinab köriş](https://fastapi.tiangolo.com/img/index/index-03-swagger-02.png)

* [**ReDoc**](https://github.com/Redocly/redoc) orqali API hujjatlarining boşqa körinişi.

![ReDoc](https://fastapi.tiangolo.com/img/index/index-06-redoc-02.png)

### Oddiy, zamonaviy Python { #just-modern-python }

Pydantic tufayli hammasi standart **Python tiplarini** e’lon qilişga asoslangan. Faqat zamonaviy Python sintaksisini biliş kifoya.

Python tiplarini ikki daqiqada eslab oliş uçun [Python tiplari](python-types.md) bölimini öqing. U FastAPI işlatmasangiz ham foydali.

Tiplarni odatdagi Python kodida körsatasiz:

```Python
from datetime import date

from pydantic import BaseModel


# Declare a variable as a str
# and get editor support inside the function
def main(user_id: str):
    return user_id


# A Pydantic model
class User(BaseModel):
    id: int
    name: str
    joined: date
```

Keyin undan quyidagiça foydalanasiz:

```Python
my_user: User = User(id=3, name="John Doe", joined="2018-07-19")

second_user_data = {
    "id": 4,
    "name": "Mary",
    "joined": "2018-11-30",
}

my_second_user: User = User(**second_user_data)
```

/// note | Eslatma

`**second_user_data` yozuvining ma’nosi quyidagiça:

`second_user_data` luğatining kalit va qiymatlari nomlangan argument sifatida bevosita uzatiladi. Bu `User(id=4, name="Mary", joined="2018-11-30")` bilan bir xil.

///

### Kod muharririda yordam { #editor-support }

Framework dan foydalaniş oson va tuşunarli bölişi uçun uning asosiy qarorlari dasturlaş boşlanişidan oldinoq bir neçta muharrirda sinab körilgan.

Python dasturçilari orasidagi sörovlarda [eng köp işlatiladigan imkoniyatlardan biri autocompletion ekani](https://www.jetbrains.com/research/python-developers-survey-2017/#tools-and-features) körinadi.

Butun **FastAPI** şu ehtiyojni hisobga olib loyihalangan. Autocompletion deyarli hamma joyda işlaydi.

Kod yozayotganda hujjatlarni qayta-qayta oçişga kamdan-kam ehtiyoj qoladi.

Muharrir qanday yordam berişini köring:

* [Visual Studio Code](https://code.visualstudio.com/) da:

![Kod muharriridagi yordam](https://fastapi.tiangolo.com/img/vscode-completion.png)

* [PyCharm](https://www.jetbrains.com/pycharm/) da:

![Kod muharriridagi yordam](https://fastapi.tiangolo.com/img/pycharm-completion.png)

Kutilmagan joylarda ham completion işlaydi. Masalan, request bilan kelgan, hatto içma-iç joylaşgan JSON body tarkibidagi `price` kalitini muharrir taklif qila oladi.

Kalitni xato yozib qöyiş, hujjatlarni varaqlaş yoki “`username` deb yozganmidim, `user_name` debmi?” deb kod böylab qidirişga hojat kamayadi.

### Qisqa kod { #short }

Oqilona **standart qiymatlar** tanlangan. Kerak bölsa, parametrlarni batafsil sozlab, öz API ingiz talablariga moslaşingiz mumkin.

Standart sozlamalarning özi bilan ham **hammasi işlaydi**.

### Validation { #validation }

* Python **ma’lumot tiplarining** aksariyati yoki hatto barçasi uçun validation, jumladan:
    * JSON obyektlari (`dict`).
    * Element tipi körsatilgan JSON array (`list`).
    * Eng kam va eng köp uzunligi belgilangan matn maydonlari (`str`).
    * Eng kiçik va eng katta qiymati belgilangan sonlar (`int`, `float`) va boşqalar.

* Kamroq uçraydigan tiplarni ham tekşiriş mumkin:
    * URL.
    * Email.
    * UUID.
    * va boşqalar.

Tekşiruvlarni amalda sinalgan **Pydantic** bajaradi.

### Xavfsizlik va authentication { #security-and-authentication }

Xavfsizlik va authentication tizimga singdirilgan. Ma’lumotlar bazasi yoki model tanlaşda erkinsiz.

OpenAPI ta’riflagan barça xavfsizlik sxemalari qöllanadi, jumladan:

* HTTP Basic.
* **OAuth2** (jumladan **JWT token** bilan). [OAuth2 va JWT haqidagi qöllanma](tutorial/security/oauth2-jwt.md) bilan tanişing.
* API key ni quyidagi joylarda beriş:
    * Headers.
    * Query parameters.
    * Cookie va boşqalar.

Starlette ning barça xavfsizlik imkoniyatlari, jumladan **session cookie** ham mavjud.

Bu qayta işlatiladigan vosita va komponentlarni tizimingizga, ma’lumot saqlaş joyiga, relyatsion yoki NoSQL ma’lumotlar bazasiga oson ulaysiz.

### Dependency Injection { #dependency-injection }

FastAPI da sodda va imkoniyatlari keng <dfn title='components, resources, services va providers atamalari ham uçraydi'><strong>Dependency Injection</strong></dfn> tizimi bor.

* Dependency ning özi ham dependency ga tayanib, **dependency lar grafini** yoki ierarxiyasini hosil qila oladi.
* Bularning barçasini framework **avtomatik boşqaradi**.
* Dependency request dan ma’lumot talab qilib, **path operation** talablarini va avtomatik hujjatlarni kengaytira oladi.
* Hatto dependency içida belgilangan *path operation* parametrlari ham **avtomatik tekşiriladi**.
* Murakkab foydalanuvçi authentication tizimlari, **ma’lumotlar bazasiga ulaniş** va boşqa vazifalar qöllanadi.
* Ma’lumotlar bazasi, frontend va boşqa komponentlarni **erkin tanlaysiz** va ularni oson birlaştirasiz.

### Çeklanmagan plug-in lar { #unlimited-plug-ins }

Kerakli kodni import qilib işlating. Köpinça alohida plug-in ham şart emas.

Dependency orqali integratsiya şu qadar sodda qilinganki, *path operation* da işlatiladigan sintaksis va tuzilma bilan ilova uçun ikki qatorlik “plug-in” yoziş mumkin.

### Sinovdan ötgan { #tested }

* 100% <dfn title="Avtomatik testlar qamrab olgan kod uluşi">test coverage</dfn>.
* Kodning 100% qismida <dfn title="Muharrir va boşqa vositalarga kodingizni tuşunişga yordam beradigan Python tip belgilari">type annotation</dfn> bor.
* Production ilovalarida işlatiladi.

## Starlette imkoniyatlari { #starlette-features }

**FastAPI** [**Starlette**](https://starlette.dev/) ga asoslangan va u bilan töliq mos. Sizdagi qöşimça Starlette kodi ham işlaydi.

`FastAPI` aslida `Starlette` dan meros olgan class. Starlette ni avval işlatgan bölsangiz, köp imkoniyatlar sizga taniş bölib çiqadi.

**FastAPI** bilan **Starlette** ning barça imkoniyatlariga ega bölasiz:

* Yuqori unumdorlik. U [**NodeJS** va **Go** bilan tenglaşa oladigan eng tezkor Python framework laridan biri](https://github.com/encode/starlette#performance).
* **WebSocket** bilan işlaş.
* Şu jarayonning özida bajariladigan background task.
* Startup va shutdown hodisalari.
* HTTPX asosidagi test client.
* **CORS**, GZip, statik fayllar va streaming response.
* **Session va cookie** bilan işlaş.
* 100% test coverage.
* Butun kodda type annotation.

## Pydantic imkoniyatlari { #pydantic-features }

**FastAPI** [**Pydantic**](https://pydantic.dev/docs/) ga asoslangan va u bilan töliq mos. Sizdagi qöşimça Pydantic kodi ham işlaydi.

Bu Pydantic asosidagi taşqi kutubxonalarga ham tegişli. Masalan, ma’lumotlar bazalari uçun <abbr title="Object-Relational Mapper">ORM</abbr> va <abbr title="Object-Document Mapper">ODM</abbr> lar.

Ma’lumot avtomatik tekşirilgani sababli, köp holatda request dan olingan obyektni **bevosita ma’lumotlar bazasiga** beriş mumkin.

Teskari yönalişda ham şunday. Bazadan olingan obyektni köpinça **bevosita clientga** qaytarsa böladi.

**FastAPI** ma’lumotlar bilan işlaşni **Pydantic** ga tayangani uçun uning barça imkoniyatlarini taqdim etadi:

* **Ortiqça murakkablik yöq**:
    * Schema ta’rifi uçun yana bitta kiçik tilni örganiş şart emas.
    * Python tiplarini bilsangiz, Pydantic dan ham foydalana olasiz.
* **<abbr title="Integrated Development Environment, kod muharririga öxşaş dasturlaş muhiti">IDE</abbr>, <dfn title="Koddagi xatolarni tekşiradigan dastur">linter</dfn> va öz fikrlaş tarzingizga mos**:
    * Pydantic ma’lumot tuzilmalari özingiz belgilagan class obyektlaridir. Tekşirilgan ma’lumot bilan işlaganda autocompletion, linting, mypy va tajribangizga tayangan taxminlar bir-biriga mos keladi.
* **Murakkab ma’lumot tuzilmalarini** tekşiriş:
    * Içma-iç Pydantic modellari, Python `typing` modulidagi `List`, `Dict` va boşqalardan foydalaniş.
    * Validator lar yordamida murakkab schema ni aniq e’lon qiliş, tekşiriş va JSON Schema sifatida hujjatlaştiriş mumkin.
    * **Içma-iç JSON** obyektlarining har birini tekşiriş va tavsiflaş mumkin.
* **Kengaytiriş mumkin**:
    * Pydantic bilan öz ma’lumot tiplaringizni yarata olasiz. Yoki model methodlariga validator decorator ni qöyib, tekşiruv qoidalarini kengaytirasiz.
* 100% test coverage.
