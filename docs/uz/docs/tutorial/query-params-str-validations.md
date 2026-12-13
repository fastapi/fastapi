# Query parameter va matn qiymatlarini tekşiriş { #query-parameters-and-string-validations }

**FastAPI** da parametr haqida qöşimça ma’lumot beriş va uning qiymati qaysi talablarga javob berişini belgilaş mumkin.

Quyidagi ilovani misol qilib olaylik:

{* ../../docs_src/query_params_str_validations/tutorial001.py hl[7] *}

`q` query parameter ining tipi `str | None`. Demak, uning Python dagi qiymati `str` yoki `None` bölişi mumkin. Standart qiymati ham `None` deb berilgani uçun FastAPI uni ixtiyoriy deb biladi.

/// note | Eslatma

Aynan `= None` standart qiymati tufayli `q` ni yubormaslik mumkin.

`str | None` esa muharrirga aniqroq yordam beriş va xatolarni topiş imkonini beradi.

///

## Qöşimça tekşiruv { #additional-validation }

`q` ixtiyoriy bölib qoladi. Lekin qiymat berilsa, **uzunligi 50 ta belgidan oşmasligi** kerak.

### `Query` va `Annotated` ni import qiliş { #import-query-and-annotated }

Avval quyidagilarni import qiling:

* `fastapi` dan `Query`
* `typing` dan `Annotated`

{* ../../docs_src/query_params_str_validations/tutorial002.py hl[1,3] *}

/// note | Eslatma

FastAPI 0.95.0 versiyasidan boşlab `Annotated` ni qöllab-quvvatlaydi va undan foydalanişni tavsiya qiladi.

Undan oldingi versiyalarda `Annotated` ni işlatmoqçi bölsangiz, xato çiqadi.

