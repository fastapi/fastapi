# Request body da bir neçta parametr { #body-multiple-parameters }

`Path` va `Query` bilan tanişdik. Endi request body parametrlarini e’lon qilişning yana bir neçta usulini körib çiqamiz.

## `Path`, `Query` va body parametrlarini birga işlatiş { #mix-path-query-and-body-parameters }

Bir funksiyada `Path`, `Query` va request body parametrlarini birga e’lon qilişingiz mumkin. **FastAPI** ularning har birini taniydi.

Standart qiymatni `None` deb körsatib, body parametrini ixtiyoriy qiliş ham mumkin:

{* ../../docs_src/body_multiple_params/tutorial001.py hl[18:20] *}

/// note | Eslatma

Bu yerda body içidan olinadigan `item` ixtiyoriy, çunki uning standart qiymati `None`.

///

## Bir neçta body parametri { #multiple-body-parameters }

Avvalgi misolda *path operation* bir `Item` modelining atributlaridan iborat quyidagi JSON body ni kutar edi:

```JSON
{
    "name": "Foo",
    "description": "The pretender",
    "price": 42.0,
    "tax": 3.2
}
```

Bitta funksiyada bir neçta body parametrini ham e’lon qila olasiz. Masalan, `item` va `user`:

{* ../../docs_src/body_multiple_params/tutorial002.py hl[20] *}


Bu yerda ikkita parametrning tipi ham Pydantic modeli. **FastAPI** ikkalasini ham body parametri deb taniydi.

Şunda parametr nomlari body kalitlari (maydon nomlari) böladi. Kutiladigan body quyidagiça:

```JSON
{
    "item": {
        "name": "Foo",
        "description": "The pretender",
        "price": 42.0,
        "tax": 3.2
    },
    "user": {
        "username": "dave",
        "full_name": "Dave Grohl"
    }
}
```

/// note | Eslatma

`item` avvalgidek e’lon qilingan bölsa ham, bu safar uning ma’lumoti body içidagi `item` kaliti ostida kelişi kerak.

///

**FastAPI** request dan kelgan ma’lumotni özi ögiradi: `item` parametriga aynan unga tegişli qism, `user` parametriga esa öz qismi beriladi.

U bu murakkab tuzilmani tekşiradi va OpenAPI schema hamda avtomatik hujjatlarda ham öşa tuzilmani körsatadi.

## Body içidagi alohida qiymatlar { #singular-values-in-body }

Query parameter va path parameter uçun qöşimça xususiyatlar `Query` va `Path` orqali beriladi. **FastAPI** da body uçun ham şunga mos `Body` bor.

Masalan, avvalgi misoldagi `item` va `user` bilan birga öşa body içida `importance` kaliti ham kelişini xohlaysiz.

U alohida sodda qiymat bölgani uçun oddiy e’lon qilinsa, **FastAPI** uni query parameter deb oladi.

`Body` yordamida **FastAPI** ga qiymatni body içidan olişni buyuring:

{* ../../docs_src/body_multiple_params/tutorial003.py hl[23] *}


Bu holda **FastAPI** quyidagi kabi body kutadi:

```JSON
{
    "item": {
        "name": "Foo",
        "description": "The pretender",
        "price": 42.0,
        "tax": 3.2
    },
    "user": {
        "username": "dave",
        "full_name": "Dave Grohl"
    },
    "importance": 5
}
```

Bu safar ham tiplar moslaştiriladi, qiymatlar tekşiriladi va hujjatlarda aks etadi.

## Bir neçta body parametri bilan query parameter { #multiple-body-params-and-query }

Body parametrlari bilan birga istalgança qöşimça query parameter e’lon qilişingiz mumkin.

Sodda qiymatlar odatda query parameter sifatida talqin qilinadi. Alohida `Query` yoziş şart emas, quyidagi e’lon yetarli:

```Python
q: str | None = None
```

Masalan:

{* ../../docs_src/body_multiple_params/tutorial004.py hl[28] *}


/// note | Eslatma

`Query`, `Path` va keyinroq köradigan boşqa vositalar kabi, `Body` ham qöşimça validation hamda metadata parametrlarini qabul qiladi.

///

## Bitta body parametrini kalit ostiga joylaş { #embed-a-single-body-parameter }

Deylik, body uçun bitta parametr bor: `Item` Pydantic modeli bilan e’lon qilingan `item`.

Odatda **FastAPI** body da model maydonlarining özini kutadi.

Bir neçta parametrli misoldagi kabi model qiymati JSON içida `item` kaliti ostida kelişi uçun `Body` ning `embed` parametrini işlatişingiz mumkin:

```Python
item: Annotated[Item, Body(embed=True)]
```

Funksiyada bu quyidagiça yoziladi:

{* ../../docs_src/body_multiple_params/tutorial005.py hl[17] *}


Bu holda **FastAPI** şu körinişdagi body ni kutadi:

```JSON hl_lines="2"
{
    "item": {
        "name": "Foo",
        "description": "The pretender",
        "price": 42.0,
        "tax": 3.2
    }
}
```

Odatdagi köriniş esa bunday edi:

```JSON
{
    "name": "Foo",
    "description": "The pretender",
    "price": 42.0,
    "tax": 3.2
}
```

## Xulosa { #recap }

Har bir request faqat bitta body olib keladi. Lekin *path operation function* da şu body uçun bir neçta parametr e’lon qila olasiz.

**FastAPI** ma’lumotni funksiya parametrlariga töğri taqsimlaydi, tuzilmani tekşiradi va *path operation* hujjatlarida tegişli schema ni körsatadi.

Alohida sodda qiymatni ham body ning bir qismi sifatida qabul qila olasiz.

Hatto bitta body parametri e’lon qilinganda ham **FastAPI** ga uni alohida kalit ostidan olişni buyuriş mumkin.
