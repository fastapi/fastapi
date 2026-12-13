# Hujjatlar interfeysi uçun statik fayllarni öz serveringizdan tarqatiş { #custom-docs-ui-static-assets-self-hosting }

API hujjatlari **Swagger UI** va **ReDoc** dan foydalanadi. Ikkalasi uçun ham JavaScript va CSS fayllari kerak.

Odatda fayllar <abbr title="Content Delivery Network — JavaScript yoki CSS kabi statik fayllarni tarqatadigan serverlar tarmoği. Fayl clientga yaqin serverdan yuborilsa, u tezroq yuklanadi.">CDN</abbr> orqali yetkaziladi.

Istasangiz, boşqa CDN tanlaşingiz yoki fayllarni özingiz tarqatişingiz mumkin.

## JavaScript va CSS uçun boşqa CDN tanlaş { #custom-cdn-for-javascript-and-css }

Deylik, boşqa <abbr title="Content Delivery Network">CDN</abbr>, masalan, `https://unpkg.com/` dan foydalanmoqçisiz.

Bu, masalan, ayrim manzillarga kiriş çegaralangan hududlarda qöl keladi.

### Avtomatik hujjatlarni öçiriş { #disable-the-automatic-docs }

Avval avtomatik hujjatlarni öçiring. Ular standart CDN manzillaridan foydalanadi.

`FastAPI` ilovasini yaratayotganda hujjatlar manzillarini `None` qilib körsating:

{* ../../docs_src/custom_docs_ui/tutorial001.py hl[8] *}

### Moslaştirilgan hujjatlarni qöşiş { #include-the-custom-docs }

Endi hujjatlar uçun öz *path operation* laringizni yarating.

HTML sahifalarni yaratişda FastAPI ning içki funksiyalaridan qayta foydalaniş mumkin. Ularga kerakli argumentlarni bering:

* `openapi_url` — hujjatlarning HTML sahifasi API uçun OpenAPI schema ni oladigan manzil. Bu yerda `app.openapi_url` ni işlatiş mumkin.
* `title` — API sarlavhasi.
* `oauth2_redirect_url` — standart manzilni saqlaş uçun `app.swagger_ui_oauth2_redirect_url` ni bering.
* `swagger_js_url` — Swagger UI sahifasi **JavaScript** faylini oladigan manzil. Tanlagan CDN manzilini bering.
* `swagger_css_url` — Swagger UI sahifasi **CSS** faylini oladigan manzil. Bu ham tanlagan CDN manzili.

ReDoc ni ham şu tarzda sozlang:

{* ../../docs_src/custom_docs_ui/tutorial001.py hl[2:6,11:19,22:24,27:33] *}

/// tip | Maslahat

`swagger_ui_redirect` uçun yozilgan *path operation* OAuth2 bilan işlaşda yordam beradi.

API ni OAuth2 provider bilan ulasangiz, tizimga kirib, olingan credentials bilan hujjatlarga qaytişingiz va haqiqiy OAuth2 authentication orqali API ni sinab körişingiz mumkin.

Bu amallarni Swagger UI bajaradi. Buning uçun unga şu redirect manzili kerak.

///

### Sinov uçun *path operation* yaratiş { #create-a-path-operation-to-test-it }

Hammasi işlaşini tekşiriş uçun bitta *path operation* yarating:

{* ../../docs_src/custom_docs_ui/tutorial001.py hl[36:38] *}

### Natijani tekşiriş { #test-it }

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilini oçib, sahifani qayta yuklang. Fayllar yangi CDN dan olinadi.

## JavaScript va CSS fayllarini öz ilovangizdan tarqatiş { #self-hosting-javascript-and-css-for-docs }

Ilova internetsiz, oçiq internetga ulanmagan muhitda yoki mahalliy tarmoqda ham işlaşi kerak bölsa, JavaScript va CSS fayllarini özingiz tarqatişingiz qulay.

Quyida fayllarni öşa FastAPI ilovasidan tarqatişni va hujjatlarni ulardan foydalanadigan qilib sozlaşni körib çiqamiz.

