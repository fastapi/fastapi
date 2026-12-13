# Öz Request va APIRoute class laringizni yaratiş { #custom-request-and-apiroute-class }

Ayrim holatlarda `Request` va `APIRoute` class larining işlaş tartibini özgartiriş kerak böladi.

Bu, xususan, ayrim amallarni middleware da yozişga muqobil yeçim bölişi mumkin.

Masalan, ilova request body ni qayta işlaşidan oldin uni öqiş yoki özgartiriş kerak bölsa.

/// danger | Diqqat

Bu çuqurroq bilim talab qiladigan imkoniyat.

**FastAPI** ni endi örganayotgan bölsangiz, şu bölimni hozirça ötkazib yuborişingiz mumkin.

///

## Qayerda qöl keladi? { #use-cases }

Bir neçta misol:

* Boşqa formatdagi request body ni (masalan, [`msgpack`](https://msgpack.org/index.html)) JSON ga ötkaziş.
* gzip bilan siqilgan request body ni oçiş.
* Barça request body larni avtomatik ravişda logga yoziş.

## Boşqa usulda kodlangan request body bilan işlaş { #handling-custom-request-body-encodings }

gzip orqali siqilgan request ni oçiş uçun `Request` dan meros oladigan class yaratamiz.

Bu class dan foydalaniş uçun esa `APIRoute` dan meros olamiz.

### `GzipRequest` class ini yaratiş { #create-a-custom-gziprequest-class }

/// tip | Maslahat

Bu kiçik misol mexanizmni tuşuntiradi. Gzip bilan işlaş uçun tayyor [`GzipMiddleware`](../advanced/middleware.md#gzipmiddleware) ham bor.

///

Avval `GzipRequest` da `Request.body()` methodini qayta belgilaymiz. Tegişli header mavjud bölsa, method body ni siqilgan holatdan çiqaradi.

Header da `gzip` bölmasa, body ni oçişga urinmaydi.

Şu tariqa bitta route class siqilgan va siqilmagan request larni qabul qila oladi.

{* ../../docs_src/custom_request_and_route/tutorial001.py hl[9:16] *}

### `GzipRoute` class ini yaratiş { #create-a-custom-gziproute-class }

Endi `fastapi.routing.APIRoute` dan meros olib, `GzipRequest` bilan işlaydigan class yaratamiz.

Bu safar `APIRoute.get_route_handler()` methodini qayta belgilaymiz.

Method funksiya qaytaradi. Aynan şu funksiya request ni qabul qilib, response qaytaradi.

Misolda dastlabki request asosida `GzipRequest` yaratamiz.

{* ../../docs_src/custom_request_and_route/tutorial001.py hl[19:27] *}

/// note | Texnik tafsilotlar

`Request` dagi `request.scope` — request haqidagi metadata ni saqlaydigan Python `dict`.

Undagi `request.receive` esa request body ni qabul qiliş uçun çaqiriladigan funksiya.

`scope` luğati va `receive` funksiyasi ASGI spetsifikatsiyasining qismidir.

Yangi `Request` obyektini yaratiş uçun aynan `scope` va `receive` kifoya.

`Request` haqida [Starlette hujjatlarida](https://starlette.dev/requests/) batafsil öqing.

///

Misoldagi `get_route_handler` qaytaradigan funksiyaning yagona farqi — `Request` ni `GzipRequest` ga almaştirişi.

Şunda `GzipRequest` zarur bölsa ma’lumotni *path operation* ga uzatişdan oldin oçadi.

Keyingi amallar odatdagidek bajariladi.

`GzipRequest.body` dagi özgariş tufayli **FastAPI** request body ni öqigan paytda siqilgan ma’lumot avtomatik oçiladi.

## Exception handler da request body ni öqiş { #accessing-the-request-body-in-an-exception-handler }

/// tip | Maslahat

Bu masalani hal qilişning soddaroq yöli — `RequestValidationError` uçun maxsus handler yozib, uning `body` qiymatidan foydalaniş ([Xatolar bilan işlaş](../tutorial/handling-errors.md#use-the-requestvalidationerror-body)).

Quyidagi misol ham işlaydi va içki qismlar bilan qanday işlaş mumkinligini körsatadi.

///

Yuqoridagi yondaşuvni exception handler da request body ni öqişga ham qöllay olamiz.

Buning uçun request ni `try`/`except` bloki içida qayta işlaymiz:

{* ../../docs_src/custom_request_and_route/tutorial002.py hl[14,16] *}

Exception yuz bersa ham, `Request` obyekti şu yerda mavjud bölib qoladi. Şuning uçun xatoni qayta işlayotganda request body ni öqib, undan foydalana olamiz:

{* ../../docs_src/custom_request_and_route/tutorial002.py hl[17:19] *}

## Router uçun maxsus `APIRoute` class { #custom-apiroute-class-in-a-router }

`APIRouter` ning `route_class` parametrini ham belgilaş mumkin:

{* ../../docs_src/custom_request_and_route/tutorial003.py hl[26] *}

Misolda `router` içidagi *path operation* lar `TimedRoute` dan foydalanadi. Response tarkibiga uni tayyorlaşga ketgan vaqt yozilgan `X-Response-Time` header qöşiladi:

{* ../../docs_src/custom_request_and_route/tutorial003.py hl[13:20] *}
