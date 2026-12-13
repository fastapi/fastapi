# Kiriş va çiqiş ma’lumotlari uçun OpenAPI schema ni ajratiş { #separate-openapi-schemas-for-input-and-output-or-not }

**Pydantic v2** dan boşlab yaratiladigan OpenAPI schema ma’lumotlarni aniqroq tavsiflaydi. 😎

Standart qiymatlarga qarab, bitta Pydantic modeli uçun OpenAPI içida **ikkita JSON Schema** bölişi mumkin: biri kiriş, ikkinçisi çiqiş ma’lumotlari uçun.

Buning qanday işlaşini va kerak bölsa sozlamani qanday özgartirişni körib çiqamiz.

## Kiriş va çiqiş uçun Pydantic modellari { #pydantic-models-for-input-and-output }

Masalan, standart qiymati bor maydonli Pydantic modelini olaylik:

{* ../../docs_src/separate_openapi_schemas/tutorial001.py ln[1:7] hl[7] *}

### Kiriş modeli { #model-for-input }

Modeldan kiriş ma’lumotlari uçun quyidagiça foydalansangiz:

{* ../../docs_src/separate_openapi_schemas/tutorial001.py ln[1:15] hl[14] *}

`description` maydonini yuboriş **majburiy emas**, çunki standart qiymati `None`.

### Hujjatlarda kiriş modeli { #input-model-in-docs }

Hujjatlarda buni tekşiring: `description` yonida **qizil yulduzça** yöq, ya’ni maydon majburiy emas.

<div class="screenshot">
<img src="/img/tutorial/separate-openapi-schemas/image01.png">
</div>

### Çiqiş modeli { #model-for-output }

Öşa modelni çiqiş ma’lumotlari uçun işlatib köraylik:

{* ../../docs_src/separate_openapi_schemas/tutorial001.py hl[19] *}

`description` uçun heç narsa **qaytarmasangiz** ham, maydon özining **standart qiymatini** oladi.

### Response içidagi çiqiş modeli { #model-for-output-response-data }

Hujjatlar orqali request yuborib, response ni tekşiring. Kodda `description` maydonlaridan biri berilmagan bölsa ham, JSON javobda standart qiymat (`null`) körinadi:

<div class="screenshot">
<img src="/img/tutorial/separate-openapi-schemas/image02.png">
</div>

Demak, maydonning **har doim qiymati bor**. Ba’zan bu qiymat `None` (JSON da `null`) bölişi mumkin.

Client maydon bor-yöqligini tekşirmasa ham böladi. **Maydon javobda doim mavjud** va ayrim hollarda uning qiymati `None` böladi.

OpenAPI buni maydonni **majburiy** deb belgilaş orqali ifodalaydi, çunki u har bir javobda keladi.

Demak, bitta modelning JSON Schema tavsifi **kiriş yoki çiqiş** uçun işlatilişiga qarab farqlanişi mumkin:

* **Kirişda** `description` **majburiy emas**.
* **Çiqişda** `description` **majburiy**, lekin qiymati `None` (JSON da `null`) bölişi mumkin.

### Hujjatlarda çiqiş modeli { #model-for-output-in-docs }

Çiqiş modelini ham hujjatlarda tekşiring: `name` va `description` maydonlarining **ikkalasi ham majburiy**, ikkalasi yonida **qizil yulduzça** bor.

<div class="screenshot">
<img src="/img/tutorial/separate-openapi-schemas/image03.png">
</div>

### Hujjatlarda kiriş va çiqiş modellarini soliştiriş { #model-for-input-and-output-in-docs }

OpenAPI dagi barça JSON Schema tavsiflarini oçsangiz, ikkita nomni körasiz: `Item-Input` va `Item-Output`.

`Item-Input` da `description` **majburiy emas**. Qizil yulduzça yöq.

`Item-Output` da esa `description` **majburiy** va qizil yulduzça bor.

<div class="screenshot">
<img src="/img/tutorial/separate-openapi-schemas/image04.png">
</div>

**Pydantic v2** ning bu imkoniyati API hujjatlarini **aniqroq** qiladi. Avtomatik yaratiladigan client va SDK lar ham API bilan yaxşiroq mos keladi, natijada ular bilan işlaş qulaylaşadi. 🎉

## Bitta umumiy schema dan foydalaniş { #do-not-separate-schemas }

Ba’zan kiriş va çiqiş uçun **bir xil schema** kerak böladi.

Masalan, avtomatik yaratilgan client kodi yoki SDK lar allaqaçon tarqatilgan bölişi mumkin. Ularni keyinroq yangilaşni istasangiz, hozirça bitta schema ni saqlab qoling.

**FastAPI** da bu imkoniyatni `separate_input_output_schemas=False` parametri orqali öçirasiz.

/// note | Eslatma

`separate_input_output_schemas` parametri FastAPI `0.102.0` versiyasida qöşilgan. 🤓

///

{* ../../docs_src/separate_openapi_schemas/tutorial002.py hl[10] *}

### Hujjatlarda kiriş va çiqiş uçun bir xil schema { #same-schema-for-input-and-output-models-in-docs }

Endi faqat bitta `Item` schema qoladi. Unda `description` **majburiy emas** deb belgilanadi:

<div class="screenshot">
<img src="/img/tutorial/separate-openapi-schemas/image05.png">
</div>
