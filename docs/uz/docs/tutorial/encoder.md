# JSON bilan mos qiymatga ötkaziş { #json-compatible-encoder }

Ba’zan qiymatni (masalan, Pydantic modelini) JSON bilan mos tuzilişga, masalan `dict` yoki `list` ga ötkaziş kerak böladi.

Masalan, ma’lumotni bazaga saqlaşda.

Buning uçun **FastAPI** da `jsonable_encoder()` funksiyasi bor.

## `jsonable_encoder` dan foydalaniş { #using-the-jsonable-encoder }

Faraz qiling, `fake_db` bazasi faqat JSON bilan mos qiymatlarni qabul qiladi.

Masalan, `datetime` obyektlarini saqlay olmaydi, çunki JSON da bunday tip yöq.

Şu sababli `datetime` obyektini [ISO formatida](https://en.wikipedia.org/wiki/ISO_8601) yozilgan `str` qiymatiga aylantiriş kerak.

Xuddi şunday, baza atributlari bor Pydantic modeli örniga `dict` kutadi.

Buning uçun `jsonable_encoder` ni işlatiş mumkin.

U Pydantic modeli kabi obyektni qabul qilib, uning JSON bilan mos körinişini qaytaradi:

{* ../../docs_src/encoder/tutorial001.py hl[4,21] *}

Bu misolda Pydantic modeli `dict` ga, `datetime` esa `str` ga aylanadi.

Natijani Python standart kutubxonasidagi [`json.dumps()`](https://docs.python.org/3/library/json.html#json.dumps) bilan JSON ga aylantiriş mumkin.

Natija JSON matni yozilgan bitta uzun `str` emas. Bu oddiy Python tuzilmasi (masalan, `dict`); uning içidagi barça qiymatlar, hatto eng içkaridagilari ham JSON bilan mos.

/// note | Eslatma

**FastAPI** ma’lumotni ögirişda `jsonable_encoder` dan özi ham foydalanadi. Funksiya boşqa vazifalarda ham qöl keladi.

///
