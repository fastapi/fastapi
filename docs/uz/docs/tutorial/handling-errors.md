# Xatolar bilan işlaş { #handling-errors }

API dan foydalanayotgan client ga xato haqida xabar beriş kerak böladigan holatlar köp.

Client brauzerdagi frontend, boşqa dasturçi yozgan kod yoki IoT qurilmasi bölişi mumkin.

Masalan, client ga quyidagilardan birini bildirişingiz kerak bölişi mumkin:

* Bu amalni bajariş uçun huquqi yetarli emas.
* Bu resursdan foydalanişga ruxsati yöq.
* Söralgan element mavjud emas.
* Yoki şunga öxşaş boşqa sabab bor.

Bunday holatlarda odatda **400 dan 499 gaça** bölgan **HTTP status code** qaytariladi.

200 dan 299 gaça bölgan kodlar ham bir guruhni taşkil qiladi. Ular request muvaffaqiyatli bajarilganini bildiradi.

400 guruhidagi kodlar esa client tomonidan yuborilgan request bilan boğliq xatoni bildiradi.

Taniş **“404 Not Found”** xabari (va u haqdagi hazillar) yodingizdami?

## `HTTPException` dan foydalaniş { #use-httpexception }

Client ga xatoni bildiradigan HTTP response yuboriş uçun `HTTPException` dan foydalaning.

### `HTTPException` ni import qiliş { #import-httpexception }

{* ../../docs_src/handling_errors/tutorial001.py hl[1] *}

### Kodda `HTTPException` kötariş { #raise-an-httpexception-in-your-code }

`HTTPException` — API uçun qöşimça ma’lumot saqlaydigan oddiy Python exception.

Şu sababli uni `raise` orqali kötarasiz. Buning uçun `return` işlatilmaydi.

*Path operation function* içida çaqirilgan yordamçi funksiyada ham `HTTPException` kötara olasiz. Şunda qolgan kod bajarilmaydi, joriy request ni qayta işlaş darhol töxtaydi va client `HTTPException` da körsatilgan HTTP xatosini oladi.

Qiymat qaytariş va exception kötariş örtasidagi bu farq dependency va xavfsizlik haqidagi bölimlarda yanada yaqqol körinadi.

Misolda client mavjud bölmagan ID böyiça element söraydi. Şunda `404` status code bilan exception kötaramiz:

{* ../../docs_src/handling_errors/tutorial001.py hl[11] *}

### Client oladigan response { #the-resulting-response }

Client `http://example.com/items/foo` manzilini sörasa (`item_id` qiymati `"foo"`), HTTP status code 200 va quyidagi JSON javobni oladi:

```JSON
{
  "item": "The Foo Wrestlers"
}
```

Client `http://example.com/items/bar` manzilini sörasa (`item_id` qiymati `"bar"` bölgan element yöq), HTTP status code 404 (“not found”) va quyidagi JSON javobni oladi:

```JSON
{
  "detail": "Item not found"
}
```

/// tip | Maslahat

`HTTPException` ni kötarayotganda `detail` sifatida matndan taşqari JSON ga ötkaziş mumkin bölgan istalgan qiymatni ham berişingiz mumkin.

Masalan, `dict` yoki `list` bering.

**FastAPI** ularni avtomatik ravişda JSON ga ötkazadi.

///

## Öz header laringizni qöşiş { #add-custom-headers }

Ayrim holatlarda, masalan, ba’zi xavfsizlik mexanizmlari bilan işlaganda, HTTP xatosiga qöşimça header kiritiş kerak böladi.

Odatda buni kodingizda bevosita yozişga ehtiyoj bölmaydi.

Murakkabroq holatda zarur bölsa, header larni quyidagiça qöşing:

{* ../../docs_src/handling_errors/tutorial002.py hl[14] *}

## Öz exception handler ingizni röyxatga oliş { #install-custom-exception-handlers }

