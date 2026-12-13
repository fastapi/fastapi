# Cookie parameter modellari { #cookie-parameter-models }

Bir-biriga boğliq **cookie parameter** larni bitta **Pydantic modeli** bilan e’lon qiliş mumkin. 🍪

Modelni **bir neçta joyda qayta işlatişingiz** mumkin. Bunda barça parametrlar uçun validation va metadata bir joyda belgilanadi. 😎

/// note | Eslatma

Bu imkoniyat FastAPI `0.115.0` versiyasidan beri mavjud. 🤓

///

/// tip | Maslahat

Bu usul `Query`, `Cookie` va `Header` bilan bir xil işlaydi. 😎

///

## Pydantic modeli orqali cookie parameter e’lon qiliş { #cookies-with-a-pydantic-model }

Kerakli **cookie parameter** larni **Pydantic modelida** belgilang. Keyin funksiya parametrini `Cookie` bilan e’lon qiling:

{* ../../docs_src/cookie_param_models/tutorial001.py hl[9:12,16] *}

**FastAPI** request bilan kelgan **cookie** qiymatlaridan **har bir maydonga** tegişlisini ajratib, funksiyaga siz belgilagan Pydantic modelini beradi.

## Hujjatlarni tekşiriş { #check-the-docs }

`/docs` manzilidagi interaktiv hujjatlarda e’lon qilingan cookie parametrlarini körasiz:

<div class="screenshot">
<img src="/img/tutorial/cookie-param-models/image01.png">
</div>

/// note | Eslatma

**Brauzer cookie bilan işlaşni** özi boşqaradi va **JavaScript** orqali unga murojaat qilişni çeklaydi.

`/docs` manzilidagi **API docs UI** da *path operation* uçun e’lon qilingan cookie **tavsifini** körasiz.

Hatto **qiymatni kiritsangiz** va “Execute” tugmasini bossangiz ham, hujjatlar interfeysi **JavaScript** da işlagani sababli bu cookie yuborilmaydi. Qiymat kiritilmagandagi kabi **xato** xabari çiqadi.

///

## Qöşimça cookie qiymatlarini taqiqlaş { #forbid-extra-cookies }

Ayrim hollarda faqat oldindan körsatib qöyilgan **cookie** qiymatlarini qabul qilişni xohlaşingiz mumkin.

Endi API ham qaysi cookie ga <dfn title="Bu hazil. Saytdagi cookie roziligiga aloqasi yöq, ammo hatto API ham beçora cookie ni rad eta olişi qiziq. Bir peçenye oling. 🍪">rozilik berişini</dfn> özi hal qiladi. 🤪🍪

Pydantic model sozlamasida `extra` maydonlar uçun `forbid` ni belgilang:

{* ../../docs_src/cookie_param_models/tutorial002.py hl[10] *}

Client **ortiqça cookie** yuborsa, **xato** javobini oladi.

Beçora cookie bannerlari roziligingizni oliş uçun şunça urindi-yu, <dfn title="Bu ham hazil. Peçenye yoniga qahva oling. ☕">API baribir rad etdi</dfn>. 🍪

Masalan, client `good-list-please` qiymatli `santa_tracker` cookie yuborsa, **xato** javobida `santa_tracker` <dfn title="Santa cookie yöqligidan norozi. 🎅 Böldi, cookie haqida hazil tugadi.">cookie sini yuboriş mumkin emasligi</dfn> körsatiladi:

```json
{
    "detail": [
        {
            "type": "extra_forbidden",
            "loc": ["cookie", "santa_tracker"],
            "msg": "Extra inputs are not permitted",
            "input": "good-list-please",
        }
    ]
}
```

## Parametr modellarini birga işlatiş { #combine-parameter-models }

Bir neçta cookie parameter modelini alohida cookie parametrlari hamda dependency bilan birga e’lon qiliş mumkin. [Query parameter modellari](query-param-models.md#combine-parameter-models) kabi har bir modelning qiymatlari alohida olinadi va tekşiriladi.

Har bir modelning `extra` sozlamasi barça cookie parametrlariga, jumladan boşqa model yoki dependency da e’lon qilinganlariga ham tegişli. `extra="forbid"` tegişli modelda körsatilmagan har bir cookie ni rad etadi. `extra="allow"` esa ularni modelga qöşimça maydon sifatida qöşadi.

## Ixtiyoriy cookie parameter modeli { #optional-cookie-parameter-models }

Butun guruh ixtiyoriy bölişi uçun cookie parameter modelining tipiga `| None` qöşing va standart qiymatini `None` deb belgilang.

{* ../../docs_src/cookie_param_models/tutorial003.py hl[15] *}

`theme` ham, `locale` ham yuborilmasa, `preferences` qiymati `None` böladi. Ulardan biri yuborilsa, FastAPI modelni tekşiradi va ikkala maydonni ham talab qiladi.

Standart qiymatlar, qöşimça maydonlar va OpenAPI uçun [ixtiyoriy query parameter modellari](query-param-models.md#optional-query-parameter-models) bilan bir xil qoidalar amal qiladi.

## Xulosa { #summary }

**FastAPI** da <dfn title="Ketişdan oldin yana bir peçenye oling. 🍪">**cookie**</dfn> parametrlarini **Pydantic modellari** bilan e’lon qiliş mumkin. 😎
