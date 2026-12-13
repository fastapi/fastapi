# Response model va return type { #response-model-return-type }

Response uçun qaysi tip işlatilişini *path operation function* ning **return type** qismida körsatişingiz mumkin.

Funksiya **parametrlarida** kiriş ma’lumotlari uçun qanday **type annotation** yozsangiz, bu yerda ham şunday yozasiz. Pydantic modellari, röyxatlar, luğatlar, butun son va mantiqiy qiymat kabi sodda tiplarni körsatiş mumkin.

{* ../../docs_src/response_model/tutorial001_01.py hl[16,21] *}

FastAPI return type asosida quyidagi işlarni bajaradi:

* Funksiya qaytargan ma’lumotni **tekşiradi**.
    * Ma’lumot talabga mos kelmasa (masalan, maydon yetişmasa), demak, *ilovangiz* kutilgan qiymatni qaytarmadi. FastAPI clientga xato ma’lumot yuboriş örniga server xatosini qaytaradi. Şu tariqa siz ham, client ham muvaffaqiyatli response kutilgan tuzilişda bölişiga işona olasiz.
* OpenAPI dagi *path operation* tavsifiga response uçun **JSON Schema** qöşadi.
    * **Avtomatik hujjatlar** şu schema dan foydalanadi.
    * Client kodini avtomatik yaratadigan vositalar ham undan foydalanadi.
* Qaytgan ma’lumotni Pydantic yordamida JSON ga **serialize** qiladi. Bu iş **Rust** kodida bajarilgani uçun **ança tez** keçadi.

Eng muhimi:

* FastAPI **faqat return type da körsatilgan ma’lumotni** qoldirib, qolganini çiqişdan olib taşlaydi.
    * Bu ayniqsa **xavfsizlik** uçun muhim. Quyida sababini körib çiqamiz.

## `response_model` parametri { #response-model-parameter }

Ba’zan funksiya qaytaradigan obyektning tipi response uçun e’lon qilmoqçi bölgan tipingizdan farq qiladi.

Masalan, funksiya **luğat** yoki ma’lumotlar bazasi obyektini qaytarişi, siz esa **response ni Pydantic modeli bilan tavsiflaşni** istaşingiz mumkin. Şunda qaytgan luğat yoki obyektni tekşiriş, hujjatlarda tasvirlaş va boşqa vazifalar model asosida bajariladi.

Bunday funksiyaning return type qismiga Pydantic modelini yozsangiz, muharrir va tip tekşiruvçi vositalar asosli xato körsatadi: funksiya, masalan, `dict` qaytaryapti, e’lon qilingan tip esa Pydantic modeli.

Bunda response tipini return type örniga *path operation decorator* dagi `response_model` parametrida körsatiş mumkin.

`response_model` parametrini istalgan *path operation* da işlata olasiz:

* `@app.get()`
* `@app.post()`
* `@app.put()`
* `@app.delete()`
* va boşqalarda.

{* ../../docs_src/response_model/tutorial001.py hl[17,22,24:27] *}

/// note | Eslatma

`response_model` — decorator methodining (`get`, `post` va hokazo) parametri. Request parametrlari va body esa *path operation function* da e’lon qilinadi.

///

`response_model` Pydantic modeli maydoniga beriş mumkin bölgan tipni qabul qiladi. Bu Pydantic modelining özi yoki, masalan, Pydantic modellarining röyxati (`List[Item]`) bölişi mumkin.

FastAPI hujjatlarni yaratiş va ma’lumotni tekşiriş uçun `response_model` dan foydalanadi. Şuningdek, **çiqiş ma’lumotlarini** şu tipga moslab **özgartiradi va saralaydi**.

/// tip | Maslahat

Muharrirda yoki mypy kabi vositada qat’iy tip tekşiruvi yoqilgan bölsa, funksiya return type ini `Any` deb körsatişingiz mumkin.

Bu funksiya turli tipdagi qiymatlarni ataylab qaytarişi mumkinligini muharrirga bildiradi. FastAPI esa `response_model` asosida ma’lumotni tekşiradi, saralaydi va hujjatlarni yaratadi.

///

### `response_model` ustunligi { #response-model-priority }

Return type va `response_model` birga körsatilsa, FastAPI response uçun `response_model` ni tanlaydi.

Şunda funksiya response modeldan boşqa tipni qaytarsa ham, muharrir va mypy uçun haqiqiy tipni körsata olasiz. FastAPI response ni tekşiriş va hujjatlaştirişda `response_model` dan foydalanadi.

Muayyan *path operation* uçun response model yaratişni `response_model=None` bilan öçiriş ham mumkin. Bu Pydantic maydoni sifatida yaroqsiz tipni annotation da körsatganda kerak bölişi mumkin. Quyida bunga misol bor.

