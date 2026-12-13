# Path parameter va sonlarni tekşiriş { #path-parameters-and-numeric-validations }

Query parameter uçun `Query` bilan qöşimça validation va metadata belgilaganingiz kabi, path parameter uçun ham `Path` yordamida şu sozlamalarni bera olasiz.

## `Path` ni import qiliş { #import-path }

Avval `fastapi` dan `Path` ni, şuningdek `Annotated` ni import qiling:

{* ../../docs_src/path_params_numeric_validations/tutorial001.py hl[1,3] *}

/// note | Eslatma

FastAPI `Annotated` ni 0.95.0 versiyasidan qöllay boşlagan va uni tavsiya qilgan.

Eski versiyalarda `Annotated` ni işlatişga urinsangiz, xato çiqadi.

`Annotated` dan foydalanişdan oldin [FastAPI ni kamida 0.95.1 versiyasiga yangilang](../deployment/versions.md#upgrading-the-fastapi-versions).

///

## Metadata e’lon qiliş { #declare-metadata }

`Query` bilan işlatiladigan parametrlarni bu yerda ham körsata olasiz.

Masalan, `item_id` path parameter uçun `title` ni quyidagiça yozing:

{* ../../docs_src/path_params_numeric_validations/tutorial001.py hl[10] *}

/// note | Eslatma

Path parameter doim majburiy, çunki u URL manzilining bir qismi. Tipiga `None` qöşiş uni ixtiyoriy qilib qöymaydi. `Path` bilan e’lon qilingan parametrga standart qiymat berilmaydi.

///

## Parametrlarni kerakli tartibda yoziş { #order-the-parameters-as-you-need }

/// tip | Maslahat

`Annotated` bilan işlasangiz, bu usulga odatda ehtiyoj qolmaydi.

///

Deylik, `q` ni `str` tipidagi majburiy query parameter sifatida e’lon qiliş kerak.

Unga qöşimça sozlama kerak bölmagani uçun `Query` dan foydalaniş şart emas.

Lekin `item_id` path parameter uçun `Path` zarur va biror sababga köra `Annotated` ni işlatmoqçi emassiz.

Python funksiya parametrlarida standart qiymatli parametrdan keyin standart qiymatsiz parametr yozilsa, xato beradi.

Ularning joyini almaştiring: avval standart qiymatsiz `q` query parameter ni yozing.

**FastAPI** uçun bu tartibning ahamiyati yöq. U parametrlarni nomi, tipi va standart e’loniga (`Query`, `Path` va hokazo) qarab taniydi.

Masalan, funksiyani quyidagiça yozing:

{* ../../docs_src/path_params_numeric_validations/tutorial002_non_an.py hl[7] *}

`Annotated` bilan bu muammo bölmaydi, çunki `Query()` va `Path()` ni funksiya parametrining standart qiymati sifatida bermaysiz.

{* ../../docs_src/path_params_numeric_validations/tutorial002.py *}

## Parametr tartibini tanlaşning yana bir usuli { #order-the-parameters-as-you-need-tricks }

/// tip | Maslahat

`Annotated` bilan işlasangiz, bu usul ham odatda kerak bölmaydi.

///

Quyidagi **kiçik usul** ba’zan qöl keladi.

Agar siz:

* `q` query parameter ni `Query` va standart qiymatsiz e’lon qilişni,
* `item_id` path parameter uçun `Path` ni işlatişni,
* ularni boşqa tartibda yozişni,
* `Annotated` ni işlatmaslikni

xohlasangiz, Python da bunga mos maxsus sintaksis bor.

Funksiya parametrlarining eng boşiga `*` qöying.

`*` dan keyingi barça parametrlar, standart qiymati bor-yöqligidan qat’i nazar, nomi bilan (kalit-qiymat juftligi sifatida) berilişi kerak. Bunday argumentlar <abbr title="K-ey W-ord Arg-uments"><code>kwargs</code></abbr> deb ham ataladi.

{* ../../docs_src/path_params_numeric_validations/tutorial003_non_an.py hl[7] *}

### `Annotated` bilan soddaroq { #better-with-annotated }

`Annotated` işlatilsa, sozlamalar funksiya parametrining standart qiymatiga yozilmaydi. Şuning uçun bu muammo yöq va odatda `*` ham kerak emas.

{* ../../docs_src/path_params_numeric_validations/tutorial003.py hl[10] *}

## Son qiymatini tekşiriş: katta yoki teng { #number-validations-greater-than-or-equal }

`Query`, `Path` va keyinroq uçraydigan boşqa vositalar sonlar uçun çegara belgilay oladi.

`ge=1` deb yozsak, `item_id` qiymati `1` dan katta yoki unga teng butun son bölişi kerak (inglizça “`g`reater than or `e`qual”).

{* ../../docs_src/path_params_numeric_validations/tutorial004.py hl[10] *}

## Son qiymatini tekşiriş: katta hamda kiçik yoki teng { #number-validations-greater-than-and-less-than-or-equal }

Xuddi şu qoida quyidagilar uçun ham amal qiladi:

* `gt` — `g`reater `t`han (katta).
* `le` — `l`ess than or `e`qual (kiçik yoki teng).

{* ../../docs_src/path_params_numeric_validations/tutorial005.py hl[10] *}

## Kasr sonlarni tekşiriş: katta yoki kiçik { #number-validations-floats-greater-than-and-less-than }

Bu çegaralar `float` qiymatlar bilan ham işlaydi.

Bunda <abbr title="greater than"><code>gt</code></abbr> va <abbr title="greater than or equal"><code>ge</code></abbr> farqi ayniqsa muhim. Masalan, qiymat `1` dan kiçik bölsa ham, `0` dan qat’iy katta bölişi kerakligini ayta olasiz.

`0.5` talabga mos, `0.0` va `0` esa mos emas.

<abbr title="less than"><code>lt</code></abbr> ham xuddi şunday qat’iy yuqori çegara beradi.

{* ../../docs_src/path_params_numeric_validations/tutorial006.py hl[13] *}

## Xulosa { #recap }

`Query`, `Path` va boşqa vositalar bilan [Query parameter va matnni tekşiriş](query-params-str-validations.md) bölimidagi kabi metadata va matn validation qoidalarini belgilaysiz.

Sonlar uçun ham çegaralar bor:

* `gt` — `g`reater `t`han (katta).
* `ge` — `g`reater than or `e`qual (katta yoki teng).
* `lt` — `l`ess `t`han (kiçik).
* `le` — `l`ess than or `e`qual (kiçik yoki teng).

/// note | Eslatma

`Query`, `Path` va keyinroq uçraydigan boşqa class lar umumiy `Param` class dan meros oladi.

Demak, yuqoridagi qöşimça validation va metadata parametrlari ularning barçasiga xos.

///

/// note | Texnik tafsilotlar

`fastapi` dan import qilingan `Query`, `Path` va boşqalar aslida funksiyalardir.

Ular çaqirilganda özi bilan bir nomdagi class obyektini qaytaradi.

Masalan, import qilingan `Query` bu funksiya. Uni çaqirsangiz, nomi ham `Query` bölgan class ning instance ini olasiz.

Şu yordamçi funksiyalar tufayli muharriringiz ularning tiplari haqida örinsiz xato körsatmaydi.

Muharrir va dasturlaş vositalarida bunday xatolarni öçiriş uçun alohida sozlama talab qilinmaydi.

///
