# Request body maydonlari { #body-fields }

*Path operation function* parametrlariga `Query`, `Path` va `Body` yordamida validation şartlari va metadata qöşasiz. Pydantic modelidagi maydonlar uçun esa Pydantic tarkibidagi `Field` ni işlating.

## `Field` ni import qiliş { #import-field }

Avval uni import qiling:

{* ../../docs_src/body_fields/tutorial001.py hl[4] *}


/// warning | Ogohlantiriş

`Query`, `Path`, `Body` va boşqalar `fastapi` paketidan import qilinadi. `Field` esa bevosita `pydantic` tarkibida.

///

## Model atributlarini e’lon qiliş { #declare-model-attributes }

Endi model atributlarini e’lon qilişda `Field` dan foydalaning:

{* ../../docs_src/body_fields/tutorial001.py hl[11:14] *}

`Field` ham `Query`, `Path` va `Body` kabi işlaydi va ulardagi parametrlarni qabul qiladi.

/// note | Texnik tafsilotlar

`Query`, `Path` va keyinroq uçraydigan yana bir qança funksiya `Param` dan meros olgan classlar obyektini yaratadi. `Param` ning özi Pydantic tarkibidagi `FieldInfo` dan meros oladi.

Pydantic tarkibidagi `Field` ham `FieldInfo` obyektini qaytaradi.

`Body` esa bevosita `FieldInfo` dan meros olgan class obyektini qaytaradi. Keyinroq `Body` dan meros oladigan classlar bilan ham tanişasiz.

Yodda tuting, `fastapi` paketidan import qilinadigan `Query`, `Path` va boşqalar aslida maxsus class obyektlarini qaytaradigan funksiyalardir.

///

/// tip | Maslahat

Model atributi tipi, standart qiymati va `Field` bilan e’lon qilinadi. Bu *path operation function* parametrining tuzilişiga öxşaydi, faqat `Path`, `Query` yoki `Body` örnida `Field` turadi.

///

## Qöşimça ma’lumot beriş { #add-extra-information }

`Field`, `Query`, `Body` va şunga öxşaş funksiyalarga `json_schema_extra` orqali qöşimça ma’lumot bering. U yaratilgan JSON Schema tarkibiga kiradi.

Hujjatlarning misol qiymatlarini e’lon qiliş haqidagi bölimida bu usul bilan batafsil tanişasiz.

/// warning | Ogohlantiriş

`json_schema_extra` da berilgan qöşimça kalitlar ilovangizning OpenAPI schema tarkibiga ham kiradi.
Bu kalitlar OpenAPI spetsifikatsiyasiga kirmasligi mumkin. Şuning uçun ayrim vositalar, masalan [OpenAPI validator](https://validator.swagger.io/), yaratilgan schema bilan işlamasligi mumkin.

///

## Xulosa { #recap }

Pydantic modelining atributlariga qöşimça validation şartlari va metadata beriş uçun `Field` dan foydalaning.

`json_schema_extra` orqali JSON Schema uçun qöşimça metadata ham beriş mumkin.
