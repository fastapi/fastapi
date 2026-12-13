# Response orqali cookie yuboriş { #response-cookies }

## `Response` parametridan foydalaniş { #use-a-response-parameter }

*Path operation function* uçun `Response` tipidagi parametr e’lon qilişingiz mumkin.

Şu *vaqtinçalik* response obyektida cookie qiymatlarini belgilang.

{* ../../docs_src/response_cookies/tutorial002.py hl[1, 8:9] *}

Söng odatdagidek kerakli obyektni qaytaring (masalan, `dict` yoki ma’lumotlar bazasi modeli).

Agar `response_model` e’lon qilingan bölsa, u qaytarilgan obyektni filtrlab, kerakli körinişga ötkazadi.

**FastAPI** *vaqtinçalik* response obyektidan cookie, header va status code qiymatlarini oladi. Ularni funksiya qaytargan qiymat bilan birga yakuniy response tarkibiga joylaydi. `response_model` berilgan bölsa, qiymat şu model asosida filtrlanadi.

Dependency içida ham `Response` parametrini e’lon qilib, unda cookie va header qiymatlarini belgilasa böladi.

## `Response` obyektini bevosita qaytariş { #return-a-response-directly }

Kodda `Response` obyektini bevosita qaytarganda ham cookie yaratişingiz mumkin.

Buning uçun [Response obyektini bevosita qaytariş](response-directly.md) bölimidagi kabi response yarating.

Unda cookie qiymatlarini belgilang, keyin obyektni qaytaring:

{* ../../docs_src/response_cookies/tutorial001.py hl[10:12] *}

/// tip | Maslahat

`Response` parametridan foydalaniş örniga response obyektini funksiya natijasi sifatida bersangiz, FastAPI öşa obyektni bevosita qaytaradi.

Bunda ma’lumot tipi mosligini özingiz tekşirasiz. Masalan, `JSONResponse` qaytarganda ma’lumot JSON bilan mos bölişi kerak.

`response_model` orqali çiqarib taşlanişi kerak bölgan ma’lumot ham yuborilib ketmasin.

///

### Qöşimça ma’lumot { #more-info }

/// note | Texnik tafsilotlar

`from starlette.responses import Response` yoki `from starlette.responses import JSONResponse` deb import qilişingiz ham mumkin.

**FastAPI** qulaylik uçun `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Response turlarining aksariyati Starlette dan keladi.

Header va cookie qiymatlarini belgilaşda `Response` tez-tez işlatiladi. Şuning uçun **FastAPI** uni `fastapi.Response` orqali ham taqdim etadi.

///

Barça parametr va sozlamalar [Starlette hujjatlarida](https://starlette.dev/responses/#set-cookie) keltirilgan.
