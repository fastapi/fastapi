# Request body da içma-iç modellar { #body-nested-models }

Pydantic yordamida **FastAPI** da modellarni istalgan çuqurlikda içma-iç joylaştiriş, tekşiriş, hujjatlaştiriş va işlatiş mumkin.

## Röyxat körinişidagi maydonlar { #list-fields }

Atributga murakkab tip ham beriş mumkin. Masalan, Python tilidagi `list`:

{* ../../docs_src/body_nested_models/tutorial001.py hl[12] *}

Endi `tags` röyxat böladi, lekin röyxat elementlarining tipi hali belgilanmagan.

## Element tipi körsatilgan röyxat { #list-fields-with-type-parameter }

Python da röyxat elementlarining tipi *type parameter* orqali körsatiladi:

### `list` uçun type parameter beriş { #declare-a-list-with-a-type-parameter }

`list`, `dict` va `tuple` kabi tiplarning içki tiplari bölişi mumkin.
Ularni *type parameter* sifatida kvadrat qavslar orasida yozing: `[` va `]`.

```Python
my_list: list[str]
```

Bu tip e’lon qilişning standart Python sintaksisi.

Içki tipli model atributlariga ham xuddi şu yozuvni qöllang.

Misolimizda `tags` faqat matnlardan iborat röyxat bölişini quyidagiça belgilaymiz:

{* ../../docs_src/body_nested_models/tutorial002.py hl[12] *}

## `set` tipi { #set-types }

Odatda bir xil tag ikki marta kelişi kerak emas. Demak, har bir matn noyob bölişi kerak.

Python da qiymatlari takrorlanmaydigan töplam uçun maxsus `set` tipi bor.

`tags` ni matnlar töplami sifatida e’lon qilaylik:

{* ../../docs_src/body_nested_models/tutorial003.py hl[12] *}

Request da qiymatlar takrorlansa ham, ular takrorlanmaydigan elementlar töplamiga aylanadi.

Natijani qaytarganingizda ham manbadagi takrorlar çiqiş ma’lumotida körinmaydi.

Tip tavsifi va hujjatlar ham şunga mos böladi.

## Içma-iç modellar { #nested-models }

Pydantic modelidagi har bir atributning tipi bor.

Bu tipning özi ham boşqa Pydantic modeli böla oladi.

Şu tariqa JSON obyektlarining atribut nomlari, tiplari va tekşiriş qoidalarini aniq körsatişingiz mumkin.

Obyektlar bir-birining içida istalgança çuqur joylaşi mumkin.

### Içki model yaratiş { #define-a-submodel }

Masalan, `Image` modelini yarataylik:

{* ../../docs_src/body_nested_models/tutorial004.py hl[7:9] *}

### Içki modelni atribut tipi sifatida işlatiş { #use-the-submodel-as-a-type }

Uni boşqa modeldagi atribut tipi qilib körsatamiz:

{* ../../docs_src/body_nested_models/tutorial004.py hl[18] *}

Endi **FastAPI** kutadigan body taxminan şunday:

```JSON
{
    "name": "Foo",
    "description": "The pretender",
    "price": 42.0,
    "tax": 3.2,
    "tags": ["rock", "metal", "bar"],
    "image": {
        "url": "http://example.com/baz.jpg",
        "name": "The Foo live"
    }
}
```

Şu e’lonning özi bilan **FastAPI** quyidagilarni ta’minlaydi:

* Hatto içki model uçun ham muharrir yordami (completion va boşqalar)
* Ma’lumot tipini ögiriş
* Ma’lumotni tekşiriş
* Avtomatik hujjatlar

## Maxsus tiplar va validation { #special-types-and-validation }

`str`, `int`, `float` kabi odatiy sodda tiplar bilan birga `str` dan meros oladigan murakkabroq tiplardan foydalanişingiz mumkin.

