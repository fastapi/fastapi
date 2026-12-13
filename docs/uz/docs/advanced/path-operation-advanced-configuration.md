# Path operation uçun qöşimça sozlamalar { #path-operation-advanced-configuration }

## OpenAPI operationId { #openapi-operationid }

/// warning | Ogohlantiriş

OpenAPI bilan çuqur işlamasangiz, odatda bu sozlamani özgartiriş talab qilinmaydi.

///

*Path operation* uçun OpenAPI dagi `operationId` qiymatini `operation_id` parametri bilan belgilaş mumkin.

Har bir operation identifikatori takrorlanmas bölişi kerak.

{* ../../docs_src/path_operation_advanced_configuration/tutorial001.py hl[6] *}

### *Path operation function* nomini operationId sifatida işlatiş { #using-the-path-operation-function-name-as-the-operationid }

API funksiyalari nomini `operationId` sifatida qöllamoqçi bölsangiz, `FastAPI` ga öz `generate_unique_id_function` funksiyangizni bering.

Funksiya har bir `APIRoute` ni qabul qiladi va öşa path operation uçun `operationId` qaytaradi.

{* ../../docs_src/path_operation_advanced_configuration/tutorial002.py hl[2,5:6,9] *}

/// warning | Ogohlantiriş

Bunda har bir *path operation function* alohida nomga ega bölişi kerak.

Hatto ular boşqa-boşqa modullarda (Python fayllarida) joylaşgan bölsa ham.

///

## OpenAPI dan çiqariş { #exclude-from-openapi }

*Path operation* avtomatik yaratiladigan OpenAPI schema va hujjatlarda körinmasligi uçun `include_in_schema` qiymatini `False` qiling:

{* ../../docs_src/path_operation_advanced_configuration/tutorial003.py hl[6] *}

## Docstring orqali batafsil tavsif beriş { #advanced-description-from-docstring }

*Path operation function* docstring idan qaysi qatorgaça OpenAPI tavsifiga kiritişni çegaralaşingiz mumkin.

Docstring ga `\f` (form feed belgisi) kiritilsa, **FastAPI** OpenAPI tavsifini öşa joygaça oladi.

Qolgan qism hujjatlar interfeysida körinmaydi, lekin Sphinx kabi vositalar undan foydalana oladi.

{* ../../docs_src/path_operation_advanced_configuration/tutorial004.py hl[17:27] *}

## Qöşimça response lar { #additional-responses }

*Path operation* uçun `response_model` va `status_code` ni qanday e’lon qilişni körgan bölsangiz kerak.

Bu parametrlar asosiy javob haqidagi metadata ni belgilaydi.

Qöşimça javoblar uçun ham model, status code va boşqa ma’lumotlarni bera olasiz.

Bu [OpenAPI da qöşimça response lar](additional-responses.md) bobida batafsil tuşuntirilgan.

## OpenAPI Extra { #openapi-extra }

Ilovada *path operation* e’lon qilinganda, **FastAPI** OpenAPI schema uçun kerakli metadata ni avtomatik yaratadi.

/// note | Texnik tafsilotlar

OpenAPI spetsifikatsiyasida bu [Operation Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.3.md#operation-object) deb ataladi.

///

Unda *path operation* haqidagi barça ma’lumot jamlangan. Avtomatik hujjatlar şu asosda yaratiladi.

Masalan, `tags`, `parameters`, `requestBody`, `responses` va boşqa maydonlar kiradi.

**FastAPI** odatda *path operation* uçun OpenAPI schema ni özi yaratadi, lekin uni kengaytira olasiz.

/// tip | Maslahat

Bu quyi darajada özgartiriş kiritiş nuqtasidir.

Faqat qöşimça javob e’lon qiliş kerak bölsa, [OpenAPI da qöşimça response lar](additional-responses.md) bölimidagi usul qulayroq.

///

*Path operation* ning OpenAPI schema qismini `openapi_extra` parametri yordamida kengaytirasiz.

### OpenAPI kengaytmalari { #openapi-extensions }

`openapi_extra` masalan, [OpenAPI kengaytmalarini](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.0.3.md#specificationExtensions) e’lon qilişda qöl keladi:

{* ../../docs_src/path_operation_advanced_configuration/tutorial005.py hl[6] *}

Avtomatik API hujjatlarini oçsangiz, kengaytmangiz tegişli *path operation* tavsifining pastida körinadi.

<img src="/img/tutorial/path-operation-advanced-configuration/image01.png">

API ning `/openapi.json` manzilini oçsangiz, kengaytmangiz öşa *path operation* tarkibida ham bor:

```JSON hl_lines="22"
{
    "openapi": "3.1.0",
    "info": {
        "title": "FastAPI",
        "version": "0.1.0"
    },
    "paths": {
        "/items/": {
            "get": {
                "summary": "Read Items",
                "operationId": "read_items_items__get",
                "responses": {
                    "200": {
                        "description": "Successful Response",
                        "content": {
                            "application/json": {
                                "schema": {}
                            }
                        }
                    }
                },
                "x-aperture-labs-portal": "blue"
            }
        }
    }
}
```

### *Path operation* uçun öz OpenAPI schema tavsifingiz { #custom-openapi-path-operation-schema }

`openapi_extra` luğati avtomatik yaratilgan *path operation* schema si bilan birlaştiriladi. Içma-iç luğatlar ham mos kalitlar böyiça birlaşadi.

Şu yöl bilan avtomatik schema ga qöşimça ma’lumot qöşa olasiz.

Masalan, FastAPI va Pydantic ning avtomatik vositalarisiz request ni öz kodingizda öqib tekşirayapsiz, ammo uning tuzilişi baribir OpenAPI schema da aks etişini istaysiz.

Buni `openapi_extra` bilan qiliş mumkin:

{* ../../docs_src/path_operation_advanced_configuration/tutorial006.py hl[19:36, 39:40] *}

Bu misolda Pydantic modeli e’lon qilinmagan. Request body hatto JSON sifatida <dfn title="bayt kabi oddiy formatdan Python obyektlariga ötkaziş">parsing</dfn> ham qilinmaydi. Body bevosita `bytes` sifatida öqiladi, uni talqin qilişni `magic_data_reader()` bajaradi.

Şunga qaramay, kutilayotgan request body schema sini e’lon qila olamiz.

### OpenAPI da boşqa content type { #custom-openapi-content-type }

Xuddi şu usul bilan Pydantic modelidan JSON Schema olib, uni *path operation* ning OpenAPI tavsifiga qöşsa böladi.

Request dagi ma’lumot JSON bölgani şart emas.

Masalan, quyidagi ilova JSON Schema ni ajratib oliş va JSON ni avtomatik tekşiriş uçun FastAPI ning tayyor mexanizmini işlatmaydi. Request content type ni YAML deb belgilaymiz:

{* ../../docs_src/path_operation_advanced_configuration/tutorial007.py hl[15:20, 22] *}

Qabul qilinadigan YAML ma’lumoti uçun JSON Schema ni Pydantic modeli yordamida özimiz yaratamiz.

Request dan bevosita foydalanib, body ni `bytes` sifatida olamiz. Şunda FastAPI uni JSON sifatida öqişga urinmaydi.

Kodimizda avval YAML ni öqiymiz, keyin öşa Pydantic modeli bilan ma’lumotni tekşiramiz:

{* ../../docs_src/path_operation_advanced_configuration/tutorial007.py hl[24:31] *}

/// tip | Maslahat

Bu yerda bitta Pydantic modelidan ikki marta foydalandik.

Validation ni istalgan boşqa usul bilan ham ötkazsa böladi.

///
