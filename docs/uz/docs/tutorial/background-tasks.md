# Background task { #background-tasks }

Response qaytarilgandan *keyin* bajariladigan vazifani background task sifatida belgilay olasiz.

Ayrim işlarni request kelgandan keyin bajariş kerak, lekin javob oliş uçun client şu iş tugagunça kutib turişi şart emas.

Masalan:

* Biror amal bajarilgandan keyin email orqali xabar yuboriş:
    * Email serverga ulaniş va xat jönatiş bir neça soniya olişi mumkin. Javobni darhol qaytarib, xatni orqa fonda yuborişingiz mumkin.
* Ma’lumotga işlov beriş:
    * Masalan, yuklangan faylga işlov beriş köp vaqt olsa, “Accepted” (HTTP 202) javobini qaytaring va faylga orqa fonda işlov bering.

## `BackgroundTasks` dan foydalaniş { #using-backgroundtasks }

Avval `BackgroundTasks` ni import qiling. *Path operation function* da tipi `BackgroundTasks` bölgan parametr e’lon qiling:

{* ../../docs_src/background_tasks/tutorial001.py hl[1,13] *}

**FastAPI** `BackgroundTasks` obyektini özi yaratadi va şu parametr orqali funksiyaga uzatadi.

## Vazifani bajaradigan funksiya yaratiş { #create-a-task-function }

Orqa fonda işlaydigan funksiyani yozing.

U parametr qabul qila oladigan oddiy funksiya.

Uni `async def` yoki odatiy `def` bilan yozişingiz mumkin. **FastAPI** ikkalasini ham töğri işga tuşiradi.

Bu misolda funksiya email yuborişni taqlid qilib, xabarni faylga yozadi.

Faylga yozişda `async` va `await` işlatilmagani uçun funksiyani oddiy `def` bilan e’lon qilamiz:

{* ../../docs_src/background_tasks/tutorial001.py hl[6:9] *}

## Vazifani qöşiş { #add-the-background-task }

*Path operation function* içida background task obyektining `.add_task()` methodiga vazifani bajaradigan funksiyani bering:

{* ../../docs_src/background_tasks/tutorial001.py hl[14] *}

`.add_task()` quyidagi argumentlarni qabul qiladi:

* Orqa fonda bajariladigan funksiya (`write_notification`).
* Şu funksiyaga ketma-ket uzatiladigan positional argumentlar (`email`).
* Funksiyaga nomi bilan uzatiladigan keyword argumentlar (`message="some notification"`).

## Dependency injection { #dependency-injection }

`BackgroundTasks` dependency injection bilan ham işlaydi. Şu tipdagi parametrni *path operation function*, dependency, sub-dependency va boşqa darajalarda e’lon qilişingiz mumkin.

**FastAPI** barça darajalarda bitta obyektni qayta işlatadi. Natijada vazifalar bir joyga yiğiladi va keyin orqa fonda bajariladi:


{* ../../docs_src/background_tasks/tutorial002.py hl[13,15,22,25] *}


Bu misolda xabarlar response yuborilgandan *keyin* `log.txt` fayliga yoziladi.

Request da query berilgan bölsa, birinçi background task uni log fayliga yozadi.

Keyin *path operation function* qöşgan ikkinçi vazifa `email` path parameter qiymatidan foydalanib xabar yozadi.

## Texnik tafsilotlar { #technical-details }

`BackgroundTasks` class bevosita [`starlette.background`](https://starlette.dev/background/) modulidan olinadi.

Uni `fastapi` dan import qilişingiz mumkin. Şu yöl bilan `starlette.background` içidagi nomi juda öxşaş `BackgroundTask` (oxirida `s` yöq) bilan adaştirmaysiz.

*Path operation function* parametri sifatida aynan `BackgroundTasks` ni işlatib, qolgan işni **FastAPI** ga topşirasiz. `Request` obyektidan bevosita foydalanganda ham şunday böladi.

FastAPI bilan `BackgroundTask` ni alohida işlatmoqçi bölsangiz, obyektni özingiz yarating va uni öz içiga olgan Starlette `Response` obyektini qaytaring.

Batafsil ma’lumot [Starlette ning Background Tasks hujjatlarida](https://starlette.dev/background/) bor.

## Qaysi holatda boşqa vosita kerak? { #caveat }

Vazifa katta hisob-kitob talab qilsa va ilova bilan bir process da işlaşi şart bölmasa (masalan, umumiy xotira yoki özgaruvçilarga ehtiyoj bölmasa), [Celery](https://docs.celeryq.dev) kabi yirikroq vosita mos keladi.

Bunday vositalar murakkabroq sozlamalarni hamda RabbitMQ yoki Redis kabi xabarlar navbatini boşqaruvçi xizmatni talab qilişi mumkin. Evaziga vazifalarni bir neçta process da, hatto bir neçta serverda bajara olasiz.

Vazifaga ayni **FastAPI** ilovasidagi özgaruvçi va obyektlar kerak bölsa yoki email xabari yuboriş kabi kiçik iş uçun `BackgroundTasks` yetarli.

## Xulosa { #recap }

Background task qöşiş uçun `BackgroundTasks` ni import qiling va uni *path operation function* yoki dependency parametri sifatida işlating.
