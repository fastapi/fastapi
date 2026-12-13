# Qöşimça modellar { #extra-models }

Avvalgi misoldagi kabi, amalda özaro boğliq bir neçta model kerak böladi.

Bu ayniqsa foydalanuvçi modellarida yaqqol körinadi:

* **Kiriş modeli** parol qabul qilişi kerak.
* **Çiqiş modelida** parol bölmasligi kerak.
* **Ma’lumotlar bazasi modelida** esa odatda parolning hash qiymati saqlanadi.

/// danger

Foydalanuvçi parolini heç qaçon oçiq matnda saqlamang. Keyin tekşira oladigan xavfsiz hash qiymatini saqlang.

Password hash nima ekanini [xavfsizlik boblarida](security/simple-oauth2.md#password-hashing) örganasiz.

///

## Bir neçta model { #multiple-models }

Quyidagi misolda modellarning parol maydonlarini va har bir model qayerda işlatilişini köring:

{* ../../docs_src/extra_models/tutorial001.py hl[7,9,14,20,22,27:28,31:33,38:39] *}

### `**user_in.model_dump()` haqida { #about-user-in-model-dump }

#### Pydantic dagi `.model_dump()` { #pydantics-model-dump }

`user_in` — `UserIn` class asosida yaratilgan Pydantic obyekti.

Pydantic modellarining `.model_dump()` methodi model ma’lumotini `dict` sifatida qaytaradi.

Masalan, `user_in` Pydantic obyektini yaratsak:

```Python
user_in = UserIn(username="john", password="secret", email="john.doe@example.com")
```

söng quyidagini çaqirsak:

```Python
user_dict = user_in.model_dump()
```

`user_dict` özgaruvçisida model ma’lumoti `dict` körinişida saqlanadi.

Quyidagini çaqirganda:

```Python
print(user_dict)
```

mana bu Python `dict` çiqadi:

```Python
{
    "username": "john",
    "password": "secret",
    "email": "john.doe@example.com",
    "full_name": None,
}
```

#### `dict` ni argumentlarga yoyiş { #unpacking-a-dict }

`user_dict` kabi luğatni funksiya yoki class ga `**user_dict` orqali bersangiz, Python uni yoyadi: kalit va qiymatlarni nomlangan argumentlar sifatida uzatadi.

Yuqoridagi `user_dict` bilan mana bunday yozuv:

```Python
UserInDB(**user_dict)
```

quyidagiga teng:

```Python
UserInDB(
    username="john",
    password="secret",
    email="john.doe@example.com",
    full_name=None,
)
```

Aniqroği, `user_dict` ning keyin qanday qiymat olişidan qat’i nazar, bu yozuv şunga teng:

```Python
UserInDB(
    username=user_dict["username"],
    password=user_dict["password"],
    email=user_dict["email"],
    full_name=user_dict["full_name"],
)
```

#### Bir Pydantic modelidan ikkinçisini yaratiş { #a-pydantic-model-from-the-contents-of-another }

Yuqorida `user_dict` ni `user_in.model_dump()` dan oldik. Şuning uçun mana bu kod:

```Python
user_dict = user_in.model_dump()
UserInDB(**user_dict)
```

quyidagiga teng:

```Python
UserInDB(**user_in.model_dump())
```

`user_in.model_dump()` bir `dict` qaytaradi. Uni `**` prefiksi bilan `UserInDB` ga berganimizda Python juftliklarni argumentlarga yoyadi.

Şunday qilib, bir Pydantic modelini boşqa modeldagi ma’lumotdan yaratamiz.

#### `dict` ni yoyiş va qöşimça nomlangan argument { #unpacking-a-dict-and-extra-keywords }

Yana `hashed_password=hashed_password` argumentini qöşsak:

```Python
UserInDB(**user_in.model_dump(), hashed_password=hashed_password)
```

quyidagiça yozgan bölamiz:

```Python
UserInDB(
    username=user_dict["username"],
    password=user_dict["password"],
    email=user_dict["email"],
    full_name=user_dict["full_name"],
    hashed_password=hashed_password,
)
```

/// warning | Ogohlantiriş

`fake_password_hasher` va `fake_save_user` yordamçi funksiyalari faqat ma’lumot oqimini körsatiş uçun keltirilgan. Ular haqiqiy xavfsizlikni ta’minlamaydi.

///

## Takrorlanişni kamaytiriş { #reduce-duplication }

Kod takrorlanişini kamaytiriş **FastAPI** ning asosiy ğoyalaridan biri.

Takrorlangan kod xatolar, xavfsizlik nuqsonlari va mos kelmaydigan özgarişlarga olib kelişi mumkin. Masalan, bir joy yangilanib, ikkinçi joy qolib ketadi.

Yuqoridagi modellarda ma’lumotning katta qismi umumiy. Atribut nomlari va tiplari qayta-qayta yozilgan.

Buni soddalaştiraylik.

Boşqa modellar uçun asos bölgan `UserBase` modelini e’lon qilamiz. Undan meros oladigan class lar atributlarni, ularning tiplari va validation qoidalarini ham oladi.

Tiplarni ögiriş, validation va hujjatlar avvalgidek işlaydi.

Şunda modellarda faqat farq qiladigan maydonlarni belgilaymiz: oçiq matndagi `password`, `hashed_password` yoki parolsiz model:

{* ../../docs_src/extra_models/tutorial002.py hl[7,13:14,17:18,21:22] *}

## `Union` yoki `anyOf` { #union-or-anyof }

Response tipini ikki yoki undan ortiq tipning `Union` birikmasi sifatida belgilaş mumkin. Javob şulardan biriga mos kelişi kerak.

OpenAPI da bu `anyOf` bilan ifodalanadi.

Buning uçun standart Python type hint [`typing.Union`](https://docs.python.org/3/library/typing.html#typing.Union) dan foydalaning:

/// note | Eslatma

[`Union`](https://pydantic.dev/docs/validation/latest/concepts/unions/) e’lonida avval aniqroq, keyin umumiyroq tipni yozing. Quyida `Union[PlaneItem, CarItem]` içida aniqroq `PlaneItem` birinçi turadi.

///

{* ../../docs_src/extra_models/tutorial003.py hl[1,14:15,18:20,33] *}

### Python 3.10 da `Union` { #union-in-python-3-10 }

Bu misolda `Union[PlaneItem, CarItem]` qiymatini `response_model` argumentiga beryapmiz.

Bu yerda yozuv **type annotation** emas, **argument qiymati** sifatida işlatilgani uçun, misolda hatto Python 3.10 da ham `Union` dan foydalanilgan.

Type annotation da tik çiziqdan foydalaniş mumkin edi:

```Python
some_variable: PlaneItem | CarItem
```

`response_model=PlaneItem | CarItem` tarzidagi ifodada esa Python uni type annotation sifatida talqin qiliş örniga `PlaneItem` va `CarItem` ustida amal bajarişga urinadi. Manbadagi misolda bu **yaroqsiz amal** xatosiga olib kelişi körsatilgan.

## Modellar röyxati { #list-of-models }

Xuddi şu usulda obyektlar röyxatidan iborat response ni e’lon qiliş mumkin.

Buning uçun standart Python `list` tipini işlating:

{* ../../docs_src/extra_models/tutorial004.py hl[18] *}

## Ixtiyoriy `dict` körinişidagi response { #response-with-arbitrary-dict }

Pydantic modelisiz ham javobni `dict` sifatida e’lon qiliş mumkin. Faqat kalit va qiymatlarning tipini belgilang.

Pydantic modeli uçun kerak bölgan maydon yoki atribut nomlari oldindan noma’lum bölsa, bu usul qöl keladi.

Bunday holatda `dict` dan foydalaning:

{* ../../docs_src/extra_models/tutorial005.py hl[6] *}

## Xulosa { #recap }

Har bir vazifa uçun mos Pydantic modelini tanlang va kerak bölgan joyda meros olişdan foydalaning.

Bitta obyekt turli holatlarda ifodalansa, unga birgina model şart emas. Masalan, **foydalanuvçi** modelida vazifaga qarab `password`, `password_hash` bölişi yoki parol umuman bölmasligi mumkin.
