# Metadata va hujjatlar manzillari { #metadata-and-docs-urls }

**FastAPI** ilovasida bir qança metadata sozlamalarini özgartirişingiz mumkin.

## API haqidagi metadata { #metadata-for-api }

Quyidagi maydonlar OpenAPI spetsifikatsiyasida va avtomatik API hujjatlarining interfeyslarida işlatiladi:

| Parametr | Tip | Tavsif |
|------------|------|-------------|
| `title` | `str` | API sarlavhasi. |
| `summary` | `str` | API haqida qisqaça ma’lumot. <small>OpenAPI 3.1.0 va FastAPI 0.99.0 dan boşlab mavjud.</small> |
| `description` | `str` | API tavsifi. Markdown qöllanişi mumkin. |
| `version` | `str` | Özingiz yaratgan API versiyasi, masalan, `2.5.0`. OpenAPI spetsifikatsiyasining versiyasi alohida belgilanadi. |
| `terms_of_service` | `str` | API dan foydalaniş şartlari e’lon qilingan manzil. Berilsa, URL formatida bölişi şart. |
| `contact` | `dict` | API böyiça aloqa ma’lumotlari. Bir neçta maydon beriş mumkin. <details><summary><code>contact</code> maydonlari</summary><table><thead><tr><th>Parametr</th><th>Tip</th><th>Tavsif</th></tr></thead><tbody><tr><td><code>name</code></td><td><code>str</code></td><td>Boğlaniş mumkin bölgan şaxs yoki taşkilot nomi.</td></tr><tr><td><code>url</code></td><td><code>str</code></td><td>Aloqa ma’lumotlari joylaşgan manzil. URL formatida bölişi şart.</td></tr><tr><td><code>email</code></td><td><code>str</code></td><td>Şaxs yoki taşkilotning elektron poçta manzili. Email formatida bölişi şart.</td></tr></tbody></table></details> |
| `license_info` | `dict` | API litsenziyasi haqida ma’lumot. Bir neçta maydon beriş mumkin. <details><summary><code>license_info</code> maydonlari</summary><table><thead><tr><th>Parametr</th><th>Tip</th><th>Tavsif</th></tr></thead><tbody><tr><td><code>name</code></td><td><code>str</code></td><td>API litsenziyasining nomi. <code>license_info</code> berilsa, bu maydon <strong>majburiy</strong>.</td></tr><tr><td><code>identifier</code></td><td><code>str</code></td><td>API litsenziyasini bildiruvçi [SPDX](https://spdx.org/licenses/) ifodasi. <code>identifier</code> va <code>url</code> dan faqat bittasini beriş mumkin. <small>OpenAPI 3.1.0 va FastAPI 0.99.0 dan boşlab mavjud.</small></td></tr><tr><td><code>url</code></td><td><code>str</code></td><td>API litsenziyasi joylaşgan manzil. URL formatida bölişi şart.</td></tr></tbody></table></details> |

Ularni quyidagiça sozlaysiz:

{* ../../docs_src/metadata/tutorial001.py hl[3:16, 19:32] *}

/// tip | Maslahat

`description` maydonida Markdown yozsangiz, hujjatlarda matn tegişli biçimda körinadi.

///

Şu sozlamalar bilan avtomatik API hujjatlari quyidagiça körinadi:

<img src="/img/tutorial/metadata/image01.png">

## Litsenziya identifikatori { #license-identifier }

OpenAPI 3.1.0 va FastAPI 0.99.0 dan boşlab `license_info` içida `url` örniga `identifier` ni körsatiş ham mumkin.

Masalan:

{* ../../docs_src/metadata/tutorial001_1.py hl[31] *}

## Tag lar uçun metadata { #metadata-for-tags }

Path operation larni guruhlaydigan tag larga `openapi_tags` parametri orqali qöşimça metadata berişingiz mumkin.

U röyxat qabul qiladi. Röyxatda har bir tag uçun bittadan luğat böladi.

Har bir luğatda quyidagilar bölişi mumkin:

* `name` (**majburiy**) — *path operation* yoki `APIRouter` ning `tags` parametrida işlatilgan nom bilan bir xil `str`.
* `description` — tag ning qisqa tavsifi (`str`). Markdown qöllanadi va tavsif hujjatlar interfeysida körinadi.
* `externalDocs` — taşqi hujjatni tavsiflaydigan `dict`. Uning maydonlari:
    * `description` — taşqi hujjatning qisqa tavsifi (`str`).
    * `url` (**majburiy**) — taşqi hujjatning URL manzili (`str`).

### Tag lar uçun metadata yaratiş { #create-metadata-for-tags }

Buni `users` va `items` tag lari misolida köraylik.

Tag lar uçun metadata yarating va uni `openapi_tags` parametriga bering:

{* ../../docs_src/metadata/tutorial004.py hl[3:16,18] *}

Tavsiflarda Markdown işlata olasiz. Masalan, “login” qalin (**login**), “fancy” esa qiya (_fancy_) yozuvda körinadi.

/// tip | Maslahat

Har bir tag uçun metadata yozib çiqiş şart emas.

///

### Tag larni işlatiş { #use-your-tags }

*Path operation* va `APIRouter` larni tegişli guruhga qöşiş uçun `tags` parametrini bering:

{* ../../docs_src/metadata/tutorial004.py hl[21,26] *}

/// note | Eslatma

Batafsil ma’lumotni [Path operation sozlamalari](path-operation-configuration.md#tags) bölimidan topasiz.

///

### Hujjatlarni tekşiriş { #check-the-docs }

Hujjatlarni oçsangiz, qöşilgan barça metadata körinadi:

<img src="/img/tutorial/metadata/image02.png">

### Tag lar tartibi { #order-of-tags }

Metadata luğatlari röyxatda qanday tartibda kelsa, tag lar hujjatlar interfeysida ham şu tartibda körinadi.

Alifbo tartibida `users` sözi `items` dan keyin keladi. Biz `users` haqidagi luğatni birinçi qöşganimiz uçun u hujjatlarda ham birinçi böladi.

## OpenAPI manzili { #openapi-url }

Standart sozlamada OpenAPI schema `/openapi.json` manzilidan olinadi.

Manzilni `openapi_url` parametri orqali özgartira olasiz.

Masalan, uni `/api/v1/openapi.json` manzilida taqdim etiş uçun:

{* ../../docs_src/metadata/tutorial002.py hl[3] *}

OpenAPI schema ni butunlay öçiriş uçun `openapi_url=None` deb belgilang. Şunda unga tayanadigan hujjat interfeyslari ham öçadi.

## Hujjatlar manzillari { #docs-urls }

Ikkala hujjat interfeysini alohida sozlaş mumkin:

* **Swagger UI** — standart manzili `/docs`.
    * Manzilni `docs_url` orqali belgilang.
    * Öçiriş uçun `docs_url=None` deb yozing.
* **ReDoc** — standart manzili `/redoc`.
    * Manzilni `redoc_url` orqali belgilang.
    * Öçiriş uçun `redoc_url=None` deb yozing.

Masalan, Swagger UI ni `/documentation` orqali oçiş va ReDoc ni öçiriş uçun:

{* ../../docs_src/metadata/tutorial003.py hl[3] *}
