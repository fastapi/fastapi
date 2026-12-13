# Python tiplari bilan tanişuv { #python-types-intro }

Python da *type hint* (yoki *type annotation*) yoziş ixtiyoriy.

**Type hint** — özgaruvçining <dfn title="masalan, str, int, float, bool">tipini</dfn> körsatuvçi maxsus yozuv.

Özgaruvçilarning tipini belgilasangiz, muharrir va boşqa vositalar köproq yordam bera oladi.

Bu Python type hint larini tezda **örganiş yoki eslab oliş** uçun qisqa qöllanma. **FastAPI** bilan işlaşga yetadigan qismini körib çiqamiz. U köp emas.

**FastAPI** asosida aynan şu type hint lar yotadi. Uning köplab imkoniyatlari şundan kelib çiqadi.

Hatto **FastAPI** dan foydalanmasangiz ham, ular bilan tanişib qöyiş foydali.

/// note | Eslatma

Python type hint larini allaqaçon yaxşi bilsangiz, keyingi bobga ötavering.

///

## Tiplar nima uçun kerak? { #motivation }

Oddiy misoldan boşlaymiz:

{* ../../docs_src/python_types/tutorial001.py *}

Dastur işga tuşirilganda şu natija çiqadi:

```
John Doe
```

Funksiya quyidagi işlarni bajaradi:

* `first_name` va `last_name` qiymatlarini qabul qiladi.
* `title()` yordamida har birining birinçi harfini katta harfga ötkazadi.
* Örtasiga boş joy qöyib, ikkalasini <dfn title="Bir satr ketidan ikkinçisini qöşib, bitta satr hosil qiliş">birlaştiradi</dfn>.

{* ../../docs_src/python_types/tutorial001.py hl[2] *}

### Kodni tahrirlaş { #edit-it }

Bu juda sodda dastur.

Endi uni boşidan özingiz yozayotganingizni tasavvur qiling.

Funksiyani yozişni boşladingiz, parametrlarni kiritdingiz...

Endi birinçi harfni katta harfga aylantiradigan method ni çaqiriş kerak.

U `upper` edimi? `uppercase` mi? `first_uppercase` mi? Balki `capitalize`?

Taniş yordamçi — muharrirning autocompletion imkoniyatini sinab körasiz.

Birinçi parametr `first_name` ni yozib, nuqta (`.`) qöyasiz. Keyin completion takliflarini köriş uçun `Ctrl+Space` ni bosasiz.

Ammo bu safar foydali taklif çiqmaydi:

<img src="/img/python-types/image01.png">

### Tip qöşiş { #add-types }

Oldingi kodning bitta qatorini özgartiramiz.

Faqat funksiya parametrlarini özgartiring. Bu yozuvni:

```Python
    first_name, last_name
```

quyidagiga almaştiring:

```Python
    first_name: str, last_name: str
```

Şuning özi kifoya.

Mana bular type hint:

{* ../../docs_src/python_types/tutorial002.py hl[1] *}

Bu standart qiymat belgilaydigan quyidagi yozuv bilan bir xil emas:

```Python
    first_name="john", last_name="doe"
```

Ularning vazifasi farq qiladi.

Type hint uçun tenglik (`=`) örniga ikki nuqta (`:`) yoziladi.

Odatda type hint qöşilişi kodning bajarilişini özgartirmaydi.

Endi öşa funksiyani type hint bilan yozayotganingizni tasavvur qiling.

Öşa joyda `Ctrl+Space` tugmalarini bossangiz, bu safar takliflar çiqadi:

<img src="/img/python-types/image02.png">

Röyxatni varaqlab, taniş method ni topasiz:

<img src="/img/python-types/image03.png">

## Yana bir misol { #more-motivation }

Bu funksiyada type hint lar oldindan yozilgan:

{* ../../docs_src/python_types/tutorial003.py hl[1] *}

Muharrir özgaruvçilarning tipini bilgani uçun nafaqat completion taklif qiladi, balki xatolarni ham körsatadi:

<img src="/img/python-types/image04.png">

Endi qanday tuzatiş aniq — `age` qiymatini `str(age)` bilan matnga ötkazing:

{* ../../docs_src/python_types/tutorial004.py hl[2] *}

## Tiplarni e’lon qiliş { #declaring-types }

Type hint köpinça funksiya parametrlarida yoziladi. Hozir şuni kördik.

**FastAPI** bilan işlaganda ham uni asosan şu joyda işlatamiz.