Töliq röyxat [Pydantic tiplari haqidagi hujjatlarda](https://pydantic.dev/docs/validation/latest/concepts/types/) berilgan. Keyingi bobda yana bir neçta misolni körib çiqamiz.

Masalan, `Image` modelida `url` maydoni bor. Uning tipini `str` örniga Pydantic ning `HttpUrl` tipi qilib beriş mumkin:

{* ../../docs_src/body_nested_models/tutorial005.py hl[2,8] *}

Matnning haqiqiy URL ekanligi tekşiriladi va JSON Schema / OpenAPI hujjatlarida ham uning URL ekani körsatiladi.

## Içki modellar röyxatidan iborat atributlar { #attributes-with-lists-of-submodels }

Pydantic modelidan `list`, `set` va boşqa töplamlarning element tipi sifatida ham foydalaning:

{* ../../docs_src/body_nested_models/tutorial006.py hl[18] *}

Şunda quyidagi körinişdagi JSON body qabul qilinadi, ögiriladi, tekşiriladi va hujjatlaştiriladi:

```JSON hl_lines="11"
{
    "name": "Foo",
    "description": "The pretender",
    "price": 42.0,
    "tax": 3.2,
    "tags": [
        "rock",
        "metal",
        "bar"
    ],
    "images": [
        {
            "url": "http://example.com/baz.jpg",
            "name": "The Foo live"
        },
        {
            "url": "http://example.com/dave.jpg",
            "name": "The Baz"
        }
    ]
}
```

/// note | Eslatma

Endi `images` kalitiga rasm obyektlari röyxati mos kelişiga e’tibor bering.

///

## Bir neça darajali içki modellar { #deeply-nested-models }

Modellarni istalgan çuqurlikda joylaştira olasiz:

{* ../../docs_src/body_nested_models/tutorial007.py hl[7,12,18,21,25] *}

/// note | Eslatma

`Offer` içida `Item` modellari röyxati bor, har bir `Item` esa ixtiyoriy `Image` modellari röyxatini saqlaşi mumkin.

///

## Faqat röyxatdan iborat body { #bodies-of-pure-lists }

JSON body ning eng yuqori darajasida JSON `array` (Python da `list`) kelsa, parametr tipini Pydantic modelidagidek bevosita funksiyada e’lon qila olasiz:

```Python
images: list[Image]
```

Funksiyadagi yozuv:

{* ../../docs_src/body_nested_models/tutorial008.py hl[13] *}

## Muharrir yordami { #editor-support-everywhere }

Muharrir barça darajalarda sizga yordam beradi.

Hatto röyxat içidagi elementlar uçun ham:

<img src="/img/tutorial/body-nested-models/image01.png">

Pydantic modeli örniga bevosita `dict` bilan işlasangiz, muharrir bu darajada yordam bera olmaydi.

Kelgan luğatlarni qölda ögiriş şart emas: ular avtomatik modelga aylanadi, qaytarilgan qiymat esa avtomatik JSON ga ötkaziladi.

## Ixtiyoriy kalitli `dict` dan iborat body { #bodies-of-arbitrary-dicts }

Body ni bir tipdagi kalitlar va boşqa tipdagi qiymatlarga ega `dict` sifatida e’lon qiliş ham mumkin.

Bunda, Pydantic modeli bilan işlagandan farqli ravişda, maydon yoki atribut nomlarini oldindan biliş talab qilinmaydi.

Masalan, client qanday nomdagi kalitlar yuborişini hali bilmasangiz, bu usul qöl keladi.

---

Yana bir misol — kalit tipi matndan boşqa, masalan, `int` bölişi kerak bölganda.

Endi şu holatni körib çiqamiz.

Quyidagi funksiya kalitlari `int`, qiymatlari esa `float` bölgan har qanday `dict` ni qabul qiladi:

{* ../../docs_src/body_nested_models/tutorial009.py hl[7] *}

/// tip | Maslahat

JSON faqat `str` tipidagi kalitlarni qöllaydi.

Pydantic esa tiplarni avtomatik ögira oladi.

API client kalitni faqat matn sifatida yubora oladi. Biroq matnda butun son yozilgan bölsa, Pydantic uni songa aylantirib tekşiradi.

Funksiya `weights` orqali oladigan `dict` ning kalitlari haqiqatan `int`, qiymatlari esa `float` böladi.

///

## Xulosa { #recap }

**FastAPI** da Pydantic modellarining moslaşuvçanligidan foydalanib, kodni sodda va qisqa saqlab qolişingiz mumkin.

Şu bilan birga quyidagi imkoniyatlar saqlanadi:

* Muharrir yordami (hamma joyda completion)
* Ma’lumotni ögiriş (parsing / serialization)
* Ma’lumotni tekşiriş
* Schema tavsifi
* Avtomatik hujjatlar
