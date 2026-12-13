# Request body hajmini çeklaş { #request-body-limits }

Deylik, ilovangiz odatda kiçik JSON request larni qabul qiladi. Lekin foydalanuvçilar kattaroq fayllarni ham yuklay olişi kerak.

`FastAPI` ilovasini yaratişda `max_body_size` orqali hajm çegarasini baytlarda belgilang. Keyin `APIRouter` yoki alohida *path operation* uçun boşqa çegara qöya olasiz.

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` ilovaning 1 MiB (`1024 * 1024` bayt) çegarasidan foydalanadi.
* `POST /uploads/` uçun router da belgilangan çegara — 100 MiB.
* `POST /uploads/small` ning alohida çegarasi bor — 10 MiB.

## Qaysi baytlar hisobga olinadi? { #what-counts-toward-the-limit }

Çegara **butun request body** uçun amal qiladi. Bitta request da ikkita fayl yuborsangiz, ikkala fayl, barça forma maydonlari va multipart form ni kodlaşga ketgan baytlar qöşib hisoblanadi. URL va request header lari body tarkibiga kirmaydi.

Client body ni bölaklab, `Content-Length` header isiz yuborsa ham, **FastAPI** öqilgan baytlarni sanaydi. Çegara oşsa, FastAPI öqişni töxtatadi. Agar javobni yuboriş hali boşlanmagan bölsa, **413 Content Too Large** qaytaradi.

*Path operation* body ni özi öqisa, umumiy hajm hali ma’lum bölmagan paytda ham işga tuşişi mumkin. Masalan, yuklanayotgan faylni oqimdan vaqtinçalik faylga yozayotgan bölsangiz, uni foydalanuvçilarga oçişdan oldin oqimni oxirigaça öqing.

[`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile) bilan fayl kattalaşganda xotiradan diskka ötişi mumkin. Qayerda saqlanişidan qat’i nazar, uning barça baytlari öşa çegaraga kiradi.

## Router uçun standart çegara belgilaş { #set-a-default-for-a-router }

`max_body_size` ni `include_router()` ga ham beriş mumkin. Qöşilayotgan router öz çegarasini belgilamagan bölsa, şu qiymatdan foydalanadi. Alohida *path operation* bundan kiçikroq yoki kattaroq çegara belgilay oladi.

`max_body_size` standart `None` holatida qoldirilsa, uni öz içiga olgan router yoki ilovaning çegarasi amal qiladi. Mount qilingan ilova ham şu tarzda asosiy ilovaning çegarasini oladi. Heç qayerda qiymat belgilanmasa, FastAPI body hajmini çeklamaydi. Baytlar soni uçun musbat butun son bering. Faqat böş body ga ruxsat beriş uçun `0` ni belgilang.

/// note | Body ni öqiydigan middleware

Agar middleware body ni FastAPI *path operation* ni tanlaşidan oldin öqisa, şu öqiş uçun ilovaning çegarasi amal qiladi. Yuqoridagi misolda `await request.body()` ni çaqirgan middleware 2 MiB faylni 100 MiB ga ruxsat bergan router ga yetmasidan oldin rad etadi.

Middleware request ni mount qilingan ilovaga uzatsa, öqib bölingan baytlar ham öşa ilovaning çegarasiga kiradi.

Bunday fayllarni middleware öqişi zarur bölsa, ilova çegarasini ularga yetadigan qilib belgilang. Kiçikroq çegaralarni esa ular kerak bölgan *path operation* larga qöying.

///

## Forma maydonlari va fayllar uçun çegara belgilaş { #set-limits-for-form-fields-and-files }

Forma maydonlari va fayllarga oid çegaralarni `form_limits` orqali belgilaysiz.

Har bir limit yuqori darajadagi sozlamadan alohida meros olinadi. Bitta limitni özgartirsangiz, qolganlari avvalgi qiymatini saqlaydi. Ilovada, router da, `include_router()` da yoki alohida *path operation* da faqat kerakli qiymatni özgartirsangiz kifoya.

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` — matn maydonlarining eng köp soni. Standart qiymat — 1 000.
* `max_files` — multipart form içidagi fayllarning eng köp soni. Standart qiymat — 1 000.
* `max_part_size` — har bir matn maydonining baytlardagi eng katta hajmi. Standart qiymat — 1 MiB. URL-encoded forma uçun Starlette maydonning kodlangan nomi va qiymatini qöşib hisoblaydi.

FastAPI `Form`, `File` yoki `UploadFile` parametri uçun request ni tahlil qilganda bu sozlamalarni Starlette ga beradi. Bu qoida dependency içidagi parametrlarga ham tegişli. Parser çegarasi oşsa, HTTP 400 qaytadi. Yuklangan fayllar bilan birga butun request body hajmini çeklaş uçun `max_body_size` dan foydalaning.

Formani özingiz tahlil qilsangiz, çegaralarni birinçi `request.form()` çaqiruvida bering. Starlette natijani şu request uçun cache da saqlaydi.
