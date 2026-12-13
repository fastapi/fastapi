# Response turini tanlaş — HTML, stream, fayl va boşqalar { #custom-response-html-stream-file-others }

Odatda **FastAPI** JSON response qaytaradi.

Buni özgartiriş uçun [Response ni bevosita qaytariş](response-directly.md) bölimidagidek `Response` qaytaring.

`Response` yoki undan meros olgan obyektni (masalan, `JSONResponse`) bevosita qaytarsangiz, hatto `response_model` e’lon qilingan bölsa ham, ma’lumot avtomatik ögirilmaydi. FastAPI javobni özi hujjatlaştira olmaydi. Masalan, yaratilgan OpenAPI içida HTTP `Content-Type` header ga mos media type körsatilmaydi.

Şu bilan birga, *path operation decorator* dagi `response_class` parametri yordamida işlatiladigan `Response` turini (masalan, uning istalgan subclass ini) oldindan e’lon qilişingiz mumkin.

*Path operation function* qaytargan ma’lumot şu `Response` ga joylanadi.

/// note | Eslatma

Agar response class da media type bölmasa, FastAPI javob tanasi böş bölişini kutadi. Şunda yaratilgan OpenAPI hujjatlarida response formati körsatilmaydi.

///

## JSON javoblari { #json-responses }

FastAPI standart holatda JSON response qaytaradi.

[Response model](../tutorial/response-model.md) e’lon qilsangiz, FastAPI Pydantic yordamida ma’lumotni şu model asosida JSON ga aylantiradi.

Response model e’lon qilinmasa, FastAPI [JSON compatible encoder](../tutorial/encoder.md) bölimida tuşuntirilgan `jsonable_encoder` yordamida ma’lumotni tayyorlab, `JSONResponse` ga joylaydi.

JSON media type (`application/json`) bilan `response_class` e’lon qilsangiz (masalan, `JSONResponse`), qaytarilgan ma’lumot *path operation decorator* dagi Pydantic `response_model` orqali ögiriladi va saralanadi. Lekin JSON baytlarini bu safar Pydantic yaratmaydi. Avval `jsonable_encoder` ma’lumotni ögiradi, keyin `JSONResponse` Python ning standart JSON kutubxonasi bilan uni baytlarga aylantiradi.

### JSON va unumdorlik { #json-performance }

Eng yuqori unumdorlik uçun [response model](../tutorial/response-model.md) dan foydalaning va *path operation decorator* da `response_class` ni körsatmay qoldiring.

{* ../../docs_src/response_model/tutorial001_01.py ln[15:17] hl[16] *}

## HTML response { #html-response }

**FastAPI** dan bevosita HTML javob qaytariş uçun `HTMLResponse` ni işlating.

* `HTMLResponse` ni import qiling.
* *Path operation decorator* ning `response_class` parametriga `HTMLResponse` ni bering.

{* ../../docs_src/custom_response/tutorial002.py hl[2,7] *}

/// note | Eslatma

`response_class` parametri response ning media type qiymatini ham belgilaydi.

Bu misolda HTTP `Content-Type` header qiymati `text/html` böladi.

OpenAPI da ham aynan şu qiymat körsatiladi.

///

### `Response` qaytariş { #return-a-response }

[Response ni bevosita qaytariş](response-directly.md) bölimidagi kabi, *path operation* içidan tayyor response qaytarişingiz mumkin.

Yuqoridagi misolni `HTMLResponse` qaytaradigan qilib quyidagiça yoza olasiz:

{* ../../docs_src/custom_response/tutorial003.py hl[2,7,19] *}

/// warning | Ogohlantiriş

*Path operation function* dan bevosita qaytgan `Response` ning tafsilotlari OpenAPI da avtomatik tavsiflanmaydi. Masalan, `Content-Type` qayd etilmaydi va bu ma’lumot interaktiv hujjatlarda ham körinmaydi.

///

/// note | Eslatma

Clientga yuboriladigan haqiqiy `Content-Type`, status code va boşqa ma’lumotlar özingiz qaytargan `Response` obyektidan olinadi.

///

### OpenAPI da tavsiflab, `Response` ni özingiz qaytariş { #document-in-openapi-and-override-response }

Response ni funksiya içida özingiz yaratiş bilan birga OpenAPI da uning media type qiymatini körsatişni istasangiz, `response_class` parametrini ham bering, `Response` obyektini ham qaytaring.

