# OpenAPI da qöşimça response lar { #additional-responses-in-openapi }

/// warning | Ogohlantiriş

Bu murakkabroq mavzu.

**FastAPI** ni endi örganayotgan bölsangiz, hozirça bu sozlamalar kerak bölmasligi mumkin.

///

Qöşimça javoblar uçun alohida status code, media type, tavsif va boşqa ma’lumotlarni e’lon qiliş mumkin.

Ular OpenAPI schema ga qöşiladi va API hujjatlarida ham körinadi.

Bunday javobni qaytarişda `JSONResponse` kabi `Response` obyektini kerakli status code va mazmun bilan özingiz yaratib, bevosita qaytaring.

## `model` bilan qöşimça response e’lon qiliş { #additional-response-with-model }

*Path operation decorator* ga `responses` parametrini berişingiz mumkin.

U `dict` qabul qiladi. Kalitlar har bir response ning status code qiymati (masalan, `200`), qiymatlar esa javob haqidagi ma’lumotlarni saqlovçi içki `dict` lar.

Har bir şunday `dict` da `response_model` ga öxşaş vazifa bajaruvçi `model` kaliti bölişi mumkin. Qiymati — Pydantic modeli.

**FastAPI** modeldan JSON Schema yaratib, OpenAPI ning tegişli qismiga joylaydi.

Masalan, `404` status code va `Message` Pydantic modeli bilan yana bitta response e’lon qiliş uçun:

{* ../../docs_src/additional_responses/tutorial001.py hl[18,22] *}

/// note | Eslatma

Bu holatda `JSONResponse` ni bevosita qaytariş kerak.

///

/// note | Eslatma

`model` kaliti OpenAPI tarkibiga kirmaydi.

**FastAPI** undagi Pydantic modelidan JSON Schema yaratib, kerakli joyga qöyadi.

Schema quyidagi tartibda joylaşadi:

* `content` kalitining qiymati JSON obyektidir (`dict`). Unda:
    * Media type, masalan, `application/json`, kalit sifatida keladi. Uning qiymati içida:
        * `schema` kaliti modeldan olingan JSON Schema ni bildiradi.
            * **FastAPI** bu joyga butun schema ni köçirmaydi. OpenAPI ning boşqa joyidagi umumiy JSON Schema ga havola qöşadi. Şu yöl bilan boşqa ilovalar va client lar bu schema dan bevosita foydalana oladi, kod yaratuvçi vositalar ham undan samaraliroq foydalanadi.

///

Bu *path operation* uçun OpenAPI da quyidagi response lar yaratiladi:

```JSON hl_lines="3-12"
{
    "responses": {
        "404": {
            "description": "Additional Response",
            "content": {
                "application/json": {
                    "schema": {
                        "$ref": "#/components/schemas/Message"
                    }
                }
            }
        },
        "200": {
            "description": "Successful Response",
            "content": {
                "application/json": {
                    "schema": {
                        "$ref": "#/components/schemas/Item"
                    }
                }
            }
        },
        "422": {
            "description": "Validation Error",
            "content": {
                "application/json": {
                    "schema": {
                        "$ref": "#/components/schemas/HTTPValidationError"
                    }
                }
            }
        }
    }
}
```

Schema larning özi OpenAPI hujjatining boşqa qismida joylaşgan:

```JSON hl_lines="4-16"
{
    "components": {
        "schemas": {
            "Message": {
                "title": "Message",
                "required": [
                    "message"
                ],
                "type": "object",
                "properties": {
                    "message": {
                        "title": "Message",
                        "type": "string"
                    }
                }
            },
            "Item": {
                "title": "Item",
                "required": [
                    "id",
                    "value"
                ],
                "type": "object",
                "properties": {
                    "id": {
                        "title": "Id",
                        "type": "string"
                    },
                    "value": {
                        "title": "Value",
                        "type": "string"
                    }
                }
            },
            "ValidationError": {
                "title": "ValidationError",
                "required": [
                    "loc",
                    "msg",
                    "type"
                ],
                "type": "object",
                "properties": {
                    "loc": {
                        "title": "Location",
                        "type": "array",
                        "items": {
                            "type": "string"
                        }
                    },
                    "msg": {
                        "title": "Message",
                        "type": "string"
                    },
                    "type": {
                        "title": "Error Type",
                        "type": "string"
                    }
                }
            },
            "HTTPValidationError": {
                "title": "HTTPValidationError",
                "type": "object",
                "properties": {
                    "detail": {
                        "title": "Detail",
                        "type": "array",
                        "items": {
                            "$ref": "#/components/schemas/ValidationError"
                        }
                    }
                }
            }
        }
    }
}
```

