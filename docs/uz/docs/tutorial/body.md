# Request body { #request-body }

Client (masalan, brauzer) API ga ma’lumot yuborişi kerak bölsa, uni **request body** orqali yuboradi.

**Request body** — client API ga yuboradigan ma’lumot. **Response body** esa API clientga qaytaradigan ma’lumot.

API deyarli har doim **response body** qaytaradi. Client esa har bir request bilan **request body** yuborişi şart emas. Ba’zan path va bir neçta query parameter yetarli böladi.

**Request body** qanday tuzilişini [Pydantic](https://pydantic.dev/docs/) modellari yordamida belgilaysiz. Şunda Pydantic imkoniyatlaridan ham foydalana olasiz.

/// note | Eslatma

Ma’lumot yuboriş uçun odatda `POST` işlatiladi. `PUT`, `DELETE` yoki `PATCH` ham mos keladi.

HTTP spetsifikatsiyasi `GET` bilan yuborilgan body qanday talqin qilinişini belgilamaydi. FastAPI buni ayrim juda murakkab holatlar uçun qöllab-quvvatlaydi.

Bu usul tavsiya etilmagani uçun Swagger UI `GET` hujjatlarida body haqidagi ma’lumotni körsatmaydi. Oradagi proxy ham bunday request bilan işlamasligi mumkin.

///

## Pydantic paketidan `BaseModel` import qiliş { #import-pydantics-basemodel }

Avval `pydantic` paketidan `BaseModel` ni import qiling:

{* ../../docs_src/body/tutorial001.py hl[2] *}

## Ma’lumot modelini yaratiş { #create-your-data-model }

Modelingizni `BaseModel` dan meros oladigan class sifatida e’lon qiling.

Barça atributlarning tipini standart Python tiplari bilan körsating:

{* ../../docs_src/body/tutorial001.py hl[5:9] *}


Query parameter kabi, model atributining ham standart qiymati bölsa, uni yuboriş ixtiyoriy. Standart qiymat berilmasa, atribut majburiy. Qiymat berilmaganda atribut böş qolişi uçun standart qiymat sifatida `None` ni tanlang.

Yuqoridagi modelga quyidagi JSON `object` (Python tilida `dict`) mos keladi:

```JSON
{
    "name": "Foo",
    "description": "An optional description",
    "price": 45.2,
    "tax": 3.5
}
```

`description` va `tax` ixtiyoriy, ikkalasining standart qiymati ham `None`. Şuning uçun mana bu JSON `object` ham modelga mos keladi:

```JSON
{
    "name": "Foo",
    "price": 45.2
}
```

## Modelni parametr sifatida e’lon qiliş { #declare-it-as-a-parameter }

Modelni *path operation* da işlatadigan bölsangiz, funksiyaga path parameter va query parameter kabi parametr qöşing:

{* ../../docs_src/body/tutorial001.py hl[16] *}

Parametr tipi sifatida özingiz yaratgan `Item` modelini körsating.

## Natija { #results }

Şu birgina Python tip e’loni asosida **FastAPI** quyidagi işlarni bajaradi:

* Request body tarkibini JSON sifatida öqiydi.
* Kerak bölsa, qiymatlarni tegişli tipga ötkazadi.
* Ma’lumotni tekşiradi (validation).
    * Xato bölsa, aynan qaysi joydagi qaysi qiymat talabga mos kelmaganini körsatadi.
* Qabul qilingan ma’lumotni funksiyaga `item` parametri orqali uzatadi.
    * `item` tipi `Item` deb körsatilgani uçun muharrir model atributlari va ularning tiplarini taniydi, kod yozayotganda variantlarni taklif qiladi.
* Model uçun [JSON Schema](https://json-schema.org) yaratadi. Loyihangizga mos kelsa, undan boşqa joyda ham foydalanişingiz mumkin.
* Har bir model uçun yaratilgan schema umumiy OpenAPI schema tarkibiga kiradi. Avtomatik hujjatlarning <abbr title="User Interfaces">UI</abbr> qismi ulardan foydalanadi.

## Avtomatik hujjatlar { #automatic-docs }

Modellaringiz uçun yaratilgan JSON Schema OpenAPI schema tarkibiga kiradi va interaktiv API hujjatlarida körinadi:

<img src="/img/tutorial/body/image01.png">

Hujjatlarda har bir *path operation* uçun unga tegişli model ham körsatiladi:

<img src="/img/tutorial/body/image02.png">

## Kod muharriridagi yordam { #editor-support }

Funksiya tanasida muharrir type hint va completion taklif qiladi. Pydantic modeli örniga oddiy `dict` qabul qilsangiz, muharrir uning maydonlarini bunday aniqlay olmaydi:

<img src="/img/tutorial/body/image03.png">

Qiymat tipi uçun yaroqsiz amal yozsangiz, muharrir xatoni ham körsatadi:

<img src="/img/tutorial/body/image04.png">

Bu ataylab şunday loyihalaştirilgan. Butun framework asosida şu ğoya yotadi.

Hali kod yozilmasidan oldin, loyihalaş bosqiçidayoq bu yondaşuv turli muharrirlarda sinab körilgan.

Buning uçun hatto Pydantic içida ham ayrim özgarişlar qilingan.

Yuqoridagi suratlar [Visual Studio Code](https://code.visualstudio.com) muharriridan olingan.

[PyCharm](https://www.jetbrains.com/pycharm/) va Python uçun möljallangan aksariyat boşqa muharrirlarda ham şunday yordam bor:

<img src="/img/tutorial/body/image05.png">

/// tip | Maslahat

[PyCharm](https://www.jetbrains.com/pycharm/) işlatadigan bölsangiz, [Pydantic PyCharm Plugin](https://github.com/koxudaxi/pydantic-pycharm-plugin/) dan foydalanişingiz mumkin.

U Pydantic modellari bilan işlaşda quyidagi imkoniyatlarni yaxşilaydi:

* kodni avtomatik töldiriş (auto-completion)
* tiplarni tekşiriş (type checks)
* refactoring
* kod böylab qidiriş
* kodni tahlil qiliş (inspections)

///

## Modeldan foydalaniş { #use-the-model }

Funksiya içida model obyektining istalgan atributiga bevosita murojaat qilişingiz mumkin:

{* ../../docs_src/body/tutorial002.py *}

## Request body va path parameter { #request-body-path-parameters }

Bitta funksiyada ham path parameter, ham request body e’lon qilişingiz mumkin.

**FastAPI** path içidagi nom bilan mos kelgan parametr qiymatini **path içidan**, Pydantic modeli bilan belgilangan parametr qiymatini esa **request body içidan** oladi.

{* ../../docs_src/body/tutorial003.py hl[15:16] *}


## Request body, path parameter va query parameter { #request-body-path-query-parameters }

**Body**, **path** va **query** parametrlarini bitta funksiyada birga e’lon qilişingiz mumkin.

**FastAPI** ularning har birini ajratadi va qiymatini tegişli joydan oladi.

{* ../../docs_src/body/tutorial004.py hl[16] *}

Bu misolda funksiya parametrlari quyidagiça talqin qilinadi:

* Nomi **path** içida ham körsatilgan parametr — path parameter.
* `int`, `float`, `str` yoki `bool` kabi **sodda tip** bilan e’lon qilingan qolgan parametr — **query parameter**.
* **Pydantic modeli** bilan e’lon qilingan parametr — **request body**.

/// note | Eslatma

FastAPI `q` majburiy emasligini `= None` standart qiymatidan biladi.

Bu yerda `str | None` qiymat qaysi tiplardan bölişi mumkinligini bildiradi. Parametrni yubormaslik mumkinligini esa `= None` belgilaydi.

Type annotation qöşilsa, muharrir aniqroq takliflar beradi va xatolarni topişga yordam beradi.

///

## Pydantic modelisiz işlaş { #without-pydantic }

Pydantic modelidan foydalanmasangiz ham, **Body** parametrlarini işlatişingiz mumkin. [Body — bir neçta parametr va body içidagi sodda qiymatlar](body-multiple-params.md#singular-values-in-body) bölimiga qarang.
