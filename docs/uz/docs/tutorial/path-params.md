# Path parameter { #path-parameters }

URL manzilidagi özgaruvçan qism *path parameter* deyiladi. Uni Python format string içidagi özgaruvçi kabi jingalak qavslar bilan belgilaysiz:

{* ../../docs_src/path_params/tutorial001.py hl[6:7] *}

Path içidagi `item_id` qiymati funksiyaga `item_id` argumenti orqali uzatiladi.

Misolni işga tuşirib, [http://127.0.0.1:8000/items/foo](http://127.0.0.1:8000/items/foo) manzilini oçing. Quyidagi javobni olasiz:

```JSON
{"item_id":"foo"}
```

## Path parameter tipini körsatiş { #path-parameters-with-types }

Funksiyada path parameter tipini standart Python type annotation yordamida belgilaş mumkin:

{* ../../docs_src/path_params/tutorial002.py hl[7] *}

Bu misolda `item_id` tipi `int` deb körsatilgan.

/// tip | Maslahat

Şunda kod muharriri funksiya içida xatolarni aniqlaydi, kodni yozayotganda completion taklif qiladi va boşqa yordam beradi.

///

## Ma’lumotni kerakli tipga <dfn title="serialization, parsing yoki marshalling deb ham ataladi">ötkaziş</dfn> { #data-conversion }

Misolni işga tuşirib, brauzerda [http://127.0.0.1:8000/items/3](http://127.0.0.1:8000/items/3) manzilini oçsangiz, quyidagi javobni olasiz:

```JSON
{"item_id":3}
```

/// tip | Maslahat

Funksiya qabul qilgan va qaytargan qiymatga e’tibor bering. `3` — Python tilidagi `int`. Matn bölganda u `"3"` körinişida bölardi.

Parametr tipini körsatganingiz uçun **FastAPI** request qiymatini avtomatik <dfn title="HTTP request orqali kelgan matnni Python qiymatiga ötkaziş">parsing</dfn> qiladi.

///

## Ma’lumotni tekşiriş { #data-validation }

Endi [http://127.0.0.1:8000/items/foo](http://127.0.0.1:8000/items/foo) manzilini oçing. Bu safar HTTP xatosini körasiz:

```JSON
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "item_id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "foo"
    }
  ]
}
```

Sababi — `item_id` uçun yuborilgan `"foo"` qiymatini `int` ga ötkazib bölmaydi.

`int` örniga `float` yuborsangiz ham şunday xato qaytadi. Masalan, [http://127.0.0.1:8000/items/4.2](http://127.0.0.1:8000/items/4.2).

/// tip | Maslahat

Demak, **FastAPI** öşa Python tip e’lonining özidan ma’lumotni tekşiriş (validation) uçun ham foydalanadi.

Xato xabarida qaysi qiymat tekşiruvdan ötmagani va u qayerda kelgani aniq körsatiladi.

Bu API bilan işlaydigan kodni yozayotganda va xato sababini qidirayotganda ayniqsa qöl keladi.

///

## Hujjatlar { #documentation }

Brauzerda [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilini oçsangiz, avtomatik yaratilgan interaktiv API hujjatlarini körasiz:

<img src="/img/tutorial/path-params/image01.png">

/// tip | Maslahat

**FastAPI** öşa tip e’lonidan Swagger UI yordamida interaktiv hujjatlar yaratiş uçun ham foydalanadi.

Hujjatlarda path parameter butun son deb körsatilganiga e’tibor bering.

///

## Standartlar va hujjatlarni körsatadigan boşqa vositalar { #standards-based-benefits-alternative-documentation }

Yaratilgan schema [OpenAPI](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md) standartiga mos. Şuning uçun uni köp vositalar bilan işlatiş mumkin.

Masalan, **FastAPI** tarkibida ReDoc ham bor. API hujjatlarining şu körinişini [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) manzilida oça olasiz:

<img src="/img/tutorial/path-params/image02.png">

Bunday vositalar orasida turli dasturlaş tillari uçun kod yaratadiganlari ham bor.

## Pydantic { #pydantic }

Ma’lumotni aslida [Pydantic](https://pydantic.dev/docs/) tekşiradi. Şu tariqa uning imkoniyatlaridan FastAPI orqali foydalana olasiz.

`str`, `float`, `bool` hamda köp murakkab tiplar uçun ham tipni xuddi şunday körsata olasiz.

Keyingi boblarda ulardan ayrimlarini körib çiqamiz.

## E’lon qiliş tartibi muhim { #order-matters }

*Path operation* yaratişda ba’zi manzillar doim bir xil bölişi mumkin.

Masalan, `/users/me` manzilidan joriy foydalanuvçi haqidagi ma’lumotni oliş uçun foydalanaylik.

ID böyiça muayyan foydalanuvçini topiş uçun esa `/users/{user_id}` ham kerak böladi.

*Path operation* ketma-ket tekşiriladi. Şuning uçun avval `/users/me`, undan keyin `/users/{user_id}` ni e’lon qiling:

{* ../../docs_src/path_params/tutorial003.py hl[6,11] *}

Aks holda `/users/me` ham `/users/{user_id}` qolipiga mos keladi va `"me"` qiymati `user_id` sifatida olinadi.

Xuddi şu sababli ayni bir path operation ni ikkinçi marta e’lon qiliş bilan uni almaştirib bölmaydi:

{* ../../docs_src/path_params/tutorial003b.py hl[6,11] *}

Har safar birinçi e’lon işlaydi, çunki path unga avval mos keladi.

## Oldindan belgilangan qiymatlar { #predefined-values }

*Path parameter* faqat oldindan belgilangan qiymatlardan birini qabul qilişi kerak bölsa, Python tarkibidagi <abbr title="Enumeration">`Enum`</abbr> dan foydalaning.

### `Enum` class yaratiş { #create-an-enum-class }

`StrEnum` ni import qiling va undan meros oladigan class yarating.

`StrEnum` a’zolari matn qiymatlari ham hisoblanadi. Şuning uçun API hujjatlari ularning tipi `string` ekanini aniqlaydi va töğri aks ettiradi.

Class atributlariga özgarmas qiymatlar bering. Ruxsat etilgan qiymatlar şulardan iborat böladi:

{* ../../docs_src/path_params/tutorial005.py hl[1,6:9] *}

/// tip | Maslahat

“AlexNet”, “ResNet” va “LeNet” — Machine Learning <dfn title="Aniqroği, Deep Learning model arxitekturalari">modellari</dfn> nomlari.

///

### Path parameter e’lon qiliş { #declare-a-path-parameter }

Endi *path parameter* yarating. Uning type annotation qismida özingiz yaratgan enum class nomini (`ModelName`) körsating:

{* ../../docs_src/path_params/tutorial005.py hl[16] *}

### Hujjatlarni tekşiriş { #check-the-docs }

*Path parameter* qiymatlari oldindan belgilanganligi uçun interaktiv hujjatlar ularni tanlaş uçun körsatadi:

<img src="/img/tutorial/path-params/image03.png">

### Python enumeration bilan işlaş { #working-with-python-enumerations }

*Path parameter* qiymati *enumeration member*, ya’ni enum a’zosi böladi.

#### Enum a’zolarini soliştiriş { #compare-enumeration-members }

Bu qiymatni özingiz yaratgan `ModelName` a’zosi bilan soliştira olasiz:

{* ../../docs_src/path_params/tutorial005.py hl[17] *}

#### Enum a’zosining qiymatini oliş { #get-the-enumeration-value }

A’zoning qiymatini (bu misolda `str`) `model_name.value` orqali oling. Umumiy körinişi — `your_enum_member.value`:

{* ../../docs_src/path_params/tutorial005.py hl[20] *}

/// tip | Maslahat

Masalan, `"lenet"` qiymatini `ModelName.lenet.value` orqali ham oliş mumkin.

///

#### Enum a’zosini qaytariş { #return-enumeration-members }

*Path operation* dan enum a’zosini bevosita yoki JSON body içida (masalan, `dict` tarkibida) qaytarişingiz mumkin.

Javob clientga yuborilişidan oldin enum a’zolari tegişli qiymatlariga (bu misolda matnga) almaştiriladi:

{* ../../docs_src/path_params/tutorial005.py hl[18,21,23] *}

Client quyidagi kabi JSON javob oladi:

```JSON
{
  "model_name": "alexnet",
  "message": "Deep Learning FTW!"
}
```

## Qiymati ham path bölgan parametr { #path-parameters-containing-paths }

Deylik, *path operation* uçun `/files/{file_path}` manzilini belgiladingiz.

`file_path` ning özi ham `home/johndoe/myfile.txt` kabi fayl yöli bölişi kerak.

U holda faylning URL manzili `/files/home/johndoe/myfile.txt` körinişida böladi.

### OpenAPI imkoniyatlari { #openapi-support }

OpenAPI *path parameter* içida yana bir *path* borligini e’lon qiliş usulini belgilamagan. Bunday holatlarni tavsiflaş va sinab köriş qiyin bölişi mumkin.

Şunday bölsa ham, **FastAPI** orqali Starlette tarkibidagi vositadan foydalanib buni amalga oşira olasiz.

Hujjatlar ham odatdagidek işlaydi, lekin parametr fayl yölini qabul qilişi ularda alohida körsatilmaydi.

### Path convertor { #path-convertor }

Starlette imkoniyatidan foydalanib, içida *path* saqlaydigan parametrni quyidagiça belgilaysiz:

```
/files/{file_path:path}
```

Bu yerda parametr nomi — `file_path`. Oxiridagi `:path` esa parametr istalgan path bilan, jumladan `/` qatnaşgan qiymatlar bilan ham mos kelişini bildiradi.

Uni quyidagiça işlatişingiz mumkin:

{* ../../docs_src/path_params/tutorial004.py hl[6] *}

/// tip | Maslahat

Ba’zan qiymat `/home/johndoe/myfile.txt` kabi `/` bilan boşlanişi kerak.

Bunda URL manzili `/files//home/johndoe/myfile.txt` böladi. `files` va `home` orasida ikkita slash (`//`) bor.

///

## Xulosa { #recap }

**FastAPI** da standart Python tiplari bilan qisqa va tuşunarli e’lon yozib, quyidagi imkoniyatlarga ega bölasiz:

* Kod muharririda xatolarni aniqlaş, autocompletion va boşqa yordam
* Ma’lumotni <dfn title="HTTP request orqali kelgan matnni Python qiymatiga ötkaziş">parsing</dfn> qiliş
* Ma’lumotni tekşiriş (validation)
* API tavsifi va avtomatik hujjatlar

Buning uçun parametr tipini bir marta körsatiş kifoya.

Tezlikdan taşqari, bu **FastAPI** ning boşqa frameworklarga nisbatan eng sezilarli afzalliklaridan biridir.
