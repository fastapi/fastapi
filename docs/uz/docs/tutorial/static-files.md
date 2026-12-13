# Statik fayllar { #static-files }

Katalogdagi statik fayllarni avtomatik taqdim etiş uçun `StaticFiles` dan foydalaning.

/// tip | Maslahat

Frontend ni joylaştirmoqçi bölsangiz, `app.frontend()` dan foydalaning. Bu usul [Frontend](frontend.md) bölimida tuşuntirilgan.

`app.frontend()` içki tomondan `StaticFiles` ni işlatadi. U frontend uçun client-side routing bilan işlaş kabi qöşimça imkoniyatlar ham beradi.

///

## `StaticFiles` dan foydalaniş { #use-staticfiles }

* `StaticFiles` ni import qiling.
* `StaticFiles()` instance ni muayyan path ga ulang (mount).

{* ../../docs_src/static_files/tutorial001.py hl[2,6] *}

/// note | Texnik tafsilotlar

`from starlette.staticfiles import StaticFiles` deb import qiliş ham mumkin.

Qulaylik uçun **FastAPI** `starlette.staticfiles` tarkibini `fastapi.staticfiles` orqali ham taqdim etadi. Aslida u bevosita Starlette tarkibiga kiradi.

///

### Mount qiliş nima? { #what-is-mounting }

Mount qiliş degani muayyan path ga butun bir mustaqil ilovani ulaşdir. Undan boşlanadigan barça path bilan keyin şu ilova işlaydi.

Bu `APIRouter` qöşişdan farq qiladi. Mount qilingan ilova mustaqil böladi va uning endpointlari asosiy ilovaning OpenAPI tavsifi yoki hujjatlariga kirmaydi.

Bu haqda [Çuqurlaştirilgan qöllanmada](../advanced/index.md) batafsil öqişingiz mumkin.

## Tafsilotlar { #details }

Birinçi argumentdagi `"/static"` — kiçik ilova ulanadigan path. `"/static"` bilan boşlanadigan manzillarga kelgan request bilan şu ilova işlaydi.

`directory="static"` statik fayllar joylaşgan katalog nomini bildiradi.

`name="static"` orqali **FastAPI** içida murojaat qiliş uçun nom beriladi.

Bu parametrlar aynan `static` qiymatini olişi şart emas. Ularni ilovangizga moslab belgilang.

## Batafsil ma’lumot { #more-info }

Qöşimça imkoniyatlar [Starlette statik fayllar hujjatlarida](https://starlette.dev/staticfiles/) tasvirlangan.