## Kiriş ma’lumotini öz holiça qaytariş { #return-the-same-input-data }

Quyidagi `UserIn` modeli parolni oçiq matn sifatida saqlaydi:

{* ../../docs_src/response_model/tutorial002.py hl[7,9] *}

/// note | Eslatma

`EmailStr` dan foydalaniş uçun avval [`email-validator`](https://github.com/JoshData/python-email-validator) paketini örnating.

Uni loyihangizga qöşing:

```console
$ uv add email-validator
```

Yoki quyidagiça:

```console
$ uv add "pydantic[email]"
```

///

Bu yerda kiriş va çiqiş ma’lumotlarining ikkalasi uçun ham bir xil model körsatilgan:

{* ../../docs_src/response_model/tutorial002.py hl[16] *}

Endi brauzer parol berib yangi foydalanuvçi yaratganda, API ayni parolni response da qaytaradi.

Bu holatda parolni yuborgan foydalanuvçining özi javobni oladi, şuning uçun muammo darhol sezilmasligi mumkin.

Ammo şu model boşqa *path operation* da ham işlatilsa, foydalanuvçilarning parollari har bir clientga yuborilib ketişi mumkin.

/// danger

Xavfi va oqibatlarini töliq biladigan maxsus holatdan taşqari, foydalanuvçi parolini oçiq matn sifatida saqlamang yoki response orqali bunday qaytarmang.

///

## Çiqiş modelini qöşiş { #add-an-output-model }

Parolni oçiq matn sifatida qabul qiladigan kiriş modeli va parol maydoni umuman bölmagan alohida çiqiş modeli yaratamiz:

{* ../../docs_src/response_model/tutorial003.py hl[9,11,16] *}

Quyidagi *path operation function* parol ham mavjud bölgan kiriş obyektining özini qaytaradi:

{* ../../docs_src/response_model/tutorial003.py hl[24] *}

Lekin `response_model` sifatida parol maydoni yöq `UserOut` modeli belgilangan:

{* ../../docs_src/response_model/tutorial003.py hl[22] *}

Şuning uçun **FastAPI** Pydantic yordamida çiqiş modelida körsatilmagan ma’lumotlarni response dan çiqarib taşlaydi.

### `response_model` yoki return type { #response-model-or-return-type }

Bu misolda ikki model ikki xil class. Return type ni `UserOut` deb yozsak, muharrir va tip tekşiruvçi vositalar funksiya yaroqsiz tip qaytarayotganini bildiradi.

Şuning uçun bu misolda çiqiş modeli `response_model` parametrida berilgan.

Keyingi bölimda bu masalaning yana bir yeçimini körib çiqamiz.

## Return type va çiqiş ma’lumotlarini saralaş { #return-type-and-data-filtering }

Oldingi misolga qaytaylik. Funksiyaga **bitta tipni** annotation sifatida bermoqçimiz, lekin amalda **köproq ma’lumot** saqlaydigan obyekt qaytarmoqçimiz.

FastAPI response modelga qarab ma’lumotni **saralaşda** davom etişi kerak. Funksiya köproq ma’lumot qaytarsa ham, response da faqat modelda e’lon qilingan maydonlar böladi.

Oldingi misolda class lar boşqa-boşqa bölgani uçun `response_model` dan foydalandik. Ammo şu parametrning özi muharrir yoki type checker ga funksiya qaytargan tipni tekşiriş imkonini bermaydi.

Köpinça maqsad aynan şu misoldagidek, çiqişdagi ayrim maydonlarni **olib taşlaş** böladi.

Bunday holatda class va meros oliş orqali **type annotation** dan foydalaniş mumkin. Şunda muharrir va tip tekşiruvçi vositalar ham yordam beradi, FastAPI ham **çiqiş ma’lumotlarini saralaydi**.

{* ../../docs_src/response_model/tutorial003_01.py hl[7:10,13:14,18] *}

Tiplar özaro mosligi uçun muharrir va mypy kodni töğri tekşiradi. Bundan taşqari, FastAPI response da qaytadigan maydonlarni saralaydi.

Bu qanday işlaydi? Körib çiqaylik. 🤓

### Type annotation va dasturlaş vositalari { #type-annotations-and-tooling }

Avval bu kodni muharrir, mypy va boşqa vositalar qanday talqin qilişini köraylik.

`BaseUser` umumiy maydonlarni belgilaydi. `UserIn` undan meros olib, `password` maydonini qöşadi. Demak, unda ikkala modelning maydonlari ham bor.

Funksiyaning return type ini `BaseUser` deb belgilaganmiz, aslida esa `UserIn` obyektini qaytaramiz.

Muharrir, mypy va boşqa vositalar buni xato deb hisoblamaydi. `UserIn` — `BaseUser` dan meros olgan class, şuning uçun `BaseUser` kutilgan joyda undan yaratilgan obyektni qaytariş *mumkin*.

### FastAPI ma’lumotlarni qanday saralaydi? { #fastapi-data-filtering }

FastAPI return type ga qaraydi va clientga **faqat** öşa tipda e’lon qilingan maydonlar qaytişini ta’minlaydi.

FastAPI response ni saralaşda meros olgan class ning qöşimça maydonlari ötib ketmasligi uçun Pydantic bilan maxsus işlaydi. Aks holda javobga siz közlagandan ança köp ma’lumot kirib qolişi mumkin edi.

Şunday qilib, **type annotation orqali vositalar yordamini** ham, **ma’lumotlarni saralaşni** ham saqlab qolasiz.

## Hujjatlarda tekşiriş { #see-it-in-the-docs }

Avtomatik hujjatlarda kiriş va çiqiş modellarining har biri uçun alohida JSON Schema borligini körişingiz mumkin:

<img src="/img/tutorial/response-model/image01.png">

Interaktiv API hujjatlarida ham har ikki model işlatiladi:

<img src="/img/tutorial/response-model/image02.png">

## Return type ni körsatişning boşqa usullari { #other-return-type-annotations }

Ba’zan funksiya Pydantic maydoniga mos kelmaydigan qiymat qaytaradi. Şunda faqat muharrir va mypy kabi vositalardan foydalaniş uçun ham return type yozgingiz kelişi mumkin.

### Response ni bevosita qaytariş { #return-a-response-directly }

Eng köp uçraydigan misol — [Response ni bevosita qaytariş](../advanced/response-directly.md). Bu usul çuqurlaştirilgan qöllanmada batafsil tuşuntirilgan.

{* ../../docs_src/response_model/tutorial003_02.py hl[8,10:11] *}

Bu oddiy holatni FastAPI özi taniydi, çunki return type sifatida `Response` yoki undan meros olgan class berilgan.

Muharrir ham xato körsatmaydi. `RedirectResponse` va `JSONResponse` ning ikkalasi ham `Response` dan meros oladi, demak annotation töğri.

### Response dan meros olgan class ni körsatiş { #annotate-a-response-subclass }

Type annotation sifatida `Response` dan meros olgan class ni ham körsatiş mumkin:

{* ../../docs_src/response_model/tutorial003_03.py hl[8:9] *}

`RedirectResponse` class i `Response` dan meros oladi. Şuning uçun FastAPI bunday holatni ham avtomatik taniydi.

### Response modelga mos kelmaydigan return type { #invalid-return-type-annotations }

Funksiya Pydantic qabul qilmaydigan ixtiyoriy obyekt (masalan, baza obyekti) qaytarsa va siz uni return type sifatida yozsangiz, FastAPI şu tipdan Pydantic response model yaratişga urinadi va xato beradi.

Bir neçta tipdan tuzilgan <dfn title="Bir neçta tipning union i ulardan istalgan bittasi degani.">union</dfn> içida Pydantic qabul qilmaydigan tip bölsa ham şu muammo yuz beradi. Masalan, quyidagi kod işlamaydi 💥:

{* ../../docs_src/response_model/tutorial003_04.py hl[8] *}

Bu annotation Pydantic tipi ham, yakka `Response` yoki uning subclass i ham emas. U `Response` va `dict` dan tuzilgan union, ya’ni ikki tipdan biri bölişi mumkin.

### Response model yaratişni öçiriş { #disable-response-model }

Yuqoridagi misolda FastAPI ning standart tekşiriş, hujjatlaştiriş va saralaş amallari sizga kerak bölmasligi mumkin.

Ayni paytda muharrir va mypy kabi type checker lar yordami uçun funksiya return type ini saqlab qolmoqçisiz.

Bunda `response_model=None` orqali response model yaratişni öçirasiz:

{* ../../docs_src/response_model/tutorial003_05.py hl[7] *}

FastAPI endi response model yaratmaydi. Kerakli return type ni yozasiz va bu FastAPI ilovangizning işlaşiga ta’sir qilmaydi. 🤓

## Response modelni kodlaş parametrlari { #response-model-encoding-parameters }

Response modelda standart qiymatlar bölişi mumkin:

{* ../../docs_src/response_model/tutorial004.py hl[9,11:12] *}

* `description: Union[str, None] = None` (Python 3.10 da `str | None = None`) uçun standart qiymat — `None`.
* `tax: float = 10.5` uçun standart qiymat — `10.5`.
* `tags: List[str] = []` uçun standart qiymat — böş röyxat, ya’ni `[]`.

Agar bunday qiymatlar aslida saqlanmagan bölsa, ularni natijadan çiqarib taşlaşni istaşingiz mumkin.

Masalan, NoSQL bazangizdagi modelda köp ixtiyoriy atribut bor, lekin standart qiymatlar bilan tölgan juda uzun JSON javoblarni yuborişni istamaysiz.

### `response_model_exclude_unset` parametridan foydalaniş { #use-the-response-model-exclude-unset-parameter }

*Path operation decorator* içida `response_model_exclude_unset=True` ni belgilang:

{* ../../docs_src/response_model/tutorial004.py hl[22] *}

Şunda response ga faqat aniq berilgan qiymatlar kiradi. Qolgan standart qiymatlar tuşib qoladi.

ID si `foo` bölgan element uçun öşa *path operation* ga request yuborsangiz, qaytadigan response quyidagiça böladi:

```JSON
{
    "name": "Foo",
    "price": 50.2
}
```

/// note | Eslatma

Quyidagi parametrlarni ham işlata olasiz:

* `response_model_exclude_defaults=True`
* `response_model_exclude_none=True`

Ularning ma’nosi [Pydantic hujjatlaridagi](https://pydantic.dev/docs/validation/latest/concepts/serialization/#excluding-and-including-fields-based-on-their-value) `exclude_defaults` va `exclude_none` bilan bir xil.

///

#### Standart qiymatli maydonlarga qiymat berilganda { #data-with-values-for-fields-with-defaults }

ID si `bar` bölgan element misolida ma’lumotning özida standart qiymatli maydonlar uçun ham qiymat berilgan:

<!-- fmt:off -->
```Python hl_lines="3  5"
{
    "name": "Bar",
    "description": "The bartenders",
    "price": 62,
    "tax": 20.2
}
```
<!-- fmt:on -->

Bu qiymatlar response ga kiritiladi.

#### Berilgan qiymat standart qiymatga teng bölganda { #data-with-the-same-values-as-the-defaults }

ID si `baz` bölgan elementda berilgan qiymatlar standart qiymatlarga teng:

<!-- fmt:off -->
```Python hl_lines="3  5-6"
{
    "name": "Baz",
    "description": None,
    "price": 50.2,
    "tax": 10.5,
    "tags": []
}
```
<!-- fmt:on -->

FastAPI (aniqroği, Pydantic) `description`, `tax` va `tags` qiymatlari standart qiymatlarga teng bölsa ham, ular ma’lumotda ataylab berilganini biladi.

Şuning uçun bu qiymatlar JSON response ga ham kiradi.

/// tip | Maslahat

Standart qiymat faqat `None` bilan çeklanmaydi.

Masalan, u röyxat (`[]`) yoki `10.5` kabi `float` ham bölişi mumkin.

///

### `response_model_include` va `response_model_exclude` { #response-model-include-and-response-model-exclude }

*Path operation decorator* da `response_model_include` va `response_model_exclude` parametrlarini ham işlatiş mumkin.

Ular `str` tipidagi atribut nomlaridan tuzilgan `set` ni qabul qiladi. Birinçi parametr faqat sanalgan atributlarni saqlaydi, ikkinçisi esa sanalganlarini çiqarib taşlaydi.

Bitta Pydantic modelidan foydalanib, ayrim maydonlarni javobdan tezda olib taşlamoqçi bölsangiz, bu usul qöl keladi.

/// tip | Maslahat

Şunga qaramay, yuqorida körganimizdek, alohida class lardan foydalaniş tavsiya etiladi.

Sababi, `response_model_include` yoki `response_model_exclude` bilan ayrim atributlarni çiqarmagan bölsangiz ham, OpenAPI va hujjatlarda modelning töliq JSON Schema si körinadi.

Şunga öxşaş işlaydigan `response_model_by_alias` uçun ham şu qoida amal qiladi.

///

{* ../../docs_src/response_model/tutorial005.py hl[29,35] *}

/// tip | Maslahat

`{"name", "description"}` yozuvi şu ikki qiymatdan `set` yaratadi.

Bu `set(["name", "description"])` bilan bir xil.

///

#### `set` örniga `list` beriş { #using-lists-instead-of-sets }

`set` berişni unutib, `list` yoki `tuple` bersangiz ham, FastAPI uni `set` ga aylantiradi va kod töğri işlaydi:

{* ../../docs_src/response_model/tutorial006.py hl[29,35] *}

## Xulosa { #recap }

Response modelni belgilaş, ayniqsa, maxfiy ma’lumotlar saralab olib taşlanişini ta’minlaş uçun *path operation decorator* ning `response_model` parametridan foydalaning.

Faqat aniq berilgan qiymatlarni qaytariş uçun `response_model_exclude_unset` ni işlating.
