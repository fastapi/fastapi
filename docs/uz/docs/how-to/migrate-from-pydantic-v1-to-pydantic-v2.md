# Pydantic v1 dan Pydantic v2 ga ötiş { #migrate-from-pydantic-v1-to-pydantic-v2 }

Eski FastAPI ilovangiz Pydantic ning birinçi versiyasidan foydalanayotgan bölişi mumkin.

FastAPI 0.100.0 Pydantic v1 bilan ham, v2 bilan ham işlar edi. Qaysi versiya örnatilgan bölsa, öşani işlatar edi.

FastAPI 0.119.0 da v2 ga ötişni yengillaştiriş uçun Pydantic v2 tarkibidagi v1 (`pydantic.v1`) qisman qöllab-quvvatlana boşladi.

FastAPI 0.126.0 alohida örnatiladigan Pydantic v1 ni qöllab-quvvatlaşni töxtatdi, ammo `pydantic.v1` bilan yana bir muddat işladi.

FastAPI 0.128.0 da `pydantic.v1` uçun ham bu imkoniyat olib taşlandi. FastAPI ning yangi versiyalari Pydantic v2 ni talab qiladi.

/// warning | Ogohlantiriş

Pydantic jamoasi **Python 3.14** dan boşlab yangi Python versiyalarida Pydantic v1 ni qöllamaydi.

Bu `pydantic.v1` ga ham tegişli. U Python 3.14 va undan yuqori versiyalarda qöllab-quvvatlanmaydi.

Python ning eng yangi imkoniyatlarini işlatiş uçun Pydantic v2 dan foydalaning.

///

Bu qöllanmada Pydantic v1 bilan işlaydigan eski FastAPI ilovasini Pydantic v2 ga qanday köçiriş va **FastAPI 0.119.0** dagi imkoniyat orqali buni bosqiçma-bosqiç bajariş tuşuntiriladi.

## Rasmiy qöllanma { #official-guide }

