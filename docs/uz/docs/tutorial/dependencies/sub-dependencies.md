# Içma-iç dependency lar { #sub-dependencies }

Dependency öz navbatida **boşqa dependency larga** tayanişi mumkin.

Bunday boğlanişlar istalgança **çuqur** bölişi mumkin.

**FastAPI** ularni tegişli ketma-ketlikda bajaradi.

## Birinçi dependency { #first-dependency-dependable }

Avval boşqa funksiya foydalana oladigan birinçi dependency ni yarataylik:

{* ../../docs_src/dependencies/tutorial005.py hl[8:9] *}

Funksiya `str` tipidagi ixtiyoriy `q` query parameter ni e’lon qiladi va uning qiymatini qaytaradi.

Misol ataylab sodda olingan. Şunda e’tiborni içma-iç dependency lar qanday işlaşiga qarata olamiz.

## Ikkinçi dependency ni birinçisiga boğlaş { #second-dependency-dependable-and-dependant }

Endi özi dependency sifatida işlatiladigan, ayni paytda boşqa dependency ga tayanadigan funksiya yarating:

{* ../../docs_src/dependencies/tutorial005.py hl[13] *}

Parametrlarini körib çiqaylik:

* Bu funksiya özi dependency bölişi bilan birga boşqa dependency ni ham e’lon qiladi.
    * U `query_extractor` ga boğlangan. Şu funksiya qaytargan qiymat `q` parametriga beriladi.
* U `str` tipidagi ixtiyoriy `last_query` cookie ni ham e’lon qiladi.
    * Foydalanuvçi `q` ni bermagan bölsa, avval cookie ga saqlangan oxirgi qiymat olinadi.

## Dependency dan foydalaniş { #use-the-dependency }

Endi dependency ni quyidagiça işlatamiz:

{* ../../docs_src/dependencies/tutorial005.py hl[23] *}

/// note | Eslatma

*Path operation function* da faqat bitta dependency — `query_or_cookie_extractor` e’lon qilingan.

**FastAPI** avval `query_extractor` ni bajarib, natijasini `query_or_cookie_extractor` ga argument sifatida uzatiş kerakligini biladi.

///

```mermaid
graph TB

query_extractor(["query_extractor"])
query_or_cookie_extractor(["query_or_cookie_extractor"])

read_query["/items/"]

query_extractor --> query_or_cookie_extractor --> read_query
```

## Bitta dependency dan bir neça marta foydalaniş { #using-the-same-dependency-multiple-times }

Bitta *path operation* uçun ayni dependency bir neça marta e’lon qilinsa, masalan, bir neça dependency bitta umumiy sub-dependency ga tayansa, **FastAPI** uni har bir request davomida bir martagina çaqiradi.

Keyin natijani <dfn title="Hisoblangan qiymatni qayta hisoblamasdan işlatiş uçun saqlaydigan mexanizm">cache</dfn> da saqlaydi. Şu request doirasida qiymat kerak bölgan barça dependency larga saqlangan natijani beradi.

Ayrim hollarda bitta request içida dependency har bir bosqiçda qayta bajarilişi kerak. `Depends` ga `use_cache=False` berib, saqlangan qiymatni qöllamaslikni belgilang:

//// tab | Python

```Python hl_lines="2"
async def needy_dependency(
    fresh_value: Annotated[str, Depends(get_value, use_cache=False)],
):
    return {"fresh_value": fresh_value}
```

////

//// tab | Python non-Annotated

/// tip | Maslahat

Imkon bölsa, `Annotated` bilan yozilgan variantni tanlang.

///

```Python hl_lines="1"
async def needy_dependency(fresh_value: str = Depends(get_value, use_cache=False)):
    return {"fresh_value": fresh_value}
```

////

## Xulosa { #recap }

Atamalar murakkab tuyulsa ham, **Dependency Injection** tizimidan foydalaniş oddiy.

Dependency lar ham *path operation function* kabi yoziladigan funksiyalardir.

Şu bilan birga, istalgan çuqurlikdagi dependency grafini (daraxtini) quriş mumkin.

/// tip | Maslahat

Bunday sodda misollarda foydasi hali unça bilinmasligi mumkin.

**Xavfsizlik** bölimlarida bu usul nima uçun qulay ekanini körasiz.

Qança kodni takror yozmaslik mumkinligi ham yaqqol bilinadi.

///