[Starlette ning exception vositalari](https://starlette.dev/exceptions/) bilan öz exception handler ingizni qöşa olasiz.

Deylik, kodingiz yoki kutubxonangiz `raise` bilan özingiz belgilagan `UnicornException` ni kötaradi.

Bu exception ni butun FastAPI ilovasi böyiça bir joyda qayta işlamoqçisiz.

`@app.exception_handler()` yordamida quyidagi handler ni qöşing:

{* ../../docs_src/handling_errors/tutorial003.py hl[5:7,13:18,24] *}

Endi `/unicorns/yolo` ga murojaat qilsangiz, *path operation* içidagi `raise` bir `UnicornException` kötaradi.

Uni `unicorn_exception_handler` qayta işlaydi.

Natijada quyidagi JSON va HTTP status code `418` bilan aniq xato xabari qaytadi:

```JSON
{"message": "Oops! yolo did something. There goes a rainbow..."}
```

/// note | Texnik tafsilotlar

`from starlette.requests import Request` va `from starlette.responses import JSONResponse` import larini ham işlatişingiz mumkin.

**FastAPI** qulaylik uçun `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Aksariyat response class lari bevosita Starlette dan keladi. `Request` ham şunday.

///

## Standart exception handler larni almaştiriş { #override-the-default-exception-handlers }

**FastAPI** da tayyor exception handler lar bor.

Siz `raise` bilan `HTTPException` kötarganingizda yoki request dagi ma’lumot yaroqsiz bölganda ular standart JSON javobni qaytaradi.

Bu handler lar örniga özingiznikini körsatişingiz mumkin.

### Request validation xatosi uçun handler ni almaştiriş { #override-request-validation-exceptions }

Request da yaroqsiz ma’lumot bölsa, **FastAPI** içkarida `RequestValidationError` kötaradi.

Şu exception uçun ham standart handler bor.

Uni almaştiriş uçun `RequestValidationError` ni import qiling va handler ustiga `@app.exception_handler(RequestValidationError)` yozing.

Handler ga `Request` va exception obyekti uzatiladi.

{* ../../docs_src/handling_errors/tutorial004.py hl[2,14:19] *}

Endi `/items/foo` ga ötsangiz, quyidagi standart JSON xatosi örniga:

```JSON
{
    "detail": [
        {
            "loc": [
                "path",
                "item_id"
            ],
            "msg": "value is not a valid integer",
            "type": "type_error.integer"
        }
    ]
}
```

uning matnli körinişini olasiz:

```
Validation errors:
Field: ('path', 'item_id'), Error: Input should be a valid integer, unable to parse string as an integer
```

### `HTTPException` uçun handler ni almaştiriş { #override-the-httpexception-error-handler }

`HTTPException` handler ini ham xuddi şunday almaştiring.

Masalan, bu xatolar uçun JSON örniga oddiy matn qaytarmoqçi bölsangiz:

{* ../../docs_src/handling_errors/tutorial004.py hl[3:4,9:11,25] *}

/// note | Texnik tafsilotlar

`from starlette.responses import PlainTextResponse` ham işlaydi.

**FastAPI** qulaylik uçun `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Response turlarining aksariyati Starlette dan keladi.

///

/// warning | Ogohlantiriş

`RequestValidationError` qaysi faylning qaysi qatorida validation xatosi yuz berganini ham saqlaydi. Log yozayotganda bu tafsilotlar foydali.

Lekin exception ni töliq satrga ötkazib client ga qaytarsangiz, tizimingizning içki tafsilotlari oçilib qolişi mumkin. Misoldagi kod şuning uçun har bir xatoni alohida ajratib körsatadi.

///

### `RequestValidationError` tarkibidagi body dan foydalaniş { #use-the-requestvalidationerror-body }

`RequestValidationError` yaroqsiz ma’lumot bilan kelgan request ning `body` qiymatini saqlaydi.

Ilovani yaratiş paytida body ni logga yoziş, xatoni qidiriş yoki foydalanuvçiga qaytariş uçun undan foydalana olasiz.

{* ../../docs_src/handling_errors/tutorial005.py hl[14] *}

Quyidagi kabi yaroqsiz qiymatli element yuborib köring:

```JSON
{
  "title": "towel",
  "size": "XL"
}
```

Javobda qaysi ma’lumot yaroqsiz ekani va qabul qilingan body körinadi:

```JSON hl_lines="12-15"
{
  "detail": [
    {
      "loc": [
        "body",
        "size"
      ],
      "msg": "value is not a valid integer",
      "type": "type_error.integer"
    }
  ],
  "body": {
    "title": "towel",
    "size": "XL"
  }
}
```

#### FastAPI va Starlette dagi `HTTPException` farqi { #fastapis-httpexception-vs-starlettes-httpexception }

**FastAPI** ning öz `HTTPException` class i bor.

U Starlette dagi `HTTPException` class idan meros oladi.

Yagona farq — **FastAPI** `HTTPException` ning `detail` maydoniga JSON ga ötkaziladigan istalgan qiymatni qabul qiladi. Starlette `HTTPException` bu joyda satr kutadi.

Kodingizda odatdagidek **FastAPI** ning `HTTPException` obyektini kötaravering.

Handler ni röyxatga olişda esa Starlette ning `HTTPException` class ini körsating.

Şunda Starlette ning içki kodi, kengaytmasi yoki plug-in i Starlette `HTTPException` xatosini kötarsa ham, sizning handler ingiz uni tutib qayta işlaydi.

Bir misolda ikkala `HTTPException` ni farqlaş uçun Starlette dagisini `StarletteHTTPException` nomi bilan import qilamiz:

```Python
from starlette.exceptions import HTTPException as StarletteHTTPException
```

### **FastAPI** ning exception handler laridan qayta foydalaniş { #reuse-fastapis-exception-handlers }

Exception ni özingiz qisman qayta işlab, keyin **FastAPI** ning odatdagi handler ini işlatmoqçi bölsangiz, uni `fastapi.exception_handlers` dan import qiling:

{* ../../docs_src/handling_errors/tutorial006.py hl[2:5,15,21] *}

Bu misolda avval xatoni esda qolarli xabar bilan çop etamiz. Keyin öşa exception ni standart handler ga uzatamiz. Özingizga kerakli amalni ham şu örinda bajara olasiz.