Pydantic ning v1 dan v2 ga ötiş böyiça rasmiy [köçiriş qöllanmasi](https://pydantic.dev/docs/validation/latest/get-started/migration/) bor.

Unda nimalar özgargani, qiymatlar endi qanday aniqroq va qat’iyroq tekşirilişi hamda nimaga e’tibor beriş kerakligi bayon qilingan.

Farqlarni yaxşiroq tuşuniş uçun uni öqib çiqing.

## Testlar { #tests }

Ilovangiz uçun [testlar](../tutorial/testing.md) yozilganini va ular continuous integration (CI) jarayonida bajarilişini tekşiring.

Şunda yangilaşdan keyin ilova kutilganidek işlayotganini bilasiz.

## `bump-pydantic` { #bump-pydantic }

Maxsus özgartirişlarsiz oddiy Pydantic modellaridan foydalansangiz, v1 dan v2 ga ötişdagi işlarning katta qismini avtomatlaştiriş mumkin.

Buning uçun Pydantic jamoasining [`bump-pydantic`](https://github.com/pydantic/bump-pydantic) vositasidan foydalaning.

U kodning özgartirilişi kerak bölgan qismlarining aksariyatini özi yangilaydi.

Söng testlarni işga tuşiring. Hammasi işlayotgan bölsa, köçiriş tugadi. 😎

## Pydantic v2 içidagi v1 { #pydantic-v1-in-v2 }

Pydantic v2 tarkibida v1 imkoniyatlari `pydantic.v1` submodule orqali berilgan. Bu usul Python 3.13 dan keyingi versiyalarda qöllanmaydi.

Mos Python versiyasida yangi Pydantic v2 ni örnatib, eski v1 komponentlarini şu submodule dan import qila olasiz. Ular xuddi Pydantic v1 örnatilgandek işlaydi.

{* ../../docs_src/pydantic_v1_in_v2/tutorial001.py hl[1,4] *}

### FastAPI ning v2 içidagi Pydantic v1 bilan işlaşi { #fastapi-support-for-pydantic-v1-in-v2 }

/// warning | Ogohlantiriş

`pydantic.v1` modellari uçun vaqtinça yordam **FastAPI 0.119.0** da qöşildi va **FastAPI 0.128.0** da olib taşlandi. Maqsad Pydantic v2 ga ötişni yengillaştiriş edi.

FastAPI ning joriy versiyalarida ilovada `pydantic.v1` modelini işlatsangiz, xato kelib çiqadi.

Bölimning qolgan qismi faqat öşa eski versiyalarda mavjud bölgan imkoniyatni tuşuntiradi.

///

FastAPI 0.119.0 dan boşlab köçiriş davrida Pydantic v2 tarkibidagi Pydantic v1 qisman qöllanar edi.

Pydantic ni eng yangi v2 versiyasiga yangilab, import larni `pydantic.v1` ga ötkaziş köp holatda ilovani işlatib turiş uçun yetarli edi.

{* ../../docs_src/pydantic_v1_in_v2/tutorial002.py hl[2,5,15] *}

/// warning | Ogohlantiriş

Pydantic jamoasi Python 3.14 dan boşlab Pydantic v1 ni qöllamaydi. Demak, Python 3.14 va undan keyingi versiyalarda `pydantic.v1` ham qöllanmaydi.

///

### Bitta ilovada Pydantic v1 va v2 { #pydantic-v1-and-v2-on-the-same-app }

Pydantic **bir model içida** v1 va v2 ni aralaştirişni qöllamaydi. V2 modelining maydoni v1 modeli böla olmaydi va aksinça.

```mermaid
graph TB
    subgraph "❌ Not Supported"
        direction TB
        subgraph V2["Pydantic v2 Model"]
            V1Field["Pydantic v1 Model"]
        end
        subgraph V1["Pydantic v1 Model"]
            V2Field["Pydantic v2 Model"]
        end
    end

    style V2 fill:#f9fff3
    style V1 fill:#fff6f0
    style V1Field fill:#fff6f0
    style V2Field fill:#f9fff3
```

Bitta ilovada modellarning ayrimlarini Pydantic v1 bilan, boşqalarini v2 bilan **alohida** e’lon qiliş mumkin edi.

```mermaid
graph TB
    subgraph "✅ Supported"
        direction TB
        subgraph V2["Pydantic v2 Model"]
            V2Field["Pydantic v2 Model"]
        end
        subgraph V1["Pydantic v1 Model"]
            V1Field["Pydantic v1 Model"]
        end
    end

    style V2 fill:#f9fff3
    style V1 fill:#fff6f0
    style V1Field fill:#fff6f0
    style V2Field fill:#f9fff3
```

Ayrim holatlarda hatto bitta **path operation** içida ham Pydantic v1 va v2 modellarini alohida işlatiş mumkin edi:

{* ../../docs_src/pydantic_v1_in_v2/tutorial003.py hl[2:3,6,12,21:22] *}

Yuqoridagi misolda kiriş modeli Pydantic v1 bilan, çiqiş modeli esa Pydantic v2 bilan yozilgan (`response_model=ItemV2`).

### Pydantic v1 parametrlari { #pydantic-v1-parameters }

Pydantic v1 modeli bilan FastAPI ga xos `Body`, `Query`, `Form` kabi vositalarni işlatiş kerak bölsa, v2 ga töliq ötgunça ularni `fastapi.temp_pydantic_v1_params` dan import qiliş mumkin edi:

{* ../../docs_src/pydantic_v1_in_v2/tutorial004.py hl[4,18] *}

### Bosqiçma-bosqiç ötiş { #migrate-in-steps }

/// warning | Ogohlantiriş

Quyidagi usul, ya’ni bitta ilovada v1 va v2 modellarini birga işlatiş, faqat **FastAPI 0.119.0 dan 0.127.x gaça** işlaydi. **FastAPI 0.128.0** da bu imkoniyat olib taşlangan. Yangi versiyalarda **Pydantic v2** modellari talab qilinadi.

///

/// tip | Maslahat

Avval `bump-pydantic` ni sinab köring. Testlar muvaffaqiyatli ötsa va ilova işlasa, bitta buyruq bilan köçirişni tugatgan bölasiz. ✨

///

`bump-pydantic` loyihangizga mos kelmasa, yuqorida körsatilgan versiyalarda ikkala turdagi modelni bir ilovada işlatib, Pydantic v2 ga asta-sekin ötişingiz mumkin.

Avval Pydantic ni yangi v2 versiyasiga yangilang. Barça mavjud modellarning import larini `pydantic.v1` ga ötkazing.

Keyin modellarni guruh-guruh qilib Pydantic v1 dan v2 ga ötkazib boring. 🚶