`Annotated` dan foydalanişdan oldin [FastAPI ni kamida 0.95.1 versiyasiga yangilang](../deployment/versions.md#upgrading-the-fastapi-versions).

///

## `q` parametrining tipida `Annotated` dan foydalaniş { #use-annotated-in-the-type-for-the-q-parameter }

[Python tiplari bilan tanişuv](../python-types.md#type-hints-with-metadata-annotations) bobida `Annotated` yordamida parametrga metadata qöşiş mumkinligini körgan edik.

Endi uni FastAPI bilan sinab köraylik. 🚀

Avvalgi type annotation quyidagiça edi:

```Python
q: str | None = None
```

Uni `Annotated` içiga olamiz:

```Python
q: Annotated[str | None] = None
```

Ikkala yozuv ham bir xil ma’noni bildiradi: `q` qiymati `str` yoki `None` bölişi mumkin, standart qiymati esa `None`.

Endi qoida qöşamiz. 🎉

## `q` parametridagi `Annotated` ga `Query` qöşiş { #add-query-to-annotated-in-the-q-parameter }

`Annotated` ga qöşimça ma’lumot, jumladan, tekşiruv qoidalarini beriş mumkin. Uning içiga `Query` ni joylaştirib, `max_length` parametrini `50` qilib belgilang:

{* ../../docs_src/query_params_str_validations/tutorial002.py hl[9] *}

Standart qiymat hali ham `None`, demak parametr ixtiyoriyligiça qoladi.

Endi `Annotated` içidagi `Query(max_length=50)` orqali FastAPI ga bu qiymat uçun **qöşimça tekşiruv** berdik: matn köpi bilan 50 ta belgidan iborat bölişi mumkin. 😎

/// tip | Maslahat

Bu **query parameter** bölgani uçun `Query()` ni işlatdik. Keyinroq `Path()`, `Body()`, `Header()` va `Cookie()` bilan ham tanişamiz. Ular ham `Query()` dagi kabi argumentlarni qabul qiladi.

///

Endi FastAPI quyidagilarni bajaradi:

* Qiymat uzunligi 50 ta belgidan oşmasligini **tekşiradi**.
* Qiymat talabga mos kelmasa, clientga **tuşunarli xato xabari** qaytaradi.
* Parametrni OpenAPI schema da tegişli *path operation* tavsifiga **kiritadi**. U **avtomatik hujjatlar interfeysida** ham körinadi.

## Avvalgi usul: `Query` ni standart qiymat sifatida beriş { #alternative-old-query-as-the-default-value }

FastAPI ning eski versiyalarida (<dfn title="2023-yil martidan oldin">0.95.0</dfn> dan avval) `Query` parametrning standart qiymati sifatida berilar edi. Mavjud loyihalarda bu yozuvni uçratişingiz mumkin, şuning uçun uni ham körib çiqamiz.

/// tip | Maslahat

Yangi kodda va imkon bor joyda yuqorida körsatilgan `Annotated` usulidan foydalaning. Uning quyida tuşuntirilgan bir neçta afzalligi bor. 🍰

///

Funksiya parametrining standart qiymati sifatida `Query()` ni berib, `max_length` ni 50 ga çegaralaş quyidagiça yoziladi:

{* ../../docs_src/query_params_str_validations/tutorial002_non_an.py hl[7] *}

`Annotated` siz yozganda funksiyadagi `None` örnini `Query()` egallaydi. Endi FastAPI işlatadigan standart qiymatni `Query(default=None)` orqali beramiz.

Demak, quyidagi yozuv:

```Python
q: str | None = Query(default=None)
```

standart qiymati `None` bölgan ixtiyoriy parametrni belgilaydi. Şu jihatdan u mana bu bilan bir xil:


```Python
q: str | None = None
```

`Query` qatnaşgan yozuv esa parametrning aynan query parameter ekanini ham aniq bildiradi.

`Query` ga boşqa parametrlarni ham berişimiz mumkin. Masalan, matn uzunligini çegaralaydigan `max_length`:

```Python
q: str | None = Query(default=None, max_length=50)
```

Şunda FastAPI ma’lumotni tekşiradi, nomos qiymat uçun tuşunarli xato qaytaradi va OpenAPI schema da şu *path operation* parametrini tavsiflaydi.

### `Query` ni standart qiymatda yoki `Annotated` içida işlatiş { #query-as-the-default-value-or-in-annotated }

`Query` ni `Annotated` içida işlatsangiz, `Query` ga `default` argumentini berib bölmaydi.

Standart qiymatni funksiyaning özida belgilang. Uni ikki joyda belgilasangiz, qiymatlar bir-biriga zid kelişi mumkin.

Masalan, quyidagi yozuvga ruxsat berilmaydi:

```Python
q: Annotated[str, Query(default="rick")] = "morty"
```

Bu yerda qaysi qiymat standart bölişi noaniq: `"rick"` mi yoki `"morty"` mi?

Tavsiya etilgan yozuv quyidagiça:

```Python
q: Annotated[str, Query()] = "rick"
```

Eski loyihalarda esa mana bunday yozuvni uçratasiz:

```Python
q: str = Query(default="rick")
```

### `Annotated` ning afzalliklari { #advantages-of-annotated }

**`Annotated` dan foydalaniş tavsiya etiladi**. Metadata ni funksiya parametrining standart qiymatidan alohida yozişning **bir neçta afzalligi** bor. 🤓

**Funksiya parametrining standart qiymati** Python odatdagidek işlatadigan **haqiqiy qiymat** bölib qoladi. 😌

Öşa funksiyani FastAPI siz ham **boşqa joyda çaqirsangiz**, u **kutilgandek işlaydi**. Standart qiymati yöq **majburiy** parametrni bermasangiz, **muharrir** xatoni körsatadi. Funksiyani argumentsiz çaqirganingizda **Python** ham xato beradi.

**Eski usulda** funksiyani FastAPI dan **taşqarida** çaqirganda argumentlarni özingiz uzatişni **eslaşingiz** kerak. Aks holda, masalan, kutilgan `str` örniga `QueryInfo` kabi obyekt keladi. Muharrir yoki Python çaqiruvning özidayoq xato bermasligi mumkin. Muammo funksiya içida qiymat bilan amal bajarganda bilinadi.

`Annotated` bir neçta metadata yozuvini saqlay oladi. Şu tufayli bitta funksiyani, masalan, [Typer](https://typer.tiangolo.com/) bilan ham işlata olasiz. 🚀

## Yana tekşiruv qöşiş { #add-more-validations }

Eng qisqa ruxsat etilgan uzunlikni `min_length` orqali ham beriş mumkin:

{* ../../docs_src/query_params_str_validations/tutorial003.py hl[10] *}

## Regular expression qöşiş { #add-regular-expressions }

Parametr qiymati mos kelişi kerak bölgan <dfn title="Regular expression, regex yoki regexp — matnda izlanadigan qolipni ifodalovçi belgilar ketma-ketligi.">regular expression</dfn> ni `pattern` orqali beriş mumkin:

{* ../../docs_src/query_params_str_validations/tutorial004.py hl[11] *}

Bu qolip kelgan qiymatni quyidagiça tekşiradi:

* `^` — moslik satrning boşidan boşlanişi kerak. Oldinda boşqa belgi bölmaydi.
* `fixedquery` — aynan `fixedquery` matni keladi.
* `$` — satr şu yerda tugaydi. `fixedquery` dan keyin ortiqça belgi bölmaydi.

**Regular expression** mavzusi hozirça qiyin tuyulsa, xavotir olmang. Uni özlaştiriş köpçilikka vaqt oladi. Usiz ham juda köp vazifalarni bajara olasiz.

Kerak bölganda esa uni **FastAPI** da qöllaş mumkinligini bilasiz.

## Standart qiymatlar { #default-values }

Standart qiymat sifatida `None` dan boşqa qiymatni ham beriş mumkin.

Deylik, `q` query parameter i uçun `min_length` kamida `3` ta belgini talab qilişi va standart qiymat `"fixedquery"` bölişi kerak:

{* ../../docs_src/query_params_str_validations/tutorial005.py hl[9] *}

/// note | Eslatma

Istalgan tipdagi standart qiymat, jumladan `None`, parametrni ixtiyoriy qiladi.

///

## Majburiy parametrlar { #required-parameters }

Qöşimça tekşiruv yoki metadata kerak bölmasa, `q` ni majburiy qiliş uçun standart qiymat bermang:

```Python
q: str
```

Ixtiyoriy parametr esa bunday yoziladi:

```Python
q: str | None = None
```

Endi parametrni `Query` orqali e’lon qilyapmiz, masalan:

```Python
q: Annotated[str | None, Query(min_length=3)] = None
```

`Query` bilan ham parametrni majburiy qiliş uçun standart qiymatni tuşirib qoldiriş kifoya:

{* ../../docs_src/query_params_str_validations/tutorial006.py hl[9] *}

### Majburiy parametr va `None` { #required-parameters-and-none }

`str | None` Python qiymati sifatida `None` ni qabul qiladi. Lekin query parameter ni yuboriş şartmi degan savolni standart qiymat hal qiladi. Standart qiymat bölmasa, parametr majburiy:

{* ../../docs_src/query_params_str_validations/tutorial006c.py hl[9] *}

Query parameter qiymatlari matn sifatida keladi. URL içida `None` ni anglatadigan maxsus yozuv yöq. `?q=None` va `?q=null` mos ravişda `"None"` va `"null"` matnlarini yuboradi. `?q=` esa böş matn yuboradi, u misolimizdagi `min_length=3` talabiga mos kelmaydi.

Client `q` ni yubormaganda qiymat `None` bölişi uçun standart qiymat sifatida `None` ni bering:

```Python
q: Annotated[str | None, Query(min_length=3)] = None
```

JSON request body da esa `null` qiymatini aniq körsatiş mumkin.

## Query parameter orqali bir neçta qiymat oliş { #query-parameter-list-multiple-values }

Parametrni `Query` bilan aniq e’lon qilganingizda, u qiymatlar röyxatini, ya’ni bir neçta qiymatni qabul qilişini ham körsata olasiz.

Masalan, URL da `q` bir neçta marta kelişi mumkin bölsa, quyidagiça yozing:

{* ../../docs_src/query_params_str_validations/tutorial011.py hl[9] *}

Şunda mana bunday URL yuborilsa:

```
http://localhost:8000/items/?q=foo&q=bar
```

*path operation function* içidagi `q` parametriga `foo` va `bar` qiymatlari Python `list` körinişida keladi.

Şu manzilga javob quyidagiça böladi:

```JSON
{
  "q": [
    "foo",
    "bar"
  ]
}
```

/// tip | Maslahat

Yuqoridagi kabi `list` tipidagi query parameter uçun `Query` ni albatta körsating. Aks holda FastAPI uni request body sifatida talqin qiladi.

///

Interaktiv API hujjatlarida ham bir neçta qiymat kiritiş imkoni paydo böladi:

<img src="/img/tutorial/query-params-str-validations/image02.png">

### Qiymatlar röyxati uçun standart qiymat { #query-parameter-list-multiple-values-with-defaults }

Client qiymat yubormasa, standart röyxatni `list` sifatida berişingiz mumkin:

{* ../../docs_src/query_params_str_validations/tutorial012.py hl[9] *}

Mana bu manzilni oçsangiz:

```
http://localhost:8000/items/
```

`q` standart qiymati `["foo", "bar"]` böladi va quyidagi javobni olasiz:

```JSON
{
  "q": [
    "foo",
    "bar"
  ]
}
```

#### Faqat `list` deb yoziş { #using-just-list }

`list[str]` örniga oddiy `list` ni ham işlatiş mumkin:

{* ../../docs_src/query_params_str_validations/tutorial013.py hl[9] *}

/// note | Eslatma

Bunda FastAPI röyxat elementlarini tekşirmasligini hisobga oling.

Masalan, `list[int]` röyxat elementlarining butun son ekanini tekşiradi va şu talabni hujjatda aks ettiradi. Faqat `list` berilsa, element tipi belgilanmaydi.

///

## Qöşimça metadata beriş { #declare-more-metadata }

Parametr haqida qöşimça ma’lumot ham bera olasiz.

U yaratiladigan OpenAPI tavsifiga kiradi. Uni hujjatlar interfeyslari va taşqi vositalar işlata oladi.

/// note | Eslatma

Turli vositalar OpenAPI imkoniyatlarini turli darajada qöllab-quvvatlaşi mumkin.

Ayrimlari hozirça barça qöşimça ma’lumotlarni körsatmasligi mumkin. Köp hollarda yetişmayotgan imkoniyatlar keyingi versiyalar uçun rejalaştirilgan.

///

Masalan, `title` orqali sarlavha bering:

{* ../../docs_src/query_params_str_validations/tutorial007.py hl[10] *}

`description` orqali esa tavsif yozing:

{* ../../docs_src/query_params_str_validations/tutorial008.py hl[14] *}

## Parametr uçun alias { #alias-parameters }

Deylik, URL da parametrning nomi `item-query` bölişi kerak.

Masalan:

```
http://127.0.0.1:8000/items/?item-query=foobaritems
```

Ammo `item-query` Python özgaruvçisining yaroqli nomi emas.

Uning Python ga mos yaqin körinişi — `item_query`.

Client esa baribir aynan `item-query` deb yuborişi kerak.

Buning uçun `alias` e’lon qiling. FastAPI qiymatni URL dan aynan şu nom bilan qidiradi:

{* ../../docs_src/query_params_str_validations/tutorial009.py hl[9] *}

## Parametrni eskirgan deb belgilaş { #deprecating-parameters }

Deylik, endi biror parametrdan voz keçmoqçisiz.

Uni işlatayotgan client lar borligi uçun vaqtinça saqlaysiz. Hujjatlarda esa <dfn title="Eskirgan, yangi kodda foydalaniş tavsiya etilmaydi">deprecated</dfn> deb körinişini istaysiz.

`Query` ga `deprecated=True` parametrini bering:

{* ../../docs_src/query_params_str_validations/tutorial010.py hl[19] *}

Hujjatlarda u quyidagiça körinadi:

<img src="/img/tutorial/query-params-str-validations/image01.png">

## Parametrni OpenAPI tavsifidan çiqariş { #exclude-parameters-from-openapi }

Query parameter yaratiladigan OpenAPI schema ga (va avtomatik hujjatlarga) kirmasligi uçun `Query` ning `include_in_schema` parametrini `False` qilib belgilang:

{* ../../docs_src/query_params_str_validations/tutorial014.py hl[10] *}

## Öz tekşiruv qoidasini yoziş { #custom-validation }

Ba’zan yuqoridagi parametrlar bilan ifodalab bölmaydigan **maxsus tekşiruv** kerak böladi.

Bunday holatda odatiy tekşiruvdan keyin (masalan, qiymat `str` ekanligi tekşirilgaç) bajariladigan **validator funksiya** yozing.

Uni `Annotated` içiga [Pydantic ning `AfterValidator` vositasi](https://pydantic.dev/docs/validation/latest/concepts/validators/#field-after-validator) yordamida qöşing.

/// tip | Maslahat

Pydantic tarkibida [`BeforeValidator`](https://pydantic.dev/docs/validation/latest/concepts/validators/#field-before-validator) va boşqa validator lar ham bor. 🤓

///

Masalan, quyidagi validator element ID sini tekşiradi. <abbr title="International Standard Book Number">ISBN</abbr> kitob raqami `isbn-` bilan, <abbr title="Internet Movie Database — filmlar haqida ma’lumot beradigan sayt">IMDB</abbr> film manzilidagi ID esa `imdb-` bilan boşlanişi kerak:

{* ../../docs_src/query_params_str_validations/tutorial015.py hl[5,16:19,24] *}

/// note | Eslatma

Bu imkoniyat Pydantic 2 va undan keyingi versiyalarda mavjud. 😎

///

/// tip | Maslahat

Qiymatni tekşiriş uçun baza yoki boşqa API kabi **taşqi tizimga** murojaat qiliş kerak bölsa, **FastAPI dependency** laridan foydalaning. Ular bilan keyinroq tanişasiz.

Bu validator lar faqat **request ning özida berilgan ma’lumot** asosida bajarsa böladigan tekşiruvlar uçun möljallangan.

///

### Kod qanday işlaydi? { #understand-that-code }

Bu yerda asosiysi — **`Annotated` içida funksiyani `AfterValidator` ga beriş**. Xohlasangiz, qolgan tafsilotlarni ötkazib yuboring. 🤸

---

Aynan şu misolga qiziqsangiz, quyida yana bir neçta tafsilot bor.

#### Matnda `value.startswith()` ni işlatiş { #string-with-value-startswith }

`value.startswith()` ga tuple beriş mumkinligini payqadingizmi? Method satrning şu tuple dagi qiymatlardan birortasi bilan boşlanişini tekşiradi:

{* ../../docs_src/query_params_str_validations/tutorial015.py ln[16:19] hl[17] *}

#### Tasodifiy element { #a-random-item }

`data.items()` luğatdagi har bir kalit va qiymat juftligini tuple sifatida beradigan <dfn title="list yoki set kabi for siklida aylanib çiqiş mumkin bölgan obyekt">iterable</dfn> qaytaradi.

`list(data.items())` yordamida uni `list` ga aylantiramiz.

Söng `random.choice()` röyxatdan **tasodifiy element** tanlaydi. Natija `(id, name)` juftligi, masalan, `("imdb-tt0371724", "The Hitchhiker's Guide to the Galaxy")` böladi.

Tuple dagi **ikkala qiymatni** `id` va `name` özgaruvçilariga yozamiz.

Şunda foydalanuvçi element ID sini yubormasa ham, tasodifiy tavsiya oladi.

Bularning barçasini **bitta sodda qator** bajaradi. 🤯 Python ning qulayligi ham şunda! 🐍

{* ../../docs_src/query_params_str_validations/tutorial015.py ln[22:30] hl[29] *}

## Xulosa { #recap }

Parametrlar uçun qöşimça tekşiruv qoidalari va metadata e’lon qilişingiz mumkin.

Umumiy sozlamalar va metadata:

* `alias`
* `title`
* `description`
* `deprecated`

Matnga xos tekşiruvlar:

* `min_length`
* `max_length`
* `pattern`

Maxsus tekşiruvlar uçun `AfterValidator` dan foydalaning.

Bu misollarda `str` tipidagi qiymatlarga qoidalarni qanday qöllaşni körib çiqdingiz.

Keyingi boblarda sonlar kabi boşqa tiplarni tekşirişni örganasiz.
