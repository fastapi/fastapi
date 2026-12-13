# GraphQL { #graphql }

**FastAPI** **ASGI** standartiga asoslangan. Şu sababli ASGI bilan mos istalgan **GraphQL** kutubxonasini unga ulaş oson.

Bir ilovaning özida oddiy FastAPI *path operation* lari va GraphQL birga işlay oladi.

/// tip | Maslahat

**GraphQL** muayyan turdagi masalalarni hal qiladi.

Odatdagi **web API** bilan soliştirganda uning **afzalliklari** ham, **kamçiliklari** ham bor.

Tanlaşdan oldin loyihangiz uçun foydasi kamçiliklarini qoplaşini baholang. 🤓

///

## GraphQL kutubxonalari { #graphql-libraries }

Quyidagi **GraphQL** kutubxonalari **ASGI** ni qöllaydi va **FastAPI** bilan işlaydi:

* [Strawberry](https://strawberry.rocks/) 🍓
    * [FastAPI bilan işlaş qöllanmasi](https://strawberry.rocks/docs/integrations/fastapi)
* [Ariadne](https://ariadnegraphql.org/)
    * [FastAPI bilan işlaş qöllanmasi](https://ariadnegraphql.org/server/Integrations/fastapi-integration)
* [Tartiflette](https://tartiflette.io/)
    * ASGI bilan ulaş uçun [Tartiflette ASGI](https://tartiflette.github.io/tartiflette-asgi/)
* [Graphene](https://graphene-python.org/)
    * [starlette-graphene3](https://github.com/ciscorn/starlette-graphene3) orqali

## Strawberry bilan GraphQL { #graphql-with-strawberry }

**GraphQL** işlatmoqçi bölsangiz, [**Strawberry**](https://strawberry.rocks/) tavsiya etiladi. Uning tuzilişi **FastAPI** ga yaqin: ikkalasi ham **type annotation** larga tayanadi.

Vazifangizga boşqa kutubxona yaxşiroq mos kelişi mumkin, lekin mendan sörasangiz, avval **Strawberry** ni sinab körişni maslahat beraman.

Mana, Strawberry ni FastAPI bilan ulaşga kiçik misol:

{* ../../docs_src/graphql_/tutorial001.py hl[3,22,25] *}

Batafsil ma’lumotni [Strawberry hujjatlaridan](https://strawberry.rocks/) topasiz.

[Strawberry va FastAPI integratsiyasi](https://strawberry.rocks/docs/integrations/fastapi) haqida ham alohida qöllanma bor.

## Starlette ning avvalgi `GraphQLApp` class i { #older-graphqlapp-from-starlette }

Starlette ning avvalgi versiyalarida [Graphene](https://graphene-python.org/) bilan işlaş uçun `GraphQLApp` class i bor edi.

Starlette da bu class eskirgan deb belgilangan. Mavjud kod undan foydalansa, [starlette-graphene3](https://github.com/ciscorn/starlette-graphene3) ga **köçiş** oson. U ayni vazifani bajaradi va **interfeysi deyarli bir xil**.

/// tip | Maslahat

GraphQL kerak bölsa, [Strawberry](https://strawberry.rocks/) ni ham körib çiqing. Unda alohida class va tiplar yaratiş örniga type annotation lardan foydalaniladi.

///

## Qöşimça ma’lumot { #learn-more }

**GraphQL** haqida [rasmiy GraphQL hujjatlarida](https://graphql.org/) batafsil öqişingiz mumkin.

Yuqoridagi havolalar har bir kutubxonaning öz hujjatlariga olib boradi.
