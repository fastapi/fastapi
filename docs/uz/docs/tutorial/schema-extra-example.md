# Request uçun ma’lumot namunalarini beriş { #declare-request-example-data }

Ilovangiz qabul qiladigan ma’lumot qanday körinişda bölişini misollar bilan körsatişingiz mumkin.

Buning bir neçta usuli bor.

## Pydantic modeli uçun qöşimça JSON Schema ma’lumoti { #extra-json-schema-data-in-pydantic-models }

Pydantic modeli uçun `examples` belgilasangiz, namunalar yaratilgan JSON Schema tarkibiga kiradi.

{* ../../docs_src/schema_extra_example/tutorial001.py hl[13:24] *}

Bu ma’lumot modelning **JSON Schema** tavsifiga öz holiça qöşiladi va API hujjatlarida işlatiladi.

Buning uçun [Pydantic sozlamalari](https://pydantic.dev/docs/validation/latest/api/pydantic/config/) bölimida yozilganidek `dict` qabul qiladigan `model_config` atributidan foydalaning.

`"json_schema_extra"` ga `dict` bering. Unda JSON Schema ga qöşiladigan istalgan ma’lumot, jumladan `examples` ham bölişi mumkin.

/// tip | Maslahat

JSON Schema ni özingizga kerakli boşqa ma’lumot bilan boyitişda ham şu usul işlaydi.

Masalan, frontend interfeysi uçun metadata qöşa olasiz.

///

/// note | Eslatma

FastAPI 0.99.0 dan beri işlatiladigan OpenAPI 3.1.0 da **JSON Schema** standartining bir qismi bölgan `examples` qöllanadi.

Ilgari faqat bitta namunali `example` kalit sözi bor edi. OpenAPI 3.1.0 uni hamon taniydi, lekin u eskirgan deb belgilangan va JSON Schema standartiga kirmaydi. Şu bois `example` örniga `examples` ga ötiş tavsiya qilinadi. 🤓

Tafsilotlar sahifa oxirida berilgan.

///

## `Field` ning qöşimça argumentlari { #field-additional-arguments }

Pydantic modelida `Field()` bilan ham `examples` berişingiz mumkin:

{* ../../docs_src/schema_extra_example/tutorial002.py hl[2,8:11] *}

## OpenAPI dagi JSON Schema içida `examples` { #examples-in-json-schema-openapi }

Quyidagilarning istalgan birida:

* `Path()`
* `Query()`
* `Header()`
* `Cookie()`
* `Body()`
* `Form()`
* `File()`

bir neçta namunani `examples` yordamida e’lon qila olasiz. Bu qöşimça ma’lumot ularning **OpenAPI** içidagi **JSON Schema** tavsiflariga qöşiladi.

### `Body` bilan `examples` { #body-with-examples }

Bu yerda `Body()` qanday ma’lumot kutişini körsatuvçi bitta namunani `examples` bilan beramiz:

{* ../../docs_src/schema_extra_example/tutorial003.py hl[22:29] *}

### Namunaning hujjatlarda körinişi { #example-in-the-docs-ui }

Yuqoridagi usullardan qaysi birini tanlamang, `/docs` da namuna mana bunday körinadi:

<img src="/img/tutorial/body-fields/image01.png">

### `Body` bilan bir neçta `examples` { #body-with-multiple-examples }

Albatta, `examples` da bir neçta namuna ham berişingiz mumkin:

{* ../../docs_src/schema_extra_example/tutorial004.py hl[23:38] *}

Bunda namunalar body ma’lumotini tavsiflaydigan içki **JSON Schema** tarkibiga kiradi.

Biroq <dfn title="2023-08-26">bu matn yozilgan vaqtda</dfn> hujjatlarni körsatadigan Swagger UI **JSON Schema** dagi bir neçta namunani birga aks ettira olmas edi. Quyida buning yeçimi bor.

### OpenAPI ga xos `examples` { #openapi-specific-examples }

**JSON Schema** ga `examples` qöşilişidan avval ham OpenAPI da şu nomdagi boşqa maydon bor edi.

**OpenAPI ga xos** `examples` spetsifikatsiyaning boşqa qismida — **har bir *path operation* tafsilotlarida** joylaşadi. Har bir JSON Schema içiga qöşilmaydi.

Swagger UI aynan şu maydonni ançadan beri taniydi. U bilan hujjatlar interfeysida **turli namunalarni körsatiş** mumkin.

OpenAPI ga xos `examples` — **bir neçta namuna** saqlovçi `dict`. Oddiy `list` dan farqli ravişda har bir namuna uçun **OpenAPI** ga qöşiladigan metadata ham berasiz.

Bu maydon OpenAPI tarkibidagi har bir JSON Schema dan taşqarida, bevosita *path operation* da turadi.

### `openapi_examples` parametridan foydalaniş { #using-the-openapi-examples-parameter }

FastAPI da quyidagi vositalarga `openapi_examples` parametrini berib, OpenAPI ga xos `examples` ni e’lon qilasiz:

* `Path()`
* `Query()`
* `Header()`
* `Cookie()`
* `Body()`
* `Form()`
* `File()`

`dict` kalitlari har bir namunani ajratib turadi. Har bir qiymatning özi ham `dict`.

`examples` içidagi har bir namuna luğatida quyidagi maydonlar bölişi mumkin:

* `summary` — namunaning qisqa tavsifi.
* `description` — batafsil tavsif. Markdown matnini ham qabul qiladi.
* `value` — körsatiladigan namunaning özi, masalan, `dict`.
* `externalValue` — namuna joylaşgan URL. Uni `value` örniga beriş mumkin, lekin `value` ni qöllaydigan ayrim vositalar `externalValue` ni tanimasligi mumkin.

Masalan:

{* ../../docs_src/schema_extra_example/tutorial005.py hl[23:49] *}

### Hujjatlar interfeysida OpenAPI namunalari { #openapi-examples-in-the-docs-ui }

`Body()` ga `openapi_examples` qöşilsa, `/docs` quyidagiça körinadi:

<img src="/img/tutorial/body-fields/image02.png">

## Texnik tafsilotlar { #technical-details }

/// tip | Maslahat

**FastAPI 0.99.0 yoki undan yangi versiyani** işlatayotgan bölsangiz, bu tafsilotlarni **ötkazib yuborişingiz** mumkin.

Ular asosan OpenAPI 3.1.0 dan oldingi versiyalarga tegişli.

Bu qismni OpenAPI va JSON Schema **tarixiga qisqa sayohat** deb qaraş mumkin. 🤓

///

/// warning | Ogohlantiriş

Quyida **JSON Schema** va **OpenAPI** standartlarining texnik tafsilotlari keltirilgan.

Yuqoridagi usullar ehtiyojingizni qondirsa, bemalol keyingi bobga öting.

///

OpenAPI 3.1.0 gaça **JSON Schema** ning eski va özgartirilgan varianti işlatilgan.

Öşa paytda JSON Schema da `examples` yöq edi. OpenAPI öz variantiga `example` maydonini qöşdi.

OpenAPI spetsifikatsiyaning boşqa qismlariga ham `example` va `examples` maydonlarini qöşdi:

* [Spetsifikatsiyadagi `Parameter Object`](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md#parameter-object) — FastAPI da quyidagilar foydalangan:
    * `Path()`
    * `Query()`
    * `Header()`
    * `Cookie()`
* [`Request Body Object` ning `content` maydonidagi `Media Type Object`](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md#media-type-object) — FastAPI da quyidagilar foydalangan:
    * `Body()`
    * `File()`
    * `Form()`

/// note | Eslatma

FastAPI `0.103.0` dan boşlab OpenAPI ga xos bu eski `examples` maydoni `openapi_examples` parametri orqali beriladi.

///

### JSON Schema dagi `examples` maydoni { #json-schemas-examples-field }

Keyinroq JSON Schema spetsifikatsiyasining yangi versiyasiga [`examples`](https://json-schema.org/draft/2019-09/json-schema-validation.html#rfc.section.9.5) maydoni qöşildi.

OpenAPI 3.1.0 esa şu maydonga ega JSON Schema 2020-12 asosida tuzildi.

Endi yangi `examples` ustun turadi. Bitta namunali, OpenAPI ga xos `example` eskirgan deb belgilangan.

JSON Schema dagi `examples` — namunalarning **oddiy `list` röyxati**. Yuqorida körgan OpenAPI ning boşqa qismida esa qöşimça metadata li luğat işlatiladi.

/// note | Eslatma

OpenAPI 3.1.0 JSON Schema bilan sodda integratsiyani taqdim etganidan keyin ham Swagger UI uni bir muddat qöllamadi. Swagger UI 5.0.0 dan boşlab OpenAPI 3.1.0 bilan işlaydi. 🎉

Şu sababli FastAPI 0.99.0 dan oldingi versiyalar OpenAPI 3.1.0 dan avvalgi versiyalarda qolgan edi.

///

### Pydantic va FastAPI dagi `examples` { #pydantic-and-fastapi-examples }

Pydantic modelida `schema_extra` yoki `Field(examples=["something"])` yordamida `examples` qöşsangiz, u modelning **JSON Schema** tavsifiga kiradi.

Bu **JSON Schema** API ning **OpenAPI** tavsifiga qöşiladi va hujjatlar interfeysi undan foydalanadi.

FastAPI 0.99.0 dan oldin `Query()`, `Body()` va boşqa yordamçi vositalarda `example` yoki `examples` berilsa, namuna ma’lumotning JSON Schema tavsifiga (hatto OpenAPI ning öz JSON Schema variantiga ham) kirmas edi. U OpenAPI da bevosita *path operation* e’loniga qöşilar edi.

FastAPI 0.99.0 dan boşlab OpenAPI 3.1.0, JSON Schema 2020-12 va Swagger UI 5.0.0 yoki yangiroği qöllangani tufayli namunalarning JSON Schema ga qöşilişi izçilroq böldi.

### Swagger UI va OpenAPI ga xos `examples` { #swagger-ui-and-openapi-specific-examples }

2023-08-26 holatiga köra Swagger UI bir neçta JSON Schema namunasini körsata olmas edi. Şu bois foydalanuvçilar hujjatlarda bir neçta namunani tanlay olmas edi.

Buni hal qiliş uçun FastAPI `0.103.0` da **OpenAPI ga xos** eski `examples` maydonini yangi `openapi_examples` parametri bilan beriş **imkoniyati qöşildi**. 🤓

### Xulosa { #summary }

Bir vaqtlar tarixni unçalik yoqtirmayman derdim. Mana endi özim “texnologiya tarixi” dan dars beryapman. 😅

Qisqasi, **FastAPI ni 0.99.0 yoki undan yuqori versiyaga yangilang**. Namunalar bilan işlaş **soddaroq, izçilroq va tuşunarliroq** böladi, bu tarixiy tafsilotlarni yodda saqlaşga hojat qolmaydi. 😎
