# Response header { #response-headers }

## `Response` parametridan foydalaniş { #use-a-response-parameter }

Cookie bilan işlagandagi kabi, *path operation function* uçun `Response` tipidagi parametr e’lon qilişingiz mumkin.

Şu *vaqtinçalik* response obyektiga header qöşing.

{* ../../docs_src/response_headers/tutorial002.py hl[1, 7:8] *}

Söng odatdagidek kerakli obyektni qaytaring (masalan, `dict` yoki ma’lumotlar bazasi modeli).

Agar `response_model` e’lon qilingan bölsa, u qaytarilgan obyektni filtrlab, kerakli körinişga ötkazadi.

**FastAPI** *vaqtinçalik* response obyektidan header, cookie va status code qiymatlarini oladi. Ularni funksiya qaytargan qiymat bilan birga yakuniy response tarkibiga joylaydi. `response_model` berilgan bölsa, qiymat şu model asosida filtrlanadi.

Dependency içida ham `Response` parametrini e’lon qilib, unda header va cookie qiymatlarini belgilasa böladi.

## `Response` obyektini bevosita qaytariş { #return-a-response-directly }

`Response` obyektini bevosita qaytarganda ham unga header qöşiş mumkin.

[Response obyektini bevosita qaytariş](response-directly.md) bölimidagi kabi response yarating va header qiymatlarini qöşimça parametr orqali bering:

{* ../../docs_src/response_headers/tutorial001.py hl[10:12] *}

/// note | Texnik tafsilotlar

`from starlette.responses import Response` yoki `from starlette.responses import JSONResponse` deb import qilişingiz ham mumkin.

**FastAPI** qulaylik uçun `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Response turlarining aksariyati Starlette dan keladi.

Header va cookie qiymatlarini belgilaşda `Response` tez-tez işlatiladi. Şuning uçun **FastAPI** uni `fastapi.Response` orqali ham taqdim etadi.

///

## Öz header qiymatlaringizni qöşiş { #custom-headers }

Ilovaga xos header nomlariga [`X-` prefiksini qöşiş](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers) mumkin.

Brauzerda işlayotgan client özingiz qöşgan header qiymatlarini öqiy olişi uçun ularni CORS sozlamalariga kiriting. [CORS (Cross-Origin Resource Sharing)](../tutorial/cors.md) bölimini öqing. Bunda `expose_headers` parametridan foydalaniladi. Uning tavsifi [Starlette CORS hujjatlarida](https://starlette.dev/middleware/#corsmiddleware) berilgan.
