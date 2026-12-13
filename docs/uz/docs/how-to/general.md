# Köp uçraydigan vazifalar { #general-how-to-recipes }

Quyidagi havolalar tez-tez söraladigan savollarga javob beradigan bölimlarga olib boradi.

## Javobdagi ma’lumotni filtrlaş va xavfsizlik { #filter-data-security }

Clientga faqat siz belgilagan ma’lumotlar yuborilişi uçun [Response model va return type](../tutorial/response-model.md) bölimini öqing.

## JSON javobni tezlaştiriş { #optimize-response-performance-response-model-return-type }

JSON qaytarganda return type yoki response model dan foydalaning. Şunda JSON serialization Python orqali ötmaydi, uni Pydantic Rust kodida bajaradi. Tafsilotlar [Response model va return type](../tutorial/response-model.md) bölimida.

## OpenAPI hujjatlarida tag bilan guruhlaş { #documentation-tags-openapi }

*Path operation* larga tag qöşib, ularni hujjatlar interfeysida guruhlaş uçun [Tag sozlamalari](../tutorial/path-operation-configuration.md#tags) bölimiga qarang.

## OpenAPI hujjatlarida qisqa va töliq tavsif { #documentation-summary-and-description-openapi }

*Path operation* uçun qisqa va töliq tavsif yozib, uni hujjatlar interfeysida körsatiş uçun [Summary va description](../tutorial/path-operation-configuration.md#summary-and-description) bölimini öqing.

## OpenAPI hujjatlarida response tavsifi { #documentation-response-description-openapi }

Hujjatlar interfeysida körinadigan javob tavsifini belgilaş uçun [Response description](../tutorial/path-operation-configuration.md#response-description) bölimiga qarang.

## OpenAPI hujjatlarida eski *path operation* ni belgilaş { #documentation-deprecate-a-path-operation-openapi }

*Path operation* eskirganini hujjatlarda körsatiş uçun [Deprecation](../tutorial/path-operation-configuration.md#deprecate-a-path-operation) bölimini öqing.

## Ma’lumotni JSON ga mos körinişga ötkaziş { #convert-any-data-to-json-compatible }

Buning uçun [JSON compatible encoder](../tutorial/encoder.md) bölimiga qarang.

## OpenAPI metadata va hujjatlar { #openapi-metadata-docs }

OpenAPI schema tarkibiga litsenziya, versiya, aloqa ma’lumotlari va boşqa metadata qöşiş uçun [Metadata va hujjat manzillari](../tutorial/metadata.md) bölimini öqing.

## OpenAPI manzilini özgartiriş { #openapi-custom-url }

OpenAPI URL manzilini özgartiriş yoki olib taşlaş uçun [OpenAPI URL sozlamasi](../tutorial/metadata.md#openapi-url) bölimiga qarang.

## API hujjatlarining manzillari { #openapi-docs-urls }

Avtomatik yaratiladigan hujjat interfeyslarining manzilini özgartiriş uçun [Hujjat manzillari](../tutorial/metadata.md#docs-urls) bölimini öqing.
