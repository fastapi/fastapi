# Middleware { #middleware }

**FastAPI** ilovasiga middleware qöşa olasiz.

Middleware — har bir **request** muayyan *path operation* ga yetib borişidan oldin va har bir **response** qaytib ketişidan oldin işlaydigan funksiya.

* U ilovaga kelgan har bir **request** ni qabul qiladi.
* **Request** bilan biror amal bajarişi yoki kerakli kodni işga tuşirişi mumkin.
* Keyin **request** ni qayta işlaş uçun ilovaning keyingi qismiga, ya’ni tegişli *path operation* ga uzatadi.
* Ilova (*path operation*) yaratgan **response** ni qabul qiladi.
* **Response** ni özgartirişi yoki boşqa kerakli kodni bajarişi mumkin.
* Oxirida **response** ni qaytaradi.

/// note | Texnik tafsilotlar

Dependency da `yield` işlatilgan bölsa, undan keyingi yakunlovçi kod middleware dan *keyin* bajariladi.

Ilovaga qöşilgan [background task lar](background-tasks.md) barça middleware lardan *keyin* bajariladi. Bu haqda keyinroq öqiysiz.

///

## Middleware yaratiş { #create-a-middleware }

Funksiya ustiga `@app.middleware("http")` decorator yozing.

Middleware funksiyasi quyidagilarni qabul qiladi:

* `request`.
* `request` parametrini qabul qiladigan `call_next` funksiyasi.
    * Bu funksiya `request` ni tegişli *path operation* ga uzatadi.
    * Keyin öşa *path operation* yaratgan `response` ni qaytaradi.
* `response` ni qaytarişdan oldin unga qöşimça özgariş kiritişingiz mumkin.

{* ../../docs_src/middleware/tutorial001.py hl[8:9,11,14] *}

/// tip | Maslahat

Özingizga xos header qöşişda [`X-` prefiksidan foydalaniş](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers) mumkinligini yodda tuting.

Brauzerda işlayotgan client maxsus header ni öqiy olişi uçun uni [CORS sozlamalarida](cors.md) `expose_headers` parametriga qöşing. Bu parametr [Starlette ning CORS hujjatlarida](https://starlette.dev/middleware/#corsmiddleware) berilgan.

///

/// note | Texnik tafsilotlar

`from starlette.requests import Request` deb ham yozişingiz mumkin.

`Request` bevosita Starlette dan keladi. **FastAPI** uni qulaylik uçun ham taqdim etadi.

///

### `response` dan oldin va keyin { #before-and-after-the-response }

Kod *path operation* `request` ni qabul qilişidan oldin işlaşi mumkin.

Şuningdek, `response` yaratilgandan keyin, lekin u qaytarilişidan oldin ham kod bajara olasiz.

Masalan, request ni qayta işlaş va javob yaratiş uçun ketgan vaqtni soniyalarda körsatadigan `X-Process-Time` header qöşing:

{* ../../docs_src/middleware/tutorial001.py hl[10,12:13] *}

/// tip | Maslahat

Bu yerda `time.time()` örniga [`time.perf_counter()`](https://docs.python.org/3/library/time.html#time.perf_counter) işlatamiz, çunki bunday oraliqni ölçaşda u aniqroq bölişi mumkin. 🤓

///

## Bir neçta middleware ning bajariliş tartibi { #multiple-middleware-execution-order }

`@app.middleware()` decorator yoki `app.add_middleware()` methodi yordamida qöşilgan har bir yangi middleware ilovani taşqaridan öraydi. Şu tariqa qatlamlar hosil böladi. Oxirgi qöşilgan middleware *eng taşqi qatlamni*, birinçi qöşilgani esa *eng içki qatlamni* hosil qiladi.

Request kelganda *eng taşqi* middleware birinçi işlaydi.

Response qaytganda esa aynan şu middleware oxirida işlaydi.

Masalan:

```Python
app.add_middleware(MiddlewareA)
app.add_middleware(MiddlewareB)
```

Natijada tartib quyidagiça:

* **Request**: MiddlewareB → MiddlewareA → route

* **Response**: route → MiddlewareA → MiddlewareB

Qatlamlaniş tufayli middleware lar qaysi tartibda işlaşini oldindan biliş va boşqariş mumkin.

## Boşqa middleware lar { #other-middlewares }

Keyinroq [Çuqurlaştirilgan qöllanma — Middleware](../advanced/middleware.md) bölimida boşqa middleware lar haqida öqiysiz.

Keyingi bölimda middleware yordamida <abbr title="Cross-Origin Resource Sharing">CORS</abbr> ni qanday sozlaşni körib çiqamiz.
