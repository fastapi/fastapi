# Middleware bilan batafsil işlaş { #advanced-middleware }

Asosiy qöllanmada ilovaga [öz middleware kodingizni qöşişni](../tutorial/middleware.md) örgandingiz.

[CORS ni `CORSMiddleware` bilan sozlaşni](../tutorial/cors.md) ham körib çiqdingiz.

Bu bölimda boşqa middleware vositalaridan foydalanamiz.

## ASGI middleware qöşiş { #adding-asgi-middlewares }

**FastAPI** Starlette asosida qurilgan va <abbr title="Asynchronous Server Gateway Interface">ASGI</abbr> spetsifikatsiyasiga mos. Şu sababli istalgan ASGI middleware bilan işlay oladi.

ASGI talablariga javob bersa, middleware aynan FastAPI yoki Starlette uçun yozilgan bölişi şart emas.

Odatda ASGI middleware birinçi argument sifatida ASGI ilovasini qabul qiladigan class böladi.

Şu sababli boşqa kutubxonalarning ASGI middleware qöllanmalarida taxminan şu usul körsatiladi:

```Python
from unicorn import UnicornMiddleware

app = SomeASGIApp()

new_app = UnicornMiddleware(app, some_config="rainbow")
```

FastAPI (aniqroği, Starlette) buni soddaroq qiliş imkonini beradi. Bu usulda server xatolarini içki middleware qayta işlaydi va özingiz yozgan exception handler ham töğri işlaydi.

Buning uçun CORS misolidagi kabi `app.add_middleware()` ni çaqiring.

```Python
from fastapi import FastAPI
from unicorn import UnicornMiddleware

app = FastAPI()

app.add_middleware(UnicornMiddleware, some_config="rainbow")
```

`app.add_middleware()` birinçi argument sifatida middleware class ni oladi. Qolgan argumentlar middleware ga uzatiladi.

## Tayyor middleware vositalari { #integrated-middlewares }

**FastAPI** da köp uçraydigan vazifalar uçun bir neçta middleware bor. Ularni qanday işlatişni körib çiqamiz.

/// note | Texnik tafsilotlar

Keyingi misollarda `from starlette.middleware.something import SomethingMiddleware` deb yozsa ham böladi.

Qulaylik uçun **FastAPI** bu vositalarni `fastapi.middleware` orqali taqdim etadi. Ularning aksariyati bevosita Starlette tarkibidan olingan.

///

## `HTTPSRedirectMiddleware` { #httpsredirectmiddleware }

Bu middleware kiruvçi barça request `https` yoki `wss` orqali kelişini ta’minlaydi.

`http` yoki `ws` orqali kelgan request tegişli xavfsiz protokolga yönaltiriladi.

{* ../../docs_src/advanced_middleware/tutorial001.py hl[2,6] *}

## `TrustedHostMiddleware` { #trustedhostmiddleware }

HTTP Host Header hujumlaridan himoya qiliş uçun har bir request dagi `Host` header qiymatini tekşiradi.

{* ../../docs_src/advanced_middleware/tutorial002.py hl[2,6:8] *}

Quyidagi argumentlardan foydalaniş mumkin:

* `allowed_hosts` — host sifatida ruxsat berilgan domen nomlari röyxati. Subdomenlar uçun `*.example.com` kabi wildcard yozuv ham işlaydi. Istalgan host ga ruxsat beriş uçun `allowed_hosts=["*"]` deb yozing yoki bu middleware ni qöşmang.
* `www_redirect` — qiymati `True` bölsa, ruxsat etilgan host ning `www` siz manziliga yuborilgan request uning `www` bilan boşlanadigan manziliga yönaltiriladi. Standart qiymati `True`.

Request tekşiruvdan ötmasa, `400` javob qaytadi.

## `GZipMiddleware` { #gzipmiddleware }

Request ning `Accept-Encoding` header qismida `"gzip"` bölsa, bu middleware javobni GZip yordamida siqadi.

U oddiy va streaming javoblar bilan işlaydi.

{* ../../docs_src/advanced_middleware/tutorial003.py hl[2,6] *}

Quyidagi argumentlardan foydalaniş mumkin:

* `minimum_size` — javobning baytlardagi hajmi bundan kiçik bölsa, u siqilmaydi. Standart qiymati `500`.
* `compresslevel` — GZip siqiş darajasi, 1 dan 9 gaça butun son. Standart qiymati `9`. Daraja past bölsa, siqiş tezroq, fayl esa kattaroq böladi. Daraja baland bölsa, köproq vaqt sarflanadi, ammo fayl kiçikroq böladi.

## Boşqa middleware vositalari { #other-middlewares }

ASGI uçun yana köp middleware mavjud.

Masalan:

* [Uvicorn tarkibidagi `ProxyHeadersMiddleware`](https://github.com/Kludex/uvicorn/blob/main/uvicorn/middleware/proxy_headers.py)
* [MessagePack](https://github.com/florimondmanca/msgpack-asgi)

Boşqa variantlar uçun [Starlette middleware hujjatlari](https://starlette.dev/middleware/) va [ASGI Awesome List](https://github.com/florimondmanca/awesome-asgi) bilan tanişing.
