# Dependency sifatida class dan foydalaniş { #classes-as-dependencies }

**Dependency Injection** tizimini çuqurroq örganişdan oldin avvalgi misolni yaxşilaylik.

## Avvalgi misoldagi `dict` { #a-dict-from-the-previous-example }

Avvalgi misolda dependency funksiyamiz `dict` qaytargan edi:

{* ../../docs_src/dependencies/tutorial001.py hl[9] *}

Natijada *path operation function* dagi `commons` parametriga ham `dict` beriladi.

Muharrir `dict` kalitlari va qiymat tiplari qanday bölişini oldindan bilmaydi. Şu sababli kod yozayotganda, masalan, completion orqali yordam beriş imkoniyati çeklanadi.

Buni yaxşilaş mumkin.

## Qanday obyekt dependency böla oladi? { #what-makes-a-dependency }

Hozirgaça dependency larni funksiya körinişida yozdik.

Bu eng köp uçraydigan usul bölsa-da, boşqa usullar ham bor.

Dependency uçun asosiy talab — *callable* bölişi.

Python tilida **callable** deb funksiya kabi çaqirişi mumkin bölgan obyektga aytiladi.

Masalan, `something` nomli obyektni (u funksiya bölmasligi ham mumkin) quyidagiça çaqira olsangiz:

```Python
something()
```

yoki

```Python
something(some_argument, some_keyword_argument="foo")
```

demak, u *callable*.

## Dependency sifatida class { #classes-as-dependencies_1 }

Python class asosida obyekt yaratganda ham şunday sintaksisni işlatamiz.

Masalan:

```Python
class Cat:
    def __init__(self, name: str):
        self.name = name


fluffy = Cat(name="Mr Fluffy")
```

Bu yerda `fluffy` — `Cat` class asosida yaratilgan instance.

`fluffy` ni yaratiş uçun `Cat` ni çaqirdik.

Demak, Python class ham **callable**.

Şu sababli **FastAPI** da Python class ni dependency sifatida işlatib böladi.

FastAPI obyektning çaqirilişi mumkinligini (funksiya, class yoki boşqa callable) va unda qanday parametrlar e’lon qilinganini tekşiradi.

**FastAPI** ga dependency sifatida callable bersangiz, u parametrlarni tahlil qiladi. Ular *path operation function* parametrlari kabi qayta işlanadi. Bu qoida sub-dependency larga ham tegişli.

Parametrsiz callable ham parametrsiz *path operation function* kabi işlaydi.

Endi avvalgi `common_parameters` funksiyasi örniga `CommonQueryParams` class dan foydalanaylik:

{* ../../docs_src/dependencies/tutorial002.py hl[11:15] *}

Instance yaratişda işlatiladigan `__init__` methodiga e’tibor bering:

{* ../../docs_src/dependencies/tutorial002.py hl[12] *}

Uning parametrlari avvalgi `common_parameters` dagi bilan bir xil:

{* ../../docs_src/dependencies/tutorial001.py hl[8] *}

**FastAPI** dependency ni bajariş uçun aynan şu parametrlardan foydalanadi.

Ikkala holatda ham quyidagilar bor:

* Tipi `str` bölgan ixtiyoriy `q` query parameter.
* Tipi `int`, standart qiymati `0` bölgan `skip` query parameter.
* Tipi `int`, standart qiymati `100` bölgan `limit` query parameter.

Har ikki usulda ham qiymatlar mos tipga ötkaziladi, tekşiriladi va OpenAPI schema da hujjatlaştiriladi.

## Class dan foydalaniş { #use-it }

Endi şu class orqali dependency e’lon qilişingiz mumkin.

{* ../../docs_src/dependencies/tutorial002.py hl[19] *}

**FastAPI** `CommonQueryParams` ni çaqirib, instance yaratadi. Funksiyangizga `commons` argumenti sifatida öşa instance uzatiladi.

## Type annotation va `Depends` vazifalari { #type-annotation-vs-depends }

Yuqoridagi kodda `CommonQueryParams` ikki marta yozilgan:

//// tab | Python

```Python
commons: Annotated[CommonQueryParams, Depends(CommonQueryParams)]
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python
commons: CommonQueryParams = Depends(CommonQueryParams)
```

////

Mana bu ifodadagi oxirgi `CommonQueryParams`:

```Python
... Depends(CommonQueryParams)
```

**FastAPI** ga qaysi dependency dan foydalaniş kerakligini bildiradi.

FastAPI parametrlarni aynan şundan aniqlaydi va aynan şu class ni çaqiradi.

---

Quyidagi qatordagi birinçi `CommonQueryParams` esa:

//// tab | Python

```Python
commons: Annotated[CommonQueryParams, ...
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python
commons: CommonQueryParams ...
```

////

**FastAPI** uçun maxsus vazifa bajarmaydi. FastAPI qiymatlarni ögiriş va tekşiriş uçun `Depends(CommonQueryParams)` ga tayanadi.

Aslida quyidagiça yoziş ham mumkin:

//// tab | Python

```Python
commons: Annotated[Any, Depends(CommonQueryParams)]
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python
commons = Depends(CommonQueryParams)
```

////

Töliq misol:

{* ../../docs_src/dependencies/tutorial003.py hl[19] *}

Lekin tipni körsatiş tavsiya qilinadi. Şunda muharrir `commons` argumenti qanday obyekt olişini biladi va completion hamda tip tekşiruvi bilan yordam beradi:

<img src="/img/tutorial/dependencies/image02.png">

## Qisqa yozuv { #shortcut }

Hozirgi körinişda `CommonQueryParams` ikki marta takrorlanadi:

//// tab | Python

```Python
commons: Annotated[CommonQueryParams, Depends(CommonQueryParams)]
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python
commons: CommonQueryParams = Depends(CommonQueryParams)
```

////

Dependency sifatida aynan class berilsa va **FastAPI** uni çaqirib instance yaratişi kerak bölsa, qisqa yozuvdan foydalaniş mumkin.

Bunday holatda quyidagi usul bor.

Bu yozuv örniga:

//// tab | Python

```Python
commons: Annotated[CommonQueryParams, Depends(CommonQueryParams)]
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python
commons: CommonQueryParams = Depends(CommonQueryParams)
```

////

quyidagiça yozing:

//// tab | Python

```Python
commons: Annotated[CommonQueryParams, Depends()]
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python
commons: CommonQueryParams = Depends()
```

////

Dependency ni parametr tipi sifatida körsating va `Depends()` ni argumentsiz yozing. Şunda `Depends(CommonQueryParams)` içida class nomini qayta yozişga hojat qolmaydi.

Öşa misol quyidagi körinişga keladi:

{* ../../docs_src/dependencies/tutorial004.py hl[19] *}

**FastAPI** undan qaysi class kerakligini aniqlaydi.

/// tip | Maslahat

Agar qisqa yozuv sizga noqulay tuyulsa, avvalgi usulni işlatavering.

Bu **FastAPI** takror yoziladigan kodni qisqartiriş uçun bergan qulaylik, xolos.

///