## Asosiy response uçun qöşimça media type { #additional-media-types-for-the-main-response }

Ayni `responses` parametri yordamida bitta asosiy response uçun turli media type larni qöşa olasiz.

Masalan, `image/png` media type ni qöşib, *path operation* ham `application/json` bilan JSON obyektini, ham PNG rasmni qaytara olişini körsating:

{* ../../docs_src/additional_responses/tutorial002.py hl[17:22,26] *}

/// note | Eslatma

Rasmni bevosita `FileResponse` orqali qaytariş kerakligiga e’tibor bering.

///

/// note | Eslatma

`responses` da alohida media type körsatmasangiz, FastAPI asosiy response class ning media type qiymatini oladi. Standart qiymat `application/json`.

Öz response class ingizning media type qiymati `None` bölsa, modelga ega har bir qöşimça javob uçun FastAPI `application/json` dan foydalanadi.

///

## Ma’lumotlarni birlaştiriş { #combining-information }

Javob haqidagi ma’lumotni bir neçta joydan, masalan, `response_model`, `status_code` va `responses` parametrlaridan birlaştiriş mumkin.

`response_model` e’lon qilib, standart `200` ni qoldiring yoki kerakli status code ni tanlang. Söng `responses` içida öşa javob uçun qöşimça OpenAPI ma’lumotini bering.

**FastAPI** `responses` dagi ma’lumotni saqlab, modelingizning JSON Schema tavsifi bilan birlaştiradi.

Masalan, `404` javobi uçun Pydantic modelini va öz `description` tavsifingizni beriş mumkin.

`200` javobi esa `response_model` hamda özingiz yozgan `example` ni işlatişi mumkin:

{* ../../docs_src/additional_responses/tutorial003.py hl[20:31] *}

Hammasi birlaştirilib OpenAPI ga qöşiladi va hujjatlarda körinadi:

<img src="/img/tutorial/additional-responses/image01.png">

## Tayyor javoblarni maxsus javoblar bilan birlaştiriş { #combine-predefined-responses-and-custom-ones }

Bir neçta *path operation* uçun umumiy javoblar bölişi mumkin. Ularga har bir *path operation* ning öziga xos javoblarini ham qöşmoqçisiz.

Bunda Python da `**dict_to_unpack` yordamida `dict` ni oçiş (*unpacking*) usulidan foydalaning:

```Python
old_dict = {
    "old key": "old value",
    "second old key": "second old value",
}
new_dict = {**old_dict, "new key": "new value"}
```

`new_dict` içida `old_dict` dagi barça kalit-qiymat juftliklari va yana bitta yangi juftlik böladi:

```Python
{
    "old key": "old value",
    "second old key": "second old value",
    "new key": "new value",
}
```

Şu yöl bilan oldindan belgilangan javoblarni turli *path operation* larda qayta işlatib, öz javoblaringiz bilan birlaştira olasiz.

Masalan:

{* ../../docs_src/additional_responses/tutorial004.py hl[11:15,24] *}

## OpenAPI response lari haqida batafsil { #more-information-about-openapi-responses }

Javob tavsifiga aynan nimalarni qöşiş mumkinligini OpenAPI spetsifikatsiyasining quyidagi bölimlarida köring:

* [OpenAPI Responses Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md#responses-object) — uning tarkibida `Response Object` bor.
* [OpenAPI Response Object](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md#response-object) — bu yerdagi maydonlarni `responses` parametridagi har bir javobga bevosita qöşiş mumkin. Jumladan, `description`, `headers`, `content` (turli media type va JSON Schema şu yerda belgilanadi) va `links`.