Bunda `response_class` faqat OpenAPI da *path operation* ni hujjatlaştirişga xizmat qiladi. Sizning `Response` obyektingiz öz holiça yuboriladi.

#### `HTMLResponse` ni bevosita qaytariş { #return-an-htmlresponse-directly }

Masalan:

{* ../../docs_src/custom_response/tutorial004.py hl[7,21,23] *}

Bu misolda `generate_html_response()` funksiyasining özi HTML matnli `str` örniga tayyor `Response` yaratib qaytaradi.

Demak, `generate_html_response()` natijasini qaytarganda, **FastAPI** ning standart javobi örniga özingizning `Response` obyektingizni beryapsiz.

`response_class` ga ham `HTMLResponse` berilgani uçun **FastAPI** OpenAPI va interaktiv hujjatlarda javobni `text/html` media type bilan HTML sifatida körsatadi:

<img src="/img/tutorial/custom-response/image01.png">

## Mavjud response turlari { #available-responses }

Quyida tayyor response class larning ayrimlarini körib çiqamiz.

Boşqa formatdagi ma’lumotni ham `Response` bilan qaytara olasiz. Kerak bölsa, undan meros oladigan class yarating.

/// note | Texnik tafsilotlar

`from starlette.responses import HTMLResponse` deb ham yozişingiz mumkin.

