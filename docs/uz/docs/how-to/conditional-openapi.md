# OpenAPI ni şartga qarab yoqiş { #conditional-openapi }

Sozlamalar va environment variable orqali OpenAPI ni ilova qaysi muhitda işlayotganiga qarab sozlaş, hatto butunlay öçiriş ham mumkin.

## Xavfsizlik, API va hujjatlar { #about-security-apis-and-docs }

Production muhitida hujjatlar interfeysini yaşiriş API ni himoya qiliş usuli böla olmaydi.

Bu API xavfsizligini oşirmaydi. *Path operation* lar öz manzillarida işlayveradi.

Koddagi xavfsizlik nuqsoni ham joyida qoladi.

Hujjatlar yaşirilsa, API dan qanday foydalanişni tuşuniş qiyinlaşadi. Production muhitida xatoni topiş ham qiyinlaşişi mumkin. Buni [security through obscurity](https://en.wikipedia.org/wiki/Security_through_obscurity), ya’ni tizim qanday işlaşini sir tutişga tayaniş deb ataş mumkin.

API ni himoyalaş uçun samaraliroq usullar bor. Masalan:

* Request body va response uçun Pydantic modellarini aniq belgilang.
* Kerakli ruxsat va rollarni dependency orqali sozlang.
* Parolning özini matn sifatida saqlamang. Faqat password hash ni saqlang.
* pwdlib va JWT token kabi sinalgan kriptografik vositalardan foydalaning.
* Zarur joylarda OAuth2 scope orqali ruxsatlarni aniqroq çegaralang.
* Va hokazo.

Şunday bölsa ham, ayrim loyihalarda muayyan muhitda (masalan, production da) yoki environment variable qiymatiga qarab API hujjatlarini öçiriş talab qilinişi mumkin.

## Sozlamalar va environment variable orqali OpenAPI ni boşqariş { #conditional-openapi-from-settings-and-env-vars }

OpenAPI schema va hujjatlar interfeyslarini öşa Pydantic settings orqali sozlaş mumkin.

Masalan:

{* ../../docs_src/conditional_openapi/tutorial001.py hl[6,11] *}

Bu yerda `openapi_url` sozlamasi odatdagi `"/openapi.json"` standart qiymati bilan e’lon qilingan.

`FastAPI` ilovasini yaratişda şu qiymatni beramiz.

OpenAPI ni hujjatlar interfeyslari bilan birga öçiriş uçun `OPENAPI_URL` environment variable qiymatini böş satr qilib belgilang:

<div class="termy">

```console
$ OPENAPI_URL= uvicorn main:app

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

Endi `/openapi.json`, `/docs` yoki `/redoc` manzilini oçsangiz, `404 Not Found` xatosini olasiz:

```JSON
{
    "detail": "Not Found"
}
```
