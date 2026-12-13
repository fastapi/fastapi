# Dataclass bilan işlaş { #using-dataclasses }

FastAPI **Pydantic** asosida qurilgan. Request va response tuzilişini Pydantic modellari bilan e’lon qilişni körib çiqdik.

FastAPI da [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) dan ham xuddi şunday foydalana olasiz:

{* ../../docs_src/dataclasses_/tutorial001.py hl[1,6:11,18:19] *}

Buni ham **Pydantic** ta’minlaydi. Unda [`dataclasses` uçun alohida yordam](https://pydantic.dev/docs/validation/latest/concepts/dataclasses/#usage-of-stdlib-dataclasses-with-basemodel) bor.

Yuqoridagi kodda Pydantic bevosita körinmaydi. Lekin FastAPI standart dataclass larni Pydantic dataclass körinişiga ötkaziş uçun Pydantic ni işlatadi.

Şuning uçun quyidagi imkoniyatlar ham saqlanadi:

* ma’lumotni tekşiriş (validation)
* ma’lumotni serialization qiliş
* ma’lumot tuzilişini hujjatlaştiriş va boşqalar.

Bular Pydantic modellari bilan bir xil işlaydi. Içkarida ham ikkala holatda Pydantic dan foydalaniladi.

/// note | Eslatma

Dataclass lar Pydantic modellaridagi barça imkoniyatlarga ega emas.

Ayrim holatlarda Pydantic modellaridan foydalanişga töğri keladi.

Lekin tayyor dataclass laringiz bor bölsa, ular asosida FastAPI bilan web API yaratişning qulay yöli şu. 🤓

///

## `response_model` uçun dataclass { #dataclasses-in-response-model }

`response_model` parametrida ham `dataclasses` ni körsata olasiz:

{* ../../docs_src/dataclasses_/tutorial002.py hl[1,6:12,18] *}

Dataclass avtomatik ravişda Pydantic dataclass körinişiga ötkaziladi.

Natijada uning schema tavsifi API hujjatlari interfeysida körinadi:

<img src="/img/tutorial/dataclasses/image01.png">

## Içma-iç tuzilmalarda dataclass { #dataclasses-in-nested-data-structures }

Murakkab tuzilmalar yasaş uçun `dataclasses` ni boşqa type annotation bilan birga işlatişingiz mumkin.

Ba’zan `dataclasses` ning Pydantic variantiga ehtiyoj bölişi mumkin. Masalan, avtomatik API hujjatlari yaratilayotganda xato çiqsa.

Bunday holda standart `dataclasses` modulini uning örnida xuddi şunday işlaydigan `pydantic.dataclasses` bilan almaştiring:

{* ../../docs_src/dataclasses_/tutorial003.py hl[1,4,7:10,13:16,22:24,27] *}

1. `field` ni ilgarigidek standart `dataclasses` modulidan import qilamiz.

2. `pydantic.dataclasses` ni `dataclasses` örnida bevosita işlatiş mumkin.

3. `Author` dataclass içida `Item` dataclass lari röyxati bor.

4. `Author` dataclass `response_model` parametri sifatida berilgan.

5. Request body sifatida dataclass bilan birga boşqa standart type annotation lardan ham foydalaniş mumkin.

    Bu yerda `Item` dataclass lari röyxati berilgan.

6. Qaytarilayotgan luğat içidagi `items` — dataclass lar röyxati.

    FastAPI ma’lumotni baribir JSON ga <dfn title="converting the data to a format that can be transmitted">serialize</dfn> qila oladi.

7. Bu yerda `response_model` tipi `Author` dataclass lari röyxatidan iborat.

    Yana bir bor: `dataclasses` va standart type annotation birga işlaydi.

8. Bu *path operation function* da `async def` örniga oddiy `def` işlatilgan.

    FastAPI da har doimgidek `def` va `async def` ni ehtiyojga qarab birga işlatiş mumkin.

    Qaysi holatda qaysi biri kerakligini eslaş uçun [`async` va `await`](../async.md#in-a-hurry) haqidagi bobning _“Vaqtingiz kammi?”_ bölimiga qarang.

9. Bu *path operation function* dataclass qaytarişi ham mumkin edi. Misolda esa içida ma’lumot bölgan luğatlar röyxatini qaytaradi.

    FastAPI response ni ögiriş uçun dataclass qatnaşgan `response_model` dan foydalanadi.

Murakkab ma’lumot tuzilmalari uçun `dataclasses` ni va boşqa type annotation larni turliça birlaştira olasiz.

Tafsilotlar yuqoridagi kodga biriktirilgan izohlarda berilgan.

## Batafsil { #learn-more }

`dataclasses` bilan boşqa Pydantic modellarini birga işlatiş, ulardan meros oliş yoki öz modelingiz tarkibiga qöşiş ham mumkin.

Batafsil ma’lumot [Pydantic hujjatlarining dataclass haqidagi bölimida](https://pydantic.dev/docs/validation/latest/concepts/dataclasses/) bor.

## Versiya { #version }

Bu imkoniyat FastAPI `0.67.0` versiyasidan beri mavjud. 🔖
