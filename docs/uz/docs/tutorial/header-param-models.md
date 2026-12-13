# Header parameter modellari { #header-parameter-models }

Bir-biriga boğliq **header parameter** larni bitta **Pydantic modeli** bilan e’lon qiliş mumkin.

Modelni **bir neçta joyda qayta işlatişingiz** mumkin. Bunda barça parametrlar uçun validation va metadata bir joyda belgilanadi. 😎

/// note | Eslatma

Bu imkoniyat FastAPI `0.115.0` versiyasidan beri mavjud. 🤓

///

## Pydantic modeli orqali header parameter e’lon qiliş { #header-parameters-with-a-pydantic-model }

Kerakli **header parameter** larni **Pydantic modelida** belgilang. Keyin funksiya parametrini `Header` bilan e’lon qiling:

{* ../../docs_src/header_param_models/tutorial001.py hl[9:14,18] *}

**FastAPI** request bilan kelgan **header** qiymatlaridan **har bir maydonga** tegişlisini ajratib, funksiyaga siz belgilagan Pydantic modelini beradi.

## Hujjatlarni tekşiriş { #check-the-docs }

`/docs` manzilidagi interaktiv hujjatlarda e’lon qilingan header parametrlarini körasiz:

<div class="screenshot">
<img src="/img/tutorial/header-param-models/image01.png">
</div>

## Qöşimça header qiymatlarini taqiqlaş { #forbid-extra-headers }

Ayrim hollarda faqat oldindan körsatib qöyilgan **header** qiymatlarini qabul qilişni xohlaşingiz mumkin.

Pydantic model sozlamasida `extra` maydonlar uçun `forbid` ni belgilang:

{* ../../docs_src/header_param_models/tutorial002.py hl[10] *}

Client **ortiqça header** yuborsa, **xato** javobini oladi.

Masalan, client `plumbus` qiymatli `tool` header yuborsa, **xato** javobida `tool` header parametriga ruxsat yöqligi körsatiladi:

```json
{
    "detail": [
        {
            "type": "extra_forbidden",
            "loc": ["header", "tool"],
            "msg": "Extra inputs are not permitted",
            "input": "plumbus",
        }
    ]
}
```

## Pastki çiziqni almaştirişni öçiriş { #disable-convert-underscores }

Oddiy header parametrlaridagi kabi, parametr nomidagi pastki çiziq **avtomatik ravişda defisga almaştiriladi**.

Masalan, kodda `save_data` deb yozilsa, HTTP header `save-data` deb kutiladi. Hujjatlarda ham şu nom körinadi.

Zarur bölsa, header parameter modellari uçun ham bu almaştirişni öçiriş mumkin.

{* ../../docs_src/header_param_models/tutorial003.py hl[19] *}

/// warning | Ogohlantiriş

`convert_underscores` ni `False` ga örnatişdan oldin ayrim HTTP proxy va serverlar nomida pastki çiziq qatnaşgan header ni qabul qilmasligini hisobga oling.

///

## Parametr modellarini birga işlatiş { #combine-parameter-models }

Bir neçta header parameter modelini alohida header parametrlari hamda dependency bilan birga e’lon qiliş mumkin. [Query parameter modellari](query-param-models.md#combine-parameter-models) kabi har bir modelning qiymatlari alohida olinadi va tekşiriladi.

Har bir modelning `extra` sozlamasi barça header parametrlariga, jumladan boşqa model yoki dependency da e’lon qilinganlariga ham tegişli. `extra="forbid"` tegişli modelda körsatilmagan har bir header ni rad etadi. `extra="allow"` esa ularni modelga qöşimça maydon sifatida qöşadi.

Request ni öqişda ham, OpenAPI tavsifini yaratişda ham har bir model özining `Header(convert_underscores=...)` sozlamasidan foydalanadi. Maydon uçun alias aniq berilgan bölsa, header nomi aynan öşanday olinadi.

## Ixtiyoriy header parameter modeli { #optional-header-parameter-models }

Butun guruh ixtiyoriy bölişi uçun header parameter modelining tipiga `| None` qöşing va standart qiymatini `None` deb belgilang.

{* ../../docs_src/header_param_models/tutorial004.py hl[15] *}

`x-client-name` ham, `x-client-version` ham yuborilmasa, `client` qiymati `None` böladi. Ulardan biri yuborilsa, FastAPI modelni tekşiradi va ikkala maydonni ham talab qiladi.

Standart qiymatlar, qöşimça maydonlar va OpenAPI uçun [ixtiyoriy query parameter modellari](query-param-models.md#optional-query-parameter-models) bilan bir xil qoidalar amal qiladi.

`Host` kabi header ham modelning `extra` sozlamasiga böysunadi. `extra="allow"` bölganida bunday header ning özi ham model yaratişi uçun yetarli, hatto e’lon qilingan maydonlardan heç biri berilmagan bölsa ham.

## Xulosa { #summary }

**FastAPI** da **header parameter** larni **Pydantic modellari** bilan e’lon qilişingiz mumkin. 😎
