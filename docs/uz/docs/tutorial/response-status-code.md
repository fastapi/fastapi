# Response status code { #response-status-code }

Response model kabi, javob uçun HTTP status code ni ham istalgan *path operation* decorator ning `status_code` parametrida körsata olasiz:

* `@app.get()`
* `@app.post()`
* `@app.put()`
* `@app.delete()`
* va boşqalar.

{* ../../docs_src/response_status_code/tutorial001.py hl[6] *}

/// note | Eslatma

`status_code` — decorator methodining (`get`, `post` va hokazo) parametri. Request parametrlari va body esa *path operation function* da e’lon qilinadi.

///

`status_code` son, ya’ni HTTP status code ni qabul qiladi.

/// note | Eslatma

`status_code` ga Python dagi [`http.HTTPStatus`](https://docs.python.org/3/library/http.html#http.HTTPStatus) kabi `IntEnum` qiymatini ham beriş mumkin.

///

Şunda FastAPI:

* Şu status code ni response da qaytaradi.
* Uni OpenAPI schema da va hujjat interfeyslarida körsatadi:

<img src="/img/tutorial/response-status-code/image01.png">

/// note | Eslatma

Ayrim status code lar response body bölmasligini bildiradi (keyingi bölimga qarang).

FastAPI buni hisobga olib, OpenAPI hujjatlarida response body yöqligini körsatadi.

///

## HTTP status code haqida { #about-http-status-codes }

/// note | Eslatma

HTTP status code lar sizga taniş bölsa, keyingi bölimga öting.

///

HTTP response tarkibida uç xonali raqam — status code yuboriladi.

Har bir kodni taniş qulay bölişi uçun nomi ham bor, lekin asosiy qiymat — raqam.

Qisqaça:

* `100 - 199` — axborot beruvçi javoblar. Ularni kamdan-kam hollarda bevosita qaytarasiz. Bunday response da body bölişi mumkin emas.
* **`200 - 299`** — muvaffaqiyatli javoblar. Eng köp şularni işlatasiz.
    * `200` — standart kod, ya’ni “OK”.
    * `201` — “Created”. Odatda bazada yangi yozuv yaratilganda qaytariladi.
    * `204` — “No Content”. Clientga qaytariladigan ma’lumot bölmasa işlatiladi, response da body bölmasligi şart.
* **`300 - 399`** — yönaltiriş. Bu javoblarda body ixtiyoriy. Faqat `304` (“Not Modified”) da body bölmasligi şart.
* **`400 - 499`** — client tomondagi xatolar. Bular ikkinçi eng köp işlatiladigan kodlardir.
    * Masalan, `404` — “Not Found”.
    * Client yuborgan umumiy xato uçun `400` yetarli.
* `500 - 599` — server xatolari. Ularni deyarli heç qaçon bevosita qaytarmaysiz. Kodda yoki serverda muammo yuz bersa, tegişli kod avtomatik qaytariladi.

/// tip | Maslahat

Har bir kodning ma’nosi [<abbr title="Mozilla Developer Network">MDN</abbr> HTTP status code hujjatlarida](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) berilgan.

///

## Kodlarni nomi orqali topiş { #shortcut-to-remember-the-names }

Avvalgi misolga yana qaraylik:

{* ../../docs_src/response_status_code/tutorial001.py hl[6] *}

`201` — “Created” status code.

Hamma kodni yodlaş şart emas.

`fastapi.status` içidagi nomlangan konstantalardan foydalaning.

{* ../../docs_src/response_status_code/tutorial002.py hl[1,6] *}

Ular öşa sonlarni saqlaydi. Muharrirning autocomplete yordamida keraklisini tez topa olasiz:

<img src="/img/tutorial/response-status-code/image02.png">

/// note | Texnik tafsilotlar

`from starlette import status` deb ham yoziş mumkin.

`starlette.status` bevosita Starlette dan keladi. Qulaylik uçun **FastAPI** uni `fastapi.status` orqali ham taqdim etadi.

///

## Standart qiymatni özgartiriş { #changing-the-default }

Bu yerda e’lon qilingan standart koddan boşqa kodni qanday qaytarişni keyinroq [çuqurlaştirilgan qöllanmada](../advanced/response-change-status-code.md) körib çiqamiz.
