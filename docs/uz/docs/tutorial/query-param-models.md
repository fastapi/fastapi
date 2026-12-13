# Query parameter modellari { #query-parameter-models }

Bir-biriga boğliq **query parameter** larni bitta **Pydantic modeli** bilan e’lon qiliş mumkin.

Modelni **bir neçta joyda qayta işlatişingiz** mumkin. Bunda barça parametrlar uçun validation va metadata bir joyda belgilanadi. 😎

/// note | Eslatma

Bu imkoniyat FastAPI `0.115.0` versiyasidan beri mavjud. 🤓

///

## Pydantic modeli orqali query parameter e’lon qiliş { #query-parameters-with-a-pydantic-model }

Kerakli **query parameter** larni **Pydantic modelida** belgilang. Keyin funksiya parametrini `Query` bilan e’lon qiling:

{* ../../docs_src/query_param_models/tutorial001.py hl[9:13,17] *}

**FastAPI** request bilan kelgan **query** qiymatlaridan **har bir maydonga** tegişlisini ajratib, funksiyaga siz belgilagan Pydantic modelini beradi.

## Hujjatlarni tekşiriş { #check-the-docs }

`/docs` manzilidagi interaktiv hujjatlarda e’lon qilingan query parametrlarini körasiz:

<div class="screenshot">
<img src="/img/tutorial/query-param-models/image01.png">
</div>

## Qöşimça query qiymatlarini taqiqlaş { #forbid-extra-query-parameters }

Ayrim hollarda faqat oldindan körsatib qöyilgan **query** qiymatlarini qabul qilişni xohlaşingiz mumkin.

Pydantic model sozlamasida `extra` maydonlar uçun `forbid` ni belgilang:

{* ../../docs_src/query_param_models/tutorial002.py hl[10] *}

Client **query parameter** orqali **ortiqça** ma’lumot yuborsa, **xato** javobi qaytadi.

Masalan, client `plumbus` qiymatli `tool` query parameter yuborsin:

```http
https://example.com/items/?limit=10&tool=plumbus
```

Client oladigan **xato** javobida `tool` query parameter ga ruxsat yöqligi körsatiladi:

```json
{
    "detail": [
        {
            "type": "extra_forbidden",
            "loc": ["query", "tool"],
            "msg": "Extra inputs are not permitted",
            "input": "plumbus"
        }
    ]
}
```

## Parametr modellarini birga işlatiş { #combine-parameter-models }

Bir neçta query parameter modelini alohida query parameter yoki dependency bilan birga e’lon qiliş mumkin.

{* ../../docs_src/query_param_models/tutorial003.py hl[9:15,20:22] *}

Request parametrlari bir xil sathda qoladi.

```http
https://example.com/items/?limit=5&offset=10&tags=red&tags=blue&search=shirt
```

Query string içida `pagination` va `filters` kalitlari bölmaydi. Har bir model query parametrlarini öz standart qiymatlari, field validator va model validator asosida mustaqil tekşiradi. Model yoki alohida parametr dependency da e’lon qilinganda ham şunday.

Ikki modelda nom yoki alias bir xil bölsa, ikkalasi ham öşa request parametrini mustaqil tekşiradi. Alohida qiymatlar uçun alohida nom yoki alias tanlang. Dependency bilan umumiy parametr kabi, OpenAPI bunday parametrni bir martagina körsatadi. Şuning uçun umumiy e’lonlarda tip va çeklovlar bir xil bölişi kerak.

Har bir modelning `extra` sozlamasi barça query parametrlariga, jumladan boşqa model yoki dependency da e’lon qilinganlariga ham tegişli. `extra="forbid"` tegişli modelda körsatilmagan har bir query ni rad etadi. `extra="allow"` esa ularni modelga qöşimça maydon sifatida qöşadi.

Bu usul `Header` va `Cookie` modellari bilan ham işlaydi.

## Ixtiyoriy query parameter modeli { #optional-query-parameter-models }

Butun guruh ixtiyoriy bölişi uçun query parameter modelining tipiga `| None` qöşing va standart qiymatini `None` deb belgilang.

{* ../../docs_src/query_param_models/tutorial004.py hl[18] *}

`start` ham, `end` ham yuborilmasa, `date_range` qiymati `None` böladi. Ulardan biri yuborilsa, FastAPI modelni tekşiradi va ikkala maydonni ham talab qiladi.

Faqat `| None` yozib, standart qiymat bermasangiz, parametr majburiyligiça qoladi.

Qöşimça parametrlar modelning `extra` sozlamasiga muvofiq olinadi. E’tiborga olinmaydigan qöşimça parametrning özi model yaratişga sabab bölmaydi.

OpenAPI guruh maydonlarini birma-bir körsatadi va ularni ixtiyoriy deb belgilaydi.

[Header parameter modellari](header-param-models.md#optional-header-parameter-models) va [cookie parameter modellari](cookie-param-models.md#optional-cookie-parameter-models) ham ixtiyoriy bölişi mumkin.

## Xulosa { #summary }

**FastAPI** da **query parameter** larni **Pydantic modellari** bilan e’lon qilişingiz mumkin. 😎

/// tip | Maslahat

Oldindan aytib qöyaylik, Pydantic modellari bilan cookie va header ham e’lon qilinadi. Buni keyinroq körib çiqamiz. 🤫

///