**FastAPI** qulaylik uçun `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Response turlarining aksariyati Starlette dan keladi.

///

### `Response` { #response }

`Response` — qolgan barça response class lar meros oladigan asosiy class.

Uni bevosita qaytarişingiz mumkin.

Quyidagi parametrlarni qabul qiladi:

* `content` — `str` yoki `bytes`.
* `status_code` — `int` tipidagi HTTP status code.
* `headers` — kalit va qiymatlari matn bölgan `dict`.
* `media_type` — media type ni bildiradigan `str`, masalan, `"text/html"`.

FastAPI (aniqroği, Starlette) Content-Length header ini avtomatik qöşadi. `media_type` asosida Content-Type ham qöşiladi, matnli tiplar uçun unga charset yoziladi.

{* ../../docs_src/response_directly/tutorial002.py hl[1,18] *}

### `HTMLResponse` { #htmlresponse }

Yuqorida körganimizdek, matn yoki baytlarni olib, HTML response qaytaradi.

### `PlainTextResponse` { #plaintextresponse }

Matn yoki baytlarni qabul qilib, oddiy matnli response qaytaradi.

{* ../../docs_src/custom_response/tutorial005.py hl[2,7,9] *}

### `JSONResponse` { #jsonresponse }

Ma’lumotni olib, `application/json` sifatida kodlangan response qaytaradi.

Yuqorida aytilganidek, **FastAPI** odatda şu turdagi javobdan foydalanadi.

/// note | Texnik tafsilotlar

Agar response model yoki return type e’lon qilsangiz, ma’lumot şu tip orqali bevosita JSON ga ögiriladi. Tegişli JSON media type bilan response qaytariladi va `JSONResponse` class i bu jarayonda qatnaşmaydi.

Eng yaxşi unumdorlikni şunday oliş mumkin.

///

### `RedirectResponse` { #redirectresponse }

HTTP redirect qaytaradi. Standart status code — 307 (Temporary Redirect).

`RedirectResponse` ni bevosita qaytarişingiz mumkin:

{* ../../docs_src/custom_response/tutorial006.py hl[2,9] *}

---

Yoki uni `response_class` parametrida bering:


{* ../../docs_src/custom_response/tutorial006b.py hl[2,7,9] *}

Şunda *path operation* funksiyasidan URL ning özini qaytarişingiz mumkin.

Bu holda `RedirectResponse` ning standart `status_code` qiymati — `307` işlatiladi.

---

`status_code` va `response_class` parametrlarini birga ham işlatiş mumkin:

{* ../../docs_src/custom_response/tutorial006c.py hl[2,7,9] *}

### `StreamingResponse` { #streamingresponse }

Async generator yoki oddiy generator/iterator ni (masalan, `yield` işlatadigan funksiyani) qabul qiladi va response body ni qismlarga bölib uzatadi.

{* ../../docs_src/custom_response/tutorial007.py hl[3,16] *}

/// note | Texnik tafsilotlar

`async` vazifani bekor qiliş faqat u `await` ga yetganda mumkin. Generator (`yield` li funksiya) da `await` bölmasa, bekor qiliş söralsa ham u işlaşda davom etişi mumkin.

Bu kiçik misolda tabiiy ravişda `await` talab qilinmaydi. Event loop bekor qilişni qayta işlay olişi uçun `await anyio.sleep(0)` qöşamiz.

Bu katta yoki çeksiz stream lar uçun yanada muhim.

///

/// tip | Maslahat

[Ma’lumotni stream qiliş](./stream-data.md) bölimidagi usul odatda `StreamingResponse` ni bevosita qaytarişdan qulayroq. U bekor qilişni ham özi boşqaradi.

JSON Lines uzatsangiz, [JSON Lines ni stream qiliş](../tutorial/stream-json-lines.md) qöllanmasidan foydalaning.

///

### `FileResponse` { #fileresponse }

Faylni asinxron ravişda qismlarga bölib yuboradi.

Uni yaratganda argumentlar boşqa response turlaridan farq qiladi:

* `path` — uzatiladigan faylning yöli.
* `headers` — javobga qöşiladigan header lar luğati.
* `media_type` — media type ni bildiradigan satr. Berilmasa, fayl nomi yoki yölidan aniqlanadi.
* `filename` — berilsa, response dagi `Content-Disposition` ga kiritiladi.

Fayl javobida tegişli `Content-Length`, `Last-Modified` va `ETag` header lari ham böladi.

{* ../../docs_src/custom_response/tutorial009.py hl[2,10] *}

`response_class` parametrini ham işlatsa böladi:

{* ../../docs_src/custom_response/tutorial009b.py hl[2,8,10] *}

Bunda *path operation* funksiyasidan fayl yölini bevosita qaytariş mumkin.

## Öz response class ingizni yaratiş { #custom-response-class }

`Response` dan meros olib, öz response class ingizni yarating va undan foydalaning.

Deylik, [`orjson`](https://github.com/ijl/orjson) ni muayyan sozlamalar bilan işlatmoqçisiz.

Masalan, JSON tuzilişi yaxşi körinişi uçun har bir içki darajani ikki böş joy bilan ajratmoqçisiz. Buning uçun `orjson.OPT_INDENT_2` opsiyasini tanlang.

`CustomORJSONResponse` yaratiş mumkin. Asosiy qadam — mazmunni `bytes` sifatida qaytaradigan `Response.render(content)` methodini yoziş:

{* ../../docs_src/custom_response/tutorial009c.py hl[9:14,17] *}

Quyidagi natija örniga:

```json
{"message": "Hello World"}
```

endi response şu körinişda keladi:

```json
{
  "message": "Hello World"
}
```

Bu imkoniyatni JSON ni çiroyli çiqarişdan ham köproq vazifalarda işlatsa böladi. 😉

### `orjson` yoki response model { #orjson-or-response-model }

Unumdorlik maqsad bölsa, odatda `orjson` response dan köra [response model](../tutorial/response-model.md) foydaliroq.

Response model bilan FastAPI ma’lumotni Pydantic yordamida bevosita JSON ga ötkazadi. Boşqa yöllarda uçraydigan `jsonable_encoder` kabi oraliq qadam kerak bölmaydi.

Pydantic ham JSON serialization uçun `orjson` kabi Rust mexanizmlariga tayanadi. Şu bois response model ning özi bilan yuqori unumdorlikka erişasiz.

## Standart response class { #default-response-class }

**FastAPI** obyekti yoki `APIRouter` yaratganda qaysi response class standart bölişini belgilay olasiz.

Buning uçun `default_response_class` parametri bor.

Quyidagi misolda **FastAPI** barça *path operation* lar uçun JSON örniga `HTMLResponse` ni standart qilib oladi.

{* ../../docs_src/custom_response/tutorial010.py hl[2,4] *}

/// tip | Maslahat

Har bir *path operation* da alohida `response_class` ni avvalgidek belgilasa böladi.

///

## Qöşimça hujjatlar { #additional-documentation }

OpenAPI da media type va javobning boşqa tafsilotlarini `responses` orqali ham e’lon qiliş mumkin. [OpenAPI da qöşimça javoblar](additional-responses.md) bölimiga qarang.
