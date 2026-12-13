# OpenAPI callback { #openapi-callbacks }

API dagi *path operation* boşqa dasturçi yaratgan *taşqi API* ga request yuborişni boşlab berişi mumkin. Öşa dasturçi sizning API foydalanuvçingiz ham bölişi mumkin.

Ilovangizning taşqi API ga qayta murojaat qilişi *callback* deyiladi. Avval taşqi dastur sizning API ga request yuboradi, keyin sizning API öşa dasturçining *taşqi API* siga request bilan murojaat qiladi.

Bunda taşqi API qanday bölişi kerakligini hujjatlaştiriş foydali: qaysi *path operation* kerak, u qanday body qabul qiladi va qanday response qaytaradi?

## Callback işlatadigan ilova { #an-app-with-callbacks }

Bir misolni körib çiqaylik.

Deylik, siz hisob-faktura yaratadigan ilova işlab çiqyapsiz.

Har bir hisob-fakturada `id`, ixtiyoriy `title`, `customer` va `total` bor.

API foydalanuvçisi (taşqi dasturçi) POST request orqali hisob-faktura yaratadi.

Keyin, deylik, sizning API:

* Hisob-fakturani öşa dasturçining mijoziga yuboradi.
* Tölovni qabul qiladi.
* API foydalanuvçisiga (taşqi dasturçiga) xabarnoma yuboradi.
    * Buning uçun *sizning API* dasturçi taqdim etgan *taşqi API* ga POST request yuboradi. Ana şu — callback.

## Odatdagi **FastAPI** ilovasi { #the-normal-fastapi-app }

Avval callback qöşilişidan oldingi ilovani köraylik.

Unda `Invoice` body hamda callback manzili yozilgan `callback_url` query parameter ni qabul qiladigan *path operation* bor.

Bu qism odatiy, kodning aksariyati taniş bölsa kerak:

{* ../../docs_src/openapi_callbacks/tutorial001.py hl[7:11,34:51] *}

/// tip | Maslahat