### Sodda tiplar { #simple-types }

Faqat `str` emas, standart Python tiplarining istalganini körsatiş mumkin.

Masalan:

* `int`
* `float`
* `bool`
* `bytes`

{* ../../docs_src/python_types/tutorial005.py hl[1] *}

### `typing` moduli { #typing-module }

Ayrim hollarda standart kutubxonadagi `typing` modulidan import kerak böladi. Masalan, qiymat istalgan tipda böla olişini bildiriş uçun `typing` dan `Any` ni oling:

```python
from typing import Any


def some_function(data: Any):
    print(data)
```

### Generic tiplar { #generic-types }

Ayrim tiplar öz içidagi qiymat tipini körsatiş uçun kvadrat qavsda *type parameter* qabul qiladi. Masalan, matnlardan iborat röyxat `list[str]` deb yoziladi.

Type parameter qabul qiladigan bunday tiplar **generic type** yoki **generics** deb ataladi.

Python ning quyidagi tayyor tiplarini kvadrat qavs içida boşqa tip berib generic sifatida işlatiş mumkin:

* `list`
* `tuple`
* `set`
* `dict`

#### `list` { #list }

Masalan, elementlari `str` bölgan `list` e’lon qilaylik.

Özgaruvçi nomidan keyin avvalgidek ikki nuqta (`:`) qöying.

Tip sifatida `list` yozing.

Röyxat içidagi element tipini kvadrat qavs içida belgilang:

{* ../../docs_src/python_types/tutorial006.py hl[1] *}

/// note | Eslatma

Kvadrat qavs içidagi tiplar *type parameter* deyiladi.

Bu misolda `str` — `list` ga berilgan type parameter.

///

Demak, `items` — `list`, uning har bir elementi esa `str`.

Şunda röyxat elementlari bilan işlayotganingizda ham muharrir yordam bera oladi:

<img src="/img/python-types/image05.png">

Tip körsatilmasa, bunga erişiş juda qiyin.

`item` — `items` röyxatining bitta elementi.

Muharrir uning tipi `str` ekanini biladi va mos taklif beradi.

#### `tuple` va `set` { #tuple-and-set }

`tuple` va `set` tiplarini ham xuddi şunday belgilaysiz:

{* ../../docs_src/python_types/tutorial007.py hl[1] *}

Bu quyidagini bildiradi:

* `items_t` — uç elementli `tuple`. Birinçi element `int`, ikkinçisi ham `int`, uçinçisi `str`.
* `items_s` — har bir elementi `bytes` tipida bölgan `set`.

#### `dict` { #dict }

`dict` uçun vergul bilan ajratilgan ikkita type parameter yoziladi.

Birinçisi `dict` kalitlarining tipini bildiradi.

Ikkinçisi `dict` qiymatlarining tipini bildiradi:

{* ../../docs_src/python_types/tutorial008.py hl[1] *}

Bu quyidagini anglatadi:

* `prices` — `dict`:
    * Kalitlarining tipi `str` (masalan, mahsulot nomi).
    * Qiymatlarining tipi `float` (masalan, mahsulot narxi).

#### Union { #union }

Özgaruvçi **bir neçta tipdan** istalganiga mos kelişi mumkin. Masalan, `int` yoki `str`.

Buni ifodalaş uçun tiplar orasiga <dfn title="bitwise or operator deb ham ataladi, lekin bu yerda u boşqa ma’noda">tik çiziq (`|`)</dfn> qöying.

Bunday tip *union* deyiladi. Qiymat körsatilgan tiplar birlaşmasidan biriga mansub böla oladi.

```Python hl_lines="1"
{!> ../../docs_src/python_types/tutorial008b.py!}
```

Bu misolda `item` qiymati `int` yoki `str` böla oladi.

#### Qiymat `None` bölişi ham mumkin { #possibly-none }

Qiymat `str` kabi biror tipda yoki `None` bölişi mumkinligini körsata olasiz.

//// tab | Python

```Python hl_lines="1"
{!> ../../docs_src/python_types/tutorial009.py!}
```

////

`str` örniga `str | None` yozilsa, muharrir qiymatni doimo matn deb qabul qilgan joyingizdagi xatoni topişga yordam beradi. Çunki qiymat `None` ham bölişi mumkin.

### Class ni tip sifatida işlatiş { #classes-as-types }

Özgaruvçi tipi sifatida class ni ham körsatsa böladi.

Masalan, ismni saqlaydigan `Person` class bor:

