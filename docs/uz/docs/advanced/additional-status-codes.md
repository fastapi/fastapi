# Qöşimça status code { #additional-status-codes }

Odatda **FastAPI** response uçun `JSONResponse` dan foydalanadi: *path operation* qaytargan ma’lumotni `JSONResponse` içiga joylaydi.

Bunda standart status code yoki *path operation* da siz bergan qiymat işlatiladi.

## Qöşimça status code qaytariş { #additional-status-codes_1 }

Asosiy status code dan boşqa natijani bildiriş uçun `Response` obyektini, masalan, `JSONResponse` ni bevosita qaytaring va unga kerakli status code bering.

Deylik, *path operation* mavjud elementni yangilaganda 200 “OK” qaytarişi kerak.

U yangi elementni ham qabul qilsin. Element avval bölmasa, uni yaratib, 201 “Created” qaytarsin.

Buning uçun `JSONResponse` ni import qiling va ma’lumotni öşa obyekt orqali qaytarganda `status_code` qiymatini belgilang:

{* ../../docs_src/additional_status_codes/tutorial001.py hl[4,25] *}

/// warning | Ogohlantiriş

Yuqoridagi kabi `Response` obyektini bevosita qaytarsangiz, u öz holiça yuboriladi.

Model asosida serialization kabi amallar bajarilmaydi.

Qaytayotgan ma’lumotni özingiz tekşiring. `JSONResponse` işlatayotganda qiymatlar JSON uçun yaroqli bölişi kerak.

///

/// note | Texnik tafsilotlar

`from starlette.responses import JSONResponse` deb import qiliş ham mumkin.

**FastAPI** qulaylik uçun `starlette.responses` tarkibini `fastapi.responses` orqali ham taqdim etadi. Response turlarining aksariyati Starlette dan keladi. `status` uçun ham şu qoida amal qiladi.

///

## OpenAPI va API hujjatlari { #openapi-and-api-docs }

Qöşimça status code va response obyektlarini bevosita qaytarsangiz, ular OpenAPI schema va API hujjatlariga avtomatik kiritilmaydi. FastAPI kod qaysi natijani qaytarişini oldindan bila olmaydi.

Bularni kodning özida [qöşimça response tavsiflari](additional-responses.md) yordamida hujjatlaştira olasiz.
