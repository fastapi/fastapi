# Path operation sozlamalari { #path-operation-configuration }

*Path operation decorator* bir qança sozlama parametrlarini qabul qiladi.

/// warning | Ogohlantiriş

Bu parametrlar bevosita *path operation decorator* ga beriladi. *Path operation function* esa request dan olinadigan ma’lumotni qabul qiladi.

///

## Response status code { #response-status-code }

*Path operation* qaytaradigan javobning HTTP status code qiymatini `status_code` da belgilang.

Masalan, `404` kabi `int` qiymatni bevosita bering.

Har bir kodning ma’nosini yoddan bilmasangiz, `status` içidagi nomlangan konstantalardan foydalaning:

{* ../../docs_src/path_operation_configuration/tutorial001.py hl[1,15] *}

Tanlangan status code javobda qaytadi va OpenAPI schema tarkibiga kiradi.

/// note | Texnik tafsilotlar

`from starlette import status` deb ham yozişingiz mumkin.

`starlette.status` bevosita Starlette dan keladi. Qulaylik uçun **FastAPI** uni `fastapi.status` orqali ham taqdim etadi.

///

## Tag lar { #tags }

*Path operation* ga tag qöşiş uçun `tags` parametriga `str` qiymatlaridan iborat `list` bering (köpinça bitta qiymat yetarli):

{* ../../docs_src/path_operation_configuration/tutorial002.py hl[15,20,25] *}

Bu tag lar OpenAPI schema ga qöşiladi va avtomatik hujjatlar interfeysida körinadi:

<img src="/img/tutorial/path-operation-configuration/image01.png">

### Enum bilan tag belgilaş { #tags-with-enums }

Katta ilovada **tag lar soni ortib boradi**. Bir-biriga aloqador *path operation* lar uçun doim **bir xil tag** işlatiş muhim.

Bunday holatda tag larni `Enum` içida saqlaş qulay.

**FastAPI** ularni oddiy matn kabi qabul qiladi:

{* ../../docs_src/path_operation_configuration/tutorial002b.py hl[1,8:10,13,18] *}

## Qisqaça va batafsil tavsif { #summary-and-description }

`summary` va `description` qöşişingiz mumkin:

{* ../../docs_src/path_operation_configuration/tutorial003.py hl[17:18] *}

## Docstring orqali tavsif beriş { #description-from-docstring }

Tavsif uzun va bir neça qatorli bölsa, *path operation* tavsifini funksiyaning <dfn title="funksiya tanasining boşida yoziladigan, özgaruvçiga berilmagan, hujjat sifatida işlatiladigan matn">docstring</dfn> qismiga yozing. **FastAPI** uni öşa yerdan öqiydi.

Docstring içida [Markdown](https://en.wikipedia.org/wiki/Markdown) dan foydalana olasiz. Qatorlarning çekinişi hisobga olinib, matn töğri körsatiladi.

{* ../../docs_src/path_operation_configuration/tutorial004.py hl[17:25] *}

Natija interaktiv hujjatlarda körinadi:

<img src="/img/tutorial/path-operation-configuration/image02.png">

## Javob tavsifi { #response-description }

Javobni tavsiflaş uçun `response_description` parametridan foydalaning:

{* ../../docs_src/path_operation_configuration/tutorial005.py hl[18] *}

/// note | Eslatma

`response_description` aynan javobni tavsiflaydi. `description` esa butun *path operation* haqida.

///

/// tip | Maslahat

OpenAPI har bir *path operation* uçun javob tavsifini talab qiladi.

Uni bermasangiz, **FastAPI** avtomatik ravişda “Successful response” tavsifini qöşadi.

///

<img src="/img/tutorial/path-operation-configuration/image03.png">

## *Path operation* ni eskirgan deb belgilaş { #deprecate-a-path-operation }

*Path operation* ni olib taşlamay turib <dfn title="eskirgan, foydalaniş tavsiya etilmaydi">deprecated</dfn> deb belgilaş uçun `deprecated` parametrini bering:

{* ../../docs_src/path_operation_configuration/tutorial006.py hl[16] *}

Interaktiv hujjatlarda uning eskirgani aniq körinadi:

<img src="/img/tutorial/path-operation-configuration/image04.png">

Eskirgan va amaldagi *path operation* lar qanday ajratilganiga qarang:

<img src="/img/tutorial/path-operation-configuration/image05.png">

## Xulosa { #recap }

*Path operation decorator* ga parametr berib, *path operation* ni sozlaşingiz va unga metadata qöşişingiz mumkin.