{* ../../docs_src/python_types/tutorial010.py hl[1:3] *}

Özgaruvçining tipini `Person` deb belgilay olasiz:

{* ../../docs_src/python_types/tutorial010.py hl[6] *}

Muharrir bu yerda ham yordam beradi:

<img src="/img/python-types/image06.png">

Bu “`one_person` — `Person` class asosida yaratilgan **instance**” degani.

`one_person` — `Person` nomli **class** ning özi degani emas.

## Pydantic modellari { #pydantic-models }

[Pydantic](https://pydantic.dev/docs/) — Python da ma’lumotni tekşiriş (validation) uçun kutubxona.

Ma’lumot tuzilişini atributlari bor class orqali belgilaysiz.

Har bir atributning tipi bor.

Keyin qiymatlar berib instance yaratasiz. Pydantic ularni tekşiradi, kerak bölganini mos tipga ötkazadi va barça ma’lumot jamlangan obyekt qaytaradi.

Muharrir natijadagi obyekt bilan işlaganda ham yordam beradi.

Pydantic rasmiy hujjatlaridan misol:

{* ../../docs_src/python_types/tutorial011.py *}

/// note | Eslatma

Batafsil [Pydantic hujjatlarida](https://pydantic.dev/docs/) öqing.

///

**FastAPI** ma’lumotlar bilan işlaşda Pydantic ga tayanadi.

Buni [FastAPI bilan işlaş qöllanmasi](tutorial/index.md) dagi amaliy misollarda körasiz.

## Type hint bilan metadata beriş { #type-hints-with-metadata-annotations }

Python da `Annotated` yordamida type hint ga **qöşimça <dfn title="Ma’lumot haqidagi ma’lumot, bu yerda tipga oid ma’lumot, masalan tavsif">metadata</dfn>** qöşiş mumkin.

`Annotated` ni `typing` dan import qiling.

{* ../../docs_src/python_types/tutorial013.py hl[1,4] *}

Python ning özi bu `Annotated` bilan qöşimça amal bajarmaydi. Muharrir va boşqa vositalar uçun tip hali ham `str`.

Lekin `Annotated` içida **FastAPI** ga ilova qanday işlaşi kerakligi haqida metadata bera olasiz.

Esda tuting: `Annotated` ga beriladigan **birinçi *type parameter*** — **asl tip**. Qolganlari vositalar uçun metadata.

Hozirça `Annotated` borligini va u standart Python imkoniyati ekanini biliş kifoya. 😎

Keyinroq u qançalik **köp imkoniyat** berişini körasiz.

/// tip | Maslahat

**Standart Python** yozganingiz uçun muharrirda va kodni tahlil qiliş hamda refactoring vositalarida **töliq yordam** olasiz. ✨

Kodingiz boşqa köplab Python vositalari va kutubxonalari bilan ham mos böladi. 🚀

///

## **FastAPI** da type hint { #type-hints-in-fastapi }

**FastAPI** type hint lardan bir neçta maqsadda foydalanadi.

**FastAPI** da parametr tiplarini körsatganingizda:

* **Muharrir yordami**.
* **Tip tekşiruvi** imkoniga ega bölasiz.

**FastAPI** ayni e’lonlarning özidan yana quyidagi vazifalarda foydalanadi:

* **Talablarni belgilaş** — request dagi path parameter, query parameter, header, body, dependency va boşqalar uçun.
* **Qiymatlarni ötkaziş** — request ma’lumotini kerakli tipga keltiriş.
* **Har bir request ma’lumotini tekşiriş**:
    * Yaroqsiz qiymat uçun clientga **avtomatik xato xabari** qaytariş.
* OpenAPI yordamida API ni **hujjatlaştiriş**:
    * Şu ma’lumot asosida avtomatik interaktiv hujjatlar interfeysi yaratiladi.

Hozirça mavhum tuyulsa, xavotir olmang. [FastAPI bilan işlaş qöllanmasida](tutorial/index.md) bularni amalda körib çiqamiz.

Muhimi, standart Python tiplarini bir joyda körsatasiz. Qöşimça class va decorator lar yozmasdan, işning katta qismini **FastAPI** ga topşira olasiz.

/// note | Eslatma

Qöllanmani öqib bölgaç, tiplar haqida köproq bilmoqçi bölsangiz, [`mypy` ning qisqa eslatmasi](https://mypy.readthedocs.io/en/latest/cheat_sheet_py3.html) yaxşi manba.

///
