# Query parameter { #query-parameters }

Quyidagi misolda funksiya parametrlarining nomlari path içida uçramaydi. FastAPI ularni avtomatik ravişda *query parameter* deb qabul qiladi.

{* ../../docs_src/query_params/tutorial001.py hl[9] *}

URL manzilida `?` belgisidan keyin keladigan kalit va qiymat juftliklari *query* deyiladi. Juftliklar bir-biridan `&` belgisi bilan ajratiladi.

Masalan, quyidagi URL manzilini olaylik:

```
http://127.0.0.1:8000/items/?skip=0&limit=10
```

Undagi query parameter qiymatlari:

* `skip` qiymati — `0`
* `limit` qiymati — `10`

Bu qiymatlar URL tarkibida matn sifatida keladi.

Parametr uçun Python tipini körsatsangiz (yuqoridagi misolda `int`), qiymat şu tipga ötkaziladi va tekşiriladi.

Path parameter bilan tanişganingizda körgan imkoniyatlar query parameter uçun ham amal qiladi:

* Kod muharririda yordam
* Ma’lumotni <dfn title="HTTP request orqali kelgan matnni Python qiymatiga ötkaziş">parsing</dfn> qiliş
* Ma’lumotni tekşiriş (validation)
* Avtomatik hujjatlar

## Standart qiymatlar { #defaults }

Query parameter path tarkibida qat’iy belgilab qöyilmaydi. Uni ixtiyoriy qiliş va unga standart qiymat beriş mumkin.

Yuqoridagi misolda standart qiymatlar `skip=0` va `limit=10`.

Şuning uçun quyidagi manzilni oçsangiz:

```
http://127.0.0.1:8000/items/
```

mana bu manzilni oçgandagi kabi natija olasiz:

```
http://127.0.0.1:8000/items/?skip=0&limit=10
```

Agar mana bu manzilni oçsangiz:

```
http://127.0.0.1:8000/items/?skip=20
```

funksiya parametrlarining qiymatlari quyidagiça böladi:

* `skip=20` — bu qiymatni URL manzilida körsatdingiz.
* `limit=10` — bu parametr uçun standart qiymat olindi.

## Ixtiyoriy parametrlar { #optional-parameters }

Query parameter ixtiyoriy bölişi uçun standart qiymat sifatida `None` ni ham berişingiz mumkin:

{* ../../docs_src/query_params/tutorial002.py hl[7] *}

Bu yerda `q` ixtiyoriy. Uni yubormasangiz, funksiya `None` qiymatini oladi.

/// tip | Maslahat

**FastAPI** parametrlarni nomidan ajratadi. `item_id` path içida körsatilgan, demak u path parameter. `q` esa bu misolda query parameter böladi.

///

## Query parameter qiymatini kerakli tipga ötkaziş { #query-parameter-type-conversion }

Parametr tipini `bool` deb e’lon qilsangiz, FastAPI kelgan qiymatni şu tipga ötkazadi:

{* ../../docs_src/query_params/tutorial003.py hl[7] *}

Masalan, quyidagi manzillardan birini oçing:

```
http://127.0.0.1:8000/items/foo?short=1
```

yoki

```
http://127.0.0.1:8000/items/foo?short=True
```

yoki

```
http://127.0.0.1:8000/items/foo?short=true
```

yoki

```
http://127.0.0.1:8000/items/foo?short=on
```

yoki

```
http://127.0.0.1:8000/items/foo?short=yes
```

Bu qiymatlarni katta yoki kiçik harflar bilan yozsa ham böladi. Har bir holatda funksiya `short` parametri uçun `bool` tipidagi `True` qiymatini oladi.

`0`, `false`, `off` va `no` qiymatlari `False` ga ötkaziladi. Bunda ham harflarning katta-kiçikligi ahamiyatsiz.

`short` umuman yuborilmasa, **FastAPI** standart qiymatni oladi. Bu misolda u `False`.

Qiymat böş bölsa (`?short=`) yoki tanilmasa (masalan, `?short=maybe`), `422` validation xatosi qaytadi.


## Bir neçta path parameter va query parameter { #multiple-path-and-query-parameters }

Bir vaqtning özida bir neçta path parameter va query parameter e’lon qilişingiz mumkin. **FastAPI** ularni bir-biridan ajrata oladi.

Funksiyada parametrlarni istalgan tartibda yozavering.

FastAPI ularni nomi böyiça aniqlaydi:

{* ../../docs_src/query_params/tutorial004.py hl[6,8] *}

## Majburiy query parameter { #required-query-parameters }

Path tarkibiga kirmaydigan parametrga standart qiymat berilsa, uni yuboriş ixtiyoriy böladi. Hozirça buni query parameter misolida kördik.

Parametr ixtiyoriy bölişi kerak bölsa-yu, unga muayyan qiymat bermoqçi bölmasangiz, standart qiymatini `None` deb belgilang.

Query parameter majburiy bölişi uçun esa unga standart qiymat bermang:

{* ../../docs_src/query_params/tutorial005.py hl[6:7] *}

Bu yerda `needy` — `str` tipidagi majburiy query parameter.

Brauzerda quyidagi manzilni oçsangiz:

```
http://127.0.0.1:8000/items/foo-item
```

majburiy `needy` parametri yetişmagani uçun şunga öxşaş xato körinadi:

```JSON
{
  "detail": [
    {
      "type": "missing",
      "loc": [
        "query",
        "needy"
      ],
      "msg": "Field required",
      "input": null
    }
  ]
}
```

`needy` majburiy bölgani uçun uni URL manzilida körsating:

```
http://127.0.0.1:8000/items/foo-item?needy=sooooneedy
```

Şunda quyidagi javobni olasiz:

```JSON
{
    "item_id": "foo-item",
    "needy": "sooooneedy"
}
```

Bitta funksiyada ayrim parametrlarni majburiy qiliş, ba’zilariga standart qiymat beriş, qolganlarini esa ixtiyoriy qoldiriş mumkin:

{* ../../docs_src/query_params/tutorial006.py hl[8] *}

Bu misolda uçta query parameter bor:

* `needy` — majburiy, tipi `str`.
* `skip` — tipi `int`, standart qiymati `0`.
* `limit` — ixtiyoriy, qiymat yuborilsa, tipi `int`.

/// tip | Maslahat

[Path parameter](path-params.md#predefined-values) bölimidagi kabi, bu yerda ham `Enum` dan foydalanişingiz mumkin.

///
