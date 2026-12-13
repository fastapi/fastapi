# Qöşimça ma’lumot tiplari { #extra-data-types }

Hozirgaça quyidagi keng tarqalgan tiplardan foydalandingiz:

* `int`
* `float`
* `str`
* `bool`

Bundan murakkabroq tiplardan ham foydalaniş mumkin.

Bunda avvalgi misollardagi barça imkoniyatlar saqlanadi:

* Kod muharririning yordami.
* Request bilan kelgan ma’lumotni ögiriş.
* Response ma’lumotini ögiriş.
* Qiymatlarni tekşiriş.
* Avtomatik annotation va hujjatlar.

## Boşqa tiplar { #other-data-types }

Quyida ayrim qöşimça tiplar keltirilgan:

* `UUID`:
    * Standart “Universally Unique Identifier”. Köp baza va tizimlarda ID sifatida işlatiladi.
    * Request va response da `str` körinişida ifodalanadi.
* `datetime.datetime`:
    * Python tilidagi `datetime.datetime`.
    * Request va response da ISO 8601 formatidagi `str` sifatida keladi, masalan: `2008-09-15T15:53:00+05:00`.
* `datetime.date`:
    * Python tilidagi `datetime.date`.
    * Request va response da ISO 8601 formatidagi `str` körinişida böladi, masalan: `2008-09-15`.
* `datetime.time`:
    * Python tilidagi `datetime.time`.
    * Request va response da ISO 8601 formatidagi `str` sifatida keladi, masalan: `14:23:55.003`.
* `datetime.timedelta`:
    * Python tilidagi `datetime.timedelta`.
    * Request va response da vaqt oraliği jami soniyalarni ifodalovçi `float` sifatida beriladi.
    * Pydantic vaqt oraliğini ISO 8601 formatida ifodalaşni ham qöllaydi. [Tafsilotlar hujjatlarda](https://pydantic.dev/docs/validation/latest/concepts/serialization/#custom-serializers).
* `frozenset`:
    * Request va response da `set` kabi talqin qilinadi:
        * Request dan röyxat öqiladi, takrorlar olib taşlanadi va qiymatlar `set` ga aylantiriladi.
        * Response da `set` yana `list` ga ötkaziladi.
        * Yaratilgan schema `set` qiymatlari takrorlanmasligini JSON Schema dagi `uniqueItems` yordamida körsatadi.
* `bytes`:
    * Python tilidagi standart `bytes`.
    * Request va response da `str` kabi talqin qilinadi.
    * Yaratilgan schema bu qiymatni formati `binary` bölgan `str` sifatida körsatadi.
* `Decimal`:
    * Python tilidagi standart `Decimal`.
    * Request va response da `float` kabi qabul qilinadi.
* Pydantic qöllaydigan barça tiplar [Pydantic ma’lumot tiplari](https://pydantic.dev/docs/validation/latest/concepts/types/) bölimida berilgan.

## Misol { #example }

Quyidagi *path operation* parametrlarida yuqoridagi ayrim tiplar işlatilgan.

{* ../../docs_src/extra_data_types/tutorial001.py hl[1,3,12:16] *}

Funksiya içida har bir parametr öz tabiiy tipiga ega. Masalan, sanalar ustida odatdagi amallarni bajariş mumkin:

{* ../../docs_src/extra_data_types/tutorial001.py hl[18:19] *}
