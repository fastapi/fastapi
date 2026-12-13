# OpenAPI ni kengaytiriş { #extending-openapi }

Ba’zan avtomatik yaratilgan OpenAPI schema tarkibini özgartiriş kerak böladi.

Bu bölimda buni qanday qilişni körib çiqamiz.

## Odatdagi jarayon { #the-normal-process }

Standart holatda jarayon quyidagiça keçadi.

`FastAPI` ilovasining (instance) OpenAPI schema qaytaradigan `.openapi()` methodi bor.

Ilova obyekti yaratilganda `/openapi.json` (yoki `openapi_url` da körsatgan manzilingiz) uçun *path operation* röyxatga olinadi.

U ilovaning `.openapi()` methodi bergan natijani JSON javob sifatida qaytaradi.

Odatda `.openapi()` avval `.openapi_schema` qiymatini tekşiradi. Oldin yaratilgan schema bor bölsa, öşani qaytaradi.

Aks holda `fastapi.openapi.utils.get_openapi` yordamçi funksiyasini çaqirib, schema yaratadi.

`get_openapi()` quyidagi parametrlarni qabul qiladi:

* `title` — hujjatlarda körinadigan OpenAPI sarlavhasi.
* `version` — API versiyasi, masalan, `2.5.0`.
* `openapi_version` — işlatiladigan OpenAPI spetsifikatsiyasi versiyasi. Standart qiymat — `3.1.0`.
* `summary` — API haqida qisqaça ma’lumot.
* `description` — API tavsifi. Unda Markdown işlatilişi mumkin va u hujjatlarda körinadi.
* `routes` — `app.routes` dan olingan ilova route lari. FastAPI ular orqali röyxatga olingan *path operation* larni, jumladan qöşilgan router içidagilarni ham yiğadi.

/// tip | Texnik tafsilotlar

`app.routes` quyi darajadagi route daraxtidir. Unda yakuniy `APIRoute` obyektlaridan taşqari, FastAPI qöşilgan routerlar bilan işlaşda içkarida foydalanadigan route nomzodlari ham bölişi mumkin.

`app.routes` ni `get_openapi()` ga bera olasiz. FastAPI daraxtni aylanib çiqib, amalda işlatiladigan path operation larni topadi.

///

/// note | Eslatma

`summary` parametri OpenAPI 3.1.0 dan boşlab mavjud. FastAPI uni 0.99.0 versiyasidan boşlab qöllaydi.

///

## Standart holatni özgartiriş { #overriding-the-defaults }

Öşa yordamçi funksiya bilan OpenAPI schema yaratib, kerakli qismlarini özgartirişingiz mumkin.

Misol uçun [ReDoc da öz logotipingizni körsatadigan OpenAPI kengaytmasini](https://github.com/Redocly/redoc/blob/main/docs/redoc-vendor-extensions.md#x-logo) qöşaylik.

### Oddiy **FastAPI** ilovasi { #normal-fastapi }

Avval **FastAPI** ilovasini odatdagidek yozing:

{* ../../docs_src/extending_openapi/tutorial001.py hl[1,4,7:9] *}

### OpenAPI schema yaratiş { #generate-the-openapi-schema }

Keyin `custom_openapi()` içida öşa yordamçi funksiya orqali OpenAPI schema yarating:

{* ../../docs_src/extending_openapi/tutorial001.py hl[2,15:21] *}

### OpenAPI schema ni özgartiriş { #modify-the-openapi-schema }

Schema içidagi `info` obyektiga öz `x-logo` qiymatingizni qöşib, ReDoc kengaytmasini yoqing:

{* ../../docs_src/extending_openapi/tutorial001.py hl[22:24] *}

### OpenAPI schema ni cache da saqlaş { #cache-the-openapi-schema }

Yaratilgan schema ni saqlaş uçun `.openapi_schema` xususiyatidan cache sifatida foydalaniş mumkin.

Şunda foydalanuvçi har safar API hujjatlarini oçganda ilova schema ni qayta yaratmaydi.

Schema bir marta yaratiladi. Keyingi request lar uçun saqlangan nusxasi işlatiladi.

{* ../../docs_src/extending_openapi/tutorial001.py hl[13:14,25:26] *}

### Method ni almaştiriş { #override-the-method }

Endi `.openapi()` methodi örniga yangi funksiyangizni qöying.

{* ../../docs_src/extending_openapi/tutorial001.py hl[29] *}

### Natijani tekşiriş { #check-it }

[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) manzilini oçsangiz, tanlagan logotipingizni (bu misolda **FastAPI** logotipini) körasiz:

<img src="/img/tutorial/extending-openapi/image01.png">
