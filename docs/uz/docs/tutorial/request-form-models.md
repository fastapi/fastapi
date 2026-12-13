# Form modellari { #form-models }

FastAPI da **form maydonlarini** **Pydantic modellari** bilan e’lon qilişingiz mumkin.

/// note | Eslatma

Form bilan işlaş uçun avval [`python-multipart`](https://github.com/Kludex/python-multipart) ni örnating.

Uni loyihaga qöşing:

```console
$ uv add python-multipart
```

///

/// note | Eslatma

Bu imkoniyat FastAPI `0.113.0` dan boşlab mavjud. 🤓

///

## Form uçun Pydantic modellari { #pydantic-models-for-forms }

**Form maydonlari** sifatida olmoqçi bölgan qiymatlaringizni **Pydantic modelida** e’lon qiling. Keyin parametrni `Form` bilan belgilang:

{* ../../docs_src/request_form_models/tutorial001.py hl[9:11,15] *}

**FastAPI** request içidagi **form data** dan **har bir maydonni ajratib olib**, siz belgilagan Pydantic modelini beradi.

[HTML checkbox](request-forms.md#boolean-form-fields) uçun boolean maydonlarga `False` standart qiymatini bering.

## Hujjatlarni tekşiriş { #check-the-docs }

Natijani `/docs` dagi hujjatlar interfeysida tekşira olasiz:

<div class="screenshot">
<img src="/img/tutorial/request-form-models/image01.png">
</div>

## Qöşimça form maydonlarini taqiqlaş { #forbid-extra-form-fields }

Ayrim kam uçraydigan holatlarda form maydonlarini Pydantic modelida e’lon qilinganlari bilan **çeklaş**, barça **qöşimça** maydonlarni esa **taqiqlaş** kerak böladi.

/// note | Eslatma

Bu imkoniyat FastAPI `0.114.0` dan boşlab mavjud. 🤓

///

Pydantic model sozlamalarida `extra` qiymatini `forbid` qilib belgilay olasiz:

{* ../../docs_src/request_form_models/tutorial002.py hl[12] *}

Agar client ortiqça ma’lumot yuborsa, **xato** javobini oladi.

Masalan, client quyidagi form maydonlarini yuborsa:

* `username`: `Rick`
* `password`: `Portal Gun`
* `extra`: `Mr. Poopybutthole`

Quyidagi xato xabari `extra` maydoniga ruxsat berilmaganini körsatadi:

```json
{
    "detail": [
        {
            "type": "extra_forbidden",
            "loc": ["body", "extra"],
            "msg": "Extra inputs are not permitted",
            "input": "Mr. Poopybutthole"
        }
    ]
}
```

## Form modellarini birga işlatiş { #combine-form-models }

Bir neçta form modeli va alohida `Form` parametrlarini birga e’lon qiliş mumkin.

{* ../../docs_src/request_form_models/tutorial003.py hl[9:14,19:21] *}

Client `name`, `tags` va `token` ni form maydonlari sifatida yuboradi. Har bir model ularni mustaqil tekşiradi.

Har bir modelning `extra` sozlamasi barça form maydonlariga, hatto boşqa parametr yoki dependency da e’lon qilingan maydon va fayllarga ham tegişli. `extra="forbid"` modeldan taşqari har qanday maydonni rad etadi. `extra="allow"` esa ularni modelga qöşimça qiymatlar sifatida kiritadi.

Bir neçta e’lon ayni maydon nomidan foydalansa, har biri uning qiymatini tekşiradi. OpenAPI schema umumiy maydonlarni izçil tavsiflay olişi uçun ularning tiplari va çegaralari bir-biriga mos bölsin.

## Ixtiyoriy form modellari { #optional-form-models }

Butun guruh ixtiyoriy bölişi uçun model tipiga `| None` qöşing va standart qiymatni `None` deb belgilang.

{* ../../docs_src/request_form_models/tutorial005.py hl[17] *}

`name` ham, `age` ham yuborilmasa, `profile` qiymati `None` böladi. Heç bölmaganda bittasi yuborilsa, FastAPI modelni tekşiradi va ikkala maydonni ham talab qiladi. Böş qiymat ham maydon yuborilganini bildiradi.

Standart qiymatsiz `| None` yozilsa, parametr majburiy bölganiça qoladi.

Qöşimça maydonlar modelning `extra` sozlamasiga böysunadi. E’tiborsiz qoldirilgan qöşimça maydonning özi model yuborilganini bildirmaydi.

Ixtiyoriy model faqat belgilanmagan checkbox lardan iborat bölsa, u yuborilmagan deb qaraladi. Uni aniq yuboriş uçun `enabled=false` kabi qiymat bering.

## Form modellari uçun ixtiyoriy union { #optional-unions-of-form-models }

Modellarning ixtiyoriy union tipidan ham foydalana olasiz.

{* ../../docs_src/request_form_models/tutorial006.py hl[9:16,21] *}

Form maydonlari yuborilmasa, `contact` qiymati `None` böladi. `kind=person` bilan `name` ni yoki `kind=company` bilan `company_name` ni yuboring. Discriminator qaysi modelni tekşiriş kerakligini tanlaydi.

## Form modellari union larini birlaştiriş { #combine-unions-of-form-models }

Union bilan birga boşqa form modellari, alohida `Form` parametrlari va `File` parametrlarini ham e’lon qiliş mumkin. Har bir union alohida tekşiriladi.

{* ../../docs_src/request_form_models/tutorial007.py hl[31:35] *}

Barça maydonlarni bitta form da yuboring. Masalan, `contact_type=person`, `name=Rick`, `notification_type=email`, `email=rick@example.com` va `token=secret`.

`notification` qiymati `None` bölişi uçun bildirişnoma maydonlarini yubormang.

## Form modellari va fayllar { #form-models-and-files }

Form modeli bilan [fayl parametrlarini](request-files.md) ham birga işlatiş mumkin.

{* ../../docs_src/request_form_models/tutorial004.py hl[14] *}

Bu yerda client `name` maydoni va `avatar` faylini `multipart/form-data` orqali yuboradi.

## Xulosa { #summary }

FastAPI da form maydonlarini Pydantic modellari yordamida e’lon qila olasiz. 😎
