# Response ni bevosita qaytariş { #return-a-response-directly }

**FastAPI** da *path operation* odatda `dict`, `list`, Pydantic modeli, ma’lumotlar bazasi modeli yoki boşqa ma’lumotni qaytara oladi.

[Response model](../tutorial/response-model.md) e’lon qilsangiz, FastAPI Pydantic yordamida ma’lumotni şu model asosida JSON ga aylantiradi.

Response model e’lon qilinmasa, FastAPI [JSON compatible encoder](../tutorial/encoder.md) bölimida tuşuntirilgan `jsonable_encoder` yordamida ma’lumotni tayyorlab, `JSONResponse` ga joylaydi.

`JSONResponse` ni özingiz yaratib qaytarsangiz ham böladi.

/// tip | Maslahat

Odatda [response model](../tutorial/response-model.md) orqali tezroq natija olasiz. Bunda JSON serialization ni Pydantic Rust kodida bajaradi. `JSONResponse` ni bevosita qaytarganda esa bu afzallikdan foydalanilmaydi.

///

## `Response` qaytariş { #return-a-response }

`Response` yoki undan meros olgan istalgan class obyektini qaytarişingiz mumkin.

/// note | Eslatma

`JSONResponse` ning özi ham `Response` dan meros olgan.

///

`Response` qaytarsangiz, **FastAPI** uni öz holiça client ga uzatadi.

U Pydantic modellari orqali ma’lumotni qayta işlamaydi, javob içidagilarni boşqa tipga ham ötkazmaydi.

Bu sizga katta **erkinlik** beradi. Istalgan tipdagi ma’lumotni qaytara olasiz, e’lon qilingan tip va validation qoidalarini ham özingiz boşqarasiz.

**Mas’uliyat** ham sizda böladi. Ma’lumot töğri ekanini, kerakli formatda ekanini va serialization qiliş mumkinligini tekşirişingiz kerak.

## `Response` uçun ma’lumotni `jsonable_encoder` bilan tayyorlaş { #using-the-jsonable-encoder-in-a-response }

**FastAPI** qaytargan `Response` obyektingizni özgartirmaydi. Şuning uçun uning mazmuni javobga tayyor ekanini tekşiring.

Masalan, Pydantic modelini `JSONResponse` içiga joylaşdan oldin uni `dict` ga ötkazing. `datetime`, `UUID` va boşqa tipdagi qiymatlar ham JSON bilan mos körinişga keltirilişi kerak.

Ma’lumotni response ga berişdan oldin `jsonable_encoder` yordamida tayyorlaş mumkin:

{* ../../docs_src/response_directly/tutorial001.py hl[5:6,20:21] *}

/// note | Texnik tafsilotlar

Bu yerda `from starlette.responses import JSONResponse` ham işlaydi.

Sizga qulay bölişi uçun **FastAPI** `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Mavjud response class larining aksariyati Starlette dan keladi.

///

## Öz `Response` obyektingizni qaytariş { #returning-a-custom-response }

Yuqoridagi misolda kerakli qismlar bor, ammo `item` ning özini qaytarsangiz ham bölardi. **FastAPI** uni avtomatik ravişda `dict` ga ötkazib, `JSONResponse` ga joylagan bölardi.

Endi özingizga kerakli formatdagi javobni qanday qaytarişni körib çiqamiz.

Masalan, [XML](https://en.wikipedia.org/wiki/XML) formatidagi javob qaytarmoqçisiz.

XML matnini satrga yozing, satrni `Response` ga bering va öşa javobni qaytaring:

{* ../../docs_src/response_directly/tutorial002.py hl[1,18] *}

## Response model qanday işlaydi? { #how-a-response-model-works }

Path operation da [response model yoki return type](../tutorial/response-model.md) e’lon qilsangiz, **FastAPI** Pydantic orqali ma’lumotni JSON ga aylantiradi.

{* ../../docs_src/response_model/tutorial001_01.py hl[16,21] *}

Bu amal Rust kodida bajarilgani uçun oddiy Python va `JSONResponse` bilan bajarilgandagidan ança tez bölişi mumkin.

`response_model` yoki return type berilganda, FastAPI bu iş uçun sekinroq `jsonable_encoder` dan ham, `JSONResponse` class idan ham foydalanmaydi.

U response model (yoki return type) asosida Pydantic yaratgan JSON baytlarini oladi va `application/json` media type bilan bevosita `Response` qaytaradi.

## Eslatmalar { #notes }

`Response` ni özingiz qaytarganda, undagi ma’lumot avtomatik tekşirilmaydi, serialization qilinmaydi va hujjatga qöşilmaydi.

Javobni [OpenAPI da qöşimça response lar](additional-responses.md) bölimidagi usul bilan baribir hujjatlaştira olasiz.

Keyingi bölimlarda öz `Response` class laringizni işlatib ham avtomatik ötkaziş va hujjatlaştiriş imkoniyatlarini saqlab qolişni körib çiqamiz.
