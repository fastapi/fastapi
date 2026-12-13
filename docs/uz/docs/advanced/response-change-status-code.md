# Response status code qiymatini özgartiriş { #response-change-status-code }

[Response status code](../tutorial/response-status-code.md) bölimida standart qiymatni qanday belgilaşni körgansiz.

Ba’zan esa natijaga qarab boşqa status code qaytariş kerak böladi.

## Qöllanişiga misol { #use-case }

Masalan, odatda `200` “OK” HTTP status code qaytarmoqçisiz.

Ma’lumot hali mavjud bölmasa, uni yaratib, `201` “CREATED” qaytarmoqçisiz.

Şu bilan birga qaytariladigan ma’lumotni `response_model` orqali filtrlaş va kerakli körinişga ötkaziş imkoniyati ham kerak.

Bunday holatda `Response` parametridan foydalaning.

## `Response` parametridan foydalaniş { #use-a-response-parameter }

Cookie va header bilan işlagandagi kabi, *path operation function* uçun `Response` tipidagi parametr e’lon qilişingiz mumkin.

Şu *vaqtinçalik* response obyektida `status_code` qiymatini belgilang.

{* ../../docs_src/response_change_status_code/tutorial001.py hl[1,9,12] *}

Söng odatdagidek kerakli obyektni qaytaring (masalan, `dict` yoki ma’lumotlar bazasi modeli).

Agar `response_model` e’lon qilingan bölsa, u qaytarilgan obyektni filtrlab, kerakli körinişga ötkazadi.

**FastAPI** *vaqtinçalik* response obyektidan status code, cookie va header qiymatlarini oladi. Ularni funksiya qaytargan qiymat bilan birga yakuniy response tarkibiga joylaydi. `response_model` berilgan bölsa, qiymat şu model asosida filtrlanadi.

Dependency içida ham `Response` parametrini e’lon qilib, status code qiymatini belgilaş mumkin. Qiymat bir neça marta özgartirilsa, oxirgi qiymat amal qiladi.