### Loyiha fayllarining tuzilişi { #project-file-structure }

Deylik, fayllaringiz quyidagiça joylaşgan:

```
.
├── app
│   ├── __init__.py
│   ├── main.py
```

Statik fayllar uçun alohida katalog yarating.

Endi loyiha taxminan şunday körinadi:

```
.
├── app
│   ├── __init__.py
│   ├── main.py
└── static/
```

### Fayllarni yuklab oliş { #download-the-files }

Hujjatlar uçun kerakli statik fayllarni yuklab, `static/` katalogiga joylaştiring.

Odatda havolani siçqonçaning öng tugmasi bilan bosib, “Save link as...” bandini tanlaş mumkin.

**Swagger UI** uçun:

* [`swagger-ui-bundle.js`](https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js)
* [`swagger-ui.css`](https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css)

**ReDoc** uçun:

* [`redoc.standalone.js`](https://cdn.jsdelivr.net/npm/redoc@2/bundles/redoc.standalone.js)

Şundan keyin fayllar quyidagiça joylaşadi:

```
.
├── app
│   ├── __init__.py
│   ├── main.py
└── static
    ├── redoc.standalone.js
    ├── swagger-ui-bundle.js
    └── swagger-ui.css
```

### Statik fayllarni tarqatiş { #serve-the-static-files }

* `StaticFiles` ni import qiling.
* `StaticFiles()` instance ni muayyan path ga ulang (mount).

{* ../../docs_src/custom_docs_ui/tutorial002.py hl[7,11] *}

### Statik fayllarni tekşiriş { #test-the-static-files }

Ilovani işga tuşiring va [http://127.0.0.1:8000/static/redoc.standalone.js](http://127.0.0.1:8000/static/redoc.standalone.js) manzilini oçing.

**ReDoc** ning ança uzun JavaScript fayli körinişi kerak.

Uning boşlanişi taxminan şunday:

```JavaScript
/*! For license information please see redoc.standalone.js.LICENSE.txt */
!function(e,t){"object"==typeof exports&&"object"==typeof module?module.exports=t(require("null")):
...
```

Bu natija ilovangiz statik fayllarni tarqatayotganini va hujjat fayllari kerakli joyda ekanini tasdiqlaydi.

Endi hujjatlar şu mahalliy fayllardan foydalanadigan qilib ilovani sozlaymiz.

### Statik fayllar bilan işlaş uçun avtomatik hujjatlarni öçiriş { #disable-the-automatic-docs-for-static-files }

Boşqa CDN tanlaganimizdagi kabi, avval odatda CDN dan foydalanadigan avtomatik hujjatlarni öçiramiz.

=19

{* ../../docs_src/custom_docs_ui/tutorial002.py hl[9] *}

### Mahalliy statik fayllardan foydalanadigan hujjatlarni qöşiş { #include-the-custom-docs-for-static-files }

Endi öz CDN manzilimizni körsatgandagi kabi, hujjatlar uçun *path operation* yarata olamiz.

HTML sahifalarni yaratiş uçun FastAPI ning içki funksiyalariga yana kerakli argumentlarni beramiz:

=29
=30
=31
* `swagger_js_url` — Swagger UI sahifasi **JavaScript** faylini oladigan manzil. **Bu faylni endi öz ilovangiz tarqatadi**.
* `swagger_css_url` — Swagger UI sahifasi **CSS** faylini oladigan manzil. **Bu faylni ham öz ilovangiz tarqatadi**.

=35

{* ../../docs_src/custom_docs_ui/tutorial002.py hl[2:6,14:22,25:27,30:36] *}

/// tip | Maslahat

=41

=43

=45

///

### Statik fayllarni sinaş uçun *path operation* yaratiş { #create-a-path-operation-to-test-static-files }

=51

{* ../../docs_src/custom_docs_ui/tutorial002.py hl[39:41] *}

### Interfeysni statik fayllar bilan tekşiriş { #test-static-files-ui }

Wi-Fi ni öçiring, [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilini oçing va sahifani qayta yuklang.

Endi internetsiz ham API hujjatlarini körib, API bilan işlay olasiz.
