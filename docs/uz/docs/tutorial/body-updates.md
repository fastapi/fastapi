# Request body bilan ma’lumotni yangilaş { #body-updates }

## `PUT` orqali qiymatni töliq almaştiriş { #update-replacing-with-put }

Elementni yangilaş uçun [HTTP `PUT`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/PUT) operation dan foydalaning.

Kiriş ma’lumotini JSON sifatida saqlaşga (masalan, NoSQL bazasiga yozişga) tayyorlaş uçun `jsonable_encoder` ni işlatişingiz mumkin. U, masalan, `datetime` ni `str` ga aylantiradi.

{* ../../docs_src/body_updates/tutorial001.py hl[28:33] *}

`PUT` mavjud ma’lumotning örnini töliq egallaydigan yangi ma’lumotni qabul qiliş uçun işlatiladi.

### Töliq almaştirişda nimaga e’tibor beriş kerak? { #warning-about-replacing }

Masalan, `bar` elementini `PUT` bilan yangilaş uçun quyidagi body ni yuborasiz:

```Python
{
    "name": "Barz",
    "price": 3,
    "description": None,
}
```

Unga bazada saqlangan `"tax": 20.2` atributi kiritilmagan. Kiriş modeli özining standart qiymatini, ya’ni `"tax": 10.5` ni oladi.

Natijada element `tax` maydonining yangi `10.5` qiymati bilan saqlanadi.

## `PATCH` bilan qisman yangilaş { #partial-updates-with-patch }

Ma’lumotning *bir qismini* yangilaş uçun [HTTP `PATCH`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/PATCH) operation dan ham foydalanişingiz mumkin.

Bunda faqat özgartirmoqçi bölgan qiymatlarni yuborasiz. Qolganlari saqlanib qoladi.

/// note | Eslatma

`PATCH` amaliyotda `PUT` ga qaraganda kamroq uçraydi.

Köpgina jamoalar hatto qisman yangilaş uçun ham `PUT` ni işlatadi.

Tanlov **özingizda**: **FastAPI** bu borada çegara qöymaydi.

Bu qöllanmada ikkala method ning odatiy qöllanişi körsatilgan.

///

### Pydantic ning `exclude_unset` parametri { #using-pydantics-exclude-unset-parameter }

Qisman yangilanişlarni qabul qilişda Pydantic modelining `.model_dump()` methodiga `exclude_unset` beriş qulay.

Masalan: `item.model_dump(exclude_unset=True)`.

Natijada `item` modeli yaratilganda aniq berilgan qiymatlargina `dict` ga kiradi. Model özi töldirgan standart qiymatlar tuşib qoladi.

Şu usul bilan faqat request da kelgan qiymatlardan iborat `dict` olasiz:

{* ../../docs_src/body_updates/tutorial002.py hl[32] *}

### Pydantic ning `update` parametri { #using-pydantics-update-parameter }

Mavjud modelning nusxasini `.model_copy()` bilan yarating. Özgargan qiymatlar saqlangan `dict` ni `update` parametriga bering.

Masalan, `stored_item_model.model_copy(update=update_data)`:

{* ../../docs_src/body_updates/tutorial002.py hl[33] *}

### Qisman yangilaş tartibi { #partial-updates-recap }

Qisman yangilaş uçun quyidagi qadamlar kerak:

* Istasangiz, `PUT` örniga `PATCH` işlating.
* Saqlangan ma’lumotni öqing.
* Undan Pydantic modeli yarating.
* Kiriş modelidan `exclude_unset` bilan faqat berilgan qiymatlar saqlangan `dict` oling.
    * Şunda foydalanuvçi yuborgan maydonlar yangilanadi, qolgan qiymatlarni modelning standart qiymatlari bosib ketmaydi.
* Saqlangan modelning nusxasini yaratib, `update` parametri bilan uning atributlariga kelgan özgarişlarni kiriting.
* Nusxani bazangiz saqlay oladigan körinişga ötkazing (masalan, `jsonable_encoder` bilan).
    * Bu yana `.model_dump()` ni çaqirişga öxşaydi. Farqi şundaki, JSON ga yozilişi uçun qiymatlar kerakli tipga ögiriladi, masalan, `datetime` qiymati `str` ga aylanadi.
* Natijani ma’lumotlar bazasiga yozing.
* Yangilangan modelni qaytaring.

{* ../../docs_src/body_updates/tutorial002.py hl[28:35] *}

/// tip | Maslahat

Şu usulni HTTP `PUT` bilan ham işlatişingiz mumkin.

Misolda `PATCH` tanlandi, çunki u aynan qisman yangilaş uçun yaratilgan.

///

/// note | Eslatma

Kiriş modeli baribir tekşiriladi.

Qisman yangilaşda istalgan atributni tuşirib qoldiriş mumkin bölsin desangiz, har bir atributga standart qiymat bering. Masalan, atribut tipi ruxsat bersa, standart qiymat sifatida `None` ni tanlaşingiz mumkin.

**Yangilaş** uçun barça qiymatlar ixtiyoriy bölgan modelni **yaratiş** uçun majburiy qiymatlari bor modeldan ajratiş usullari [Qöşimça modellar](extra-models.md) bölimida keltirilgan.

///