`callback_url` query parameter tipi — Pydantic ning [Url](https://pydantic.dev/docs/validation/latest/api/pydantic/networks/) tipi.

///

Yangi qism — *path operation decorator* ga berilgan `callbacks=invoices_callback_router.routes` argumenti. Uning vazifasini quyida körib çiqamiz.

## Callback ni hujjatlaştiriş { #documenting-the-callback }

Callback ning haqiqiy kodi ilovangizga boğliq.

U bir ilovadan ikkinçisiga ança farq qilişi mumkin.

Ba’zan bir-ikki qatorning özi yetadi:

```Python
callback_url = "https://example.com/api/v1/invoices/events/"
httpx.post(callback_url, json={"description": "Invoice paid", "paid": True})
```

Eng muhim jihatlardan biri — API foydalanuvçisi (taşqi dasturçi) *taşqi API* ni töğri yozişidir. U *sizning API* callback ning request body qismida qanday ma’lumot yuborişini bilişi kerak.

Şuning uçun endi *sizning API* dan callback qabul qiladigan *taşqi API* qanday bölişi kerakligini tasvirlovçi kod yozamiz.

Hujjatlar API ning `/docs` manzilida Swagger UI orqali körinadi. Taşqi dasturçilar ularga qarab öz API sini yarata oladi.

Bu misol callback ni yuborişni (balki bunga bir qator kod yetar) emas, uning hujjatlarini yaratişni körsatadi.

/// tip | Maslahat

Callback ning özi oddiy HTTP request dir.

Uni yozayotganda [HTTPX](https://www.python-httpx.org) yoki [Requests](https://requests.readthedocs.io/) kabi kutubxonadan foydalanişingiz mumkin.

///

## Callback hujjatlari uçun kod yoziş { #write-the-callback-documentation-code }

Bu kod ilovangizda bajarilmaydi. U faqat *taşqi API* qanday bölişi kerakligini *hujjatlaştiradi*.

**FastAPI** yordamida avtomatik API hujjatlarini yaratiş usuli sizga allaqaçon taniş.

Öşa usulda sizning API çaqiradigan va *taşqi API* amalga oşiradigan *path operation* larni tasvirlab, ularning hujjatini yaratamiz.

/// tip | Maslahat

Bunday kodni yozayotganda özingizni *taşqi dasturçi* örnida tasavvur qiling. Göyo hozir öz API ngizni emas, *taşqi API* ni yaratyapsiz.

Bu qaraş *taşqi API* da parametrlar, body uçun Pydantic modeli va response modeli qayerda bölişini tuşunişni osonlaştiradi.

///

### Callback uçun `APIRouter` yaratiş { #create-a-callback-apirouter }

Bir yoki bir neçta callback ni saqlaydigan yangi `APIRouter` yarating.

{* ../../docs_src/openapi_callbacks/tutorial001.py hl[1,23] *}

### Callback *path operation* yaratiş { #create-the-callback-path-operation }

Callback *path operation* ni e’lon qiliş uçun yuqorida yaratilgan `APIRouter` dan foydalaning.

U oddiy FastAPI *path operation* kabi körinadi:

* Qabul qiladigan body si e’lon qilinişi mumkin, masalan, `body: InvoiceEvent`.
* Qaytaradigan javobi ham körsatilişi mumkin, masalan, `response_model=InvoiceEventReceived`.

{* ../../docs_src/openapi_callbacks/tutorial001.py hl[14:16,19:20,26:30] *}

Oddiy *path operation* dan ikkita asosiy farqi bor:

* Ilovangiz bu funksiyani çaqirmaydi. U *taşqi API* ni hujjatlaştiriş uçun yozilgan, şuning uçun tanasiga `pass` yoziş yetarli.
* *Path* tarkibida [OpenAPI 3 ifodasi](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md#key-expression) bölişi mumkin. Unda *sizning API* ga kelgan dastlabki request ning parametrlari va qismlariga murojaat qilinadi.

### Callback path ifodasi { #the-callback-path-expression }

Callback *path* tarkibidagi [OpenAPI 3 ifodasi](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md#key-expression) *sizning API* ga yuborilgan birinçi request qismlaridan foydalanişi mumkin.

Misolimizda u quyidagi `str`:

```Python
"{$callback_url}/invoices/{$request.body.id}"
```

Agar API foydalanuvçisi (taşqi dasturçi) sizning API ga quyidagi request ni:

```
https://yourapi.com/invoices/?callback_url=https://www.external.org/events
```

mana bu JSON body bilan yuborsa:

```JSON
{
    "id": "2expen51ve",
    "customer": "Mr. Richie Rich",
    "total": "9999"
}
```

*sizning API* hisob-fakturani qayta işlaydi va keyinroq `callback_url` manziliga (*taşqi API* ga) callback request yuboradi:

```
https://www.external.org/events/invoices/2expen51ve
```

Uning JSON body si taxminan şunday böladi:

```JSON
{
    "description": "Payment celebration",
    "paid": true
}
```

*Taşqi API* dan esa şu körinişdagi JSON javob kutiladi:

```JSON
{
    "ok": true
}
```

/// tip | Maslahat

Callback URL tarkibida `callback_url` query parameter orqali kelgan `https://www.external.org/events` manzili va JSON body içidagi hisob-faktura `id` qiymati (`2expen51ve`) qatnaşganiga e’tibor bering.

///

### Callback router ni qöşiş { #add-the-callback-router }

Endi yuqorida yaratgan callback router içida *taşqi dasturçi* öz API sida yozişi kerak bölgan *callback path operation* lar bor.

*Sizning API dagi path operation decorator* ning `callbacks` parametriga şu router ning `.routes` atributini bering:

{* ../../docs_src/openapi_callbacks/tutorial001.py hl[33] *}

/// tip | Maslahat

`callbacks=` ga router ning özi (`invoices_callback_router`) emas, aynan `invoices_callback_router.routes` uzatiladi. FastAPI callback OpenAPI hujjatlarini yaratişda şu route lardan foydalanadi.

///

### Hujjatlarni tekşiriş { #check-the-docs }

Ilovani işga tuşirib, [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilini oçing.

Hujjatlarda *path operation* uçun “Callbacks” bölimi paydo böladi. Unda *taşqi API* qanday bölişi kerakligi körsatiladi:

<img src="/img/tutorial/openapi-callbacks/image01.png">
