# Dependency lar { #dependencies }

**FastAPI** da imkoniyatlari keng va tuşunarli **<dfn title="components, resources, providers, services va injectables atamalari ham uçraydi">Dependency Injection</dfn>** tizimi bor.

Undan foydalaniş oson. Istalgan dasturçi uning yordamida boşqa komponentlarni **FastAPI** bilan boğlay oladi.

## Dependency Injection nima? { #what-is-dependency-injection }

Dasturlaşda **Dependency Injection** kodga (bu yerda *path operation function* ga) işlaşi uçun nimalar kerakligini e’lon qiliş imkonini beradi. Şu kerakli narsalar *dependency* deyiladi.

Tizim (bu yerda **FastAPI**) kerakli qiymatlarni tayyorlab, kodingizga uzatadi. “Injection” sözi aynan şu uzatişni anglatadi.

Masalan, quyidagi vazifalarda qöl keladi:

* Umumiy mantiqni bir neçta joyda qayta işlatiş.
* Ma’lumotlar bazasiga ulanişdan birgalikda foydalaniş.
* Xavfsizlik, authentication va rollarga qöyilgan talablarni tekşiriş.
* Va yana köp boşqa vazifalar.

Bunda bir xil kodni qayta-qayta yozişga hojat qolmaydi.

## Birinçi qadamlar { #first-steps }

Juda oddiy misoldan boşlaymiz. Hozirça uning amaliy foydasi katta emas.

Evaziga **Dependency Injection** qanday işlaşini aniq körib olamiz.

### Dependency yaratiş { #create-a-dependency-or-dependable }

Avval dependency ning özini yozaylik.

U oddiy funksiya. *Path operation function* qabul qiladigan istalgan parametrni bu funksiya ham qabul qila oladi:

{* ../../docs_src/dependencies/tutorial001.py hl[8:9] *}

Tayyor.

Atigi **ikki qator**.

Funksiyaning tuzilişi *path operation function* bilan bir xil.

Uni decorator yozilmagan (masalan, `@app.get("/some-path")` siz) *path operation function* deb tasavvur qilişingiz mumkin.

Istalgan qiymatni qaytarişi mumkin.

Misolimizdagi dependency quyidagi parametrlarni kutadi:

* Ixtiyoriy `q` query parameter, tipi `str`.
* Ixtiyoriy `skip` query parameter, tipi `int`, standart qiymati `0`.
* Ixtiyoriy `limit` query parameter, tipi `int`, standart qiymati `100`.

Söng bu qiymatlarni bitta `dict` ga joylab qaytaradi.

/// note | Eslatma

FastAPI 0.95.0 versiyasidan boşlab `Annotated` ni qöllaydi va uni işlatişni tavsiya qiladi.

Eskiroq versiyada `Annotated` bilan yozilgan kod xato berişi mumkin.

`Annotated` ni işlatişdan avval [FastAPI versiyasini](../../deployment/versions.md#upgrading-the-fastapi-versions) kamida 0.95.1 ga yangilang.

///

### `Depends` ni import qiliş { #import-depends }

{* ../../docs_src/dependencies/tutorial001.py hl[3] *}

### Dependency ni undan foydalanadigan funksiyada e’lon qiliş { #declare-the-dependency-in-the-dependant }

*Path operation function* parametrlarida `Body`, `Query` va boşqalarni qanday körsatgan bölsangiz, yangi parametr uçun `Depends` ni ham şunday körsating:

{* ../../docs_src/dependencies/tutorial001.py hl[13,18] *}

Funksiya parametrlarida `Depends` ham `Body` va `Query` kabi yoziladi, lekin vazifasi boşqa.

`Depends` ga bitta argument berasiz.

Bu argument funksiya kabi çaqirila oladigan obyekt bölişi kerak.

Funksiyani **özingiz çaqirmang** (oxiriga qavs qöymang). Uning özini `Depends()` ga argument sifatida bering.

U *path operation function* kabi parametrlar qabul qiladi.

/// tip | Maslahat

Keyingi bobda funksiyadan taşqari yana qaysi obyektlar dependency böla olişini körib çiqamiz.

///

Har bir yangi request kelganda **FastAPI**:

* Dependency funksiyasini tegişli argumentlar bilan çaqiradi.
* Funksiya qaytargan natijani oladi.
* Uni *path operation function* parametriga uzatadi.

```mermaid
graph TB

common_parameters(["common_parameters"])
read_items["/items/"]
read_users["/users/"]

common_parameters --> read_items
common_parameters --> read_users
```

Şu tariqa umumiy kodni bir marta yozasiz, **FastAPI** uni kerakli *path operation* uçun çaqiradi.

/// tip | Maslahat

Buning uçun maxsus class yaratib, uni **FastAPI** da alohida röyxatga ötkaziş talab qilinmaydi.

Uni `Depends` ga beriş kifoya. Qolganini **FastAPI** bajaradi.

///

## `Annotated` orqali dependency ni qayta işlatiş { #share-annotated-dependencies }

Yuqoridagi misollarda ozgina **kod takrori** bor.

Har safar `common_parameters()` kerak bölganda type annotation va `Depends()` bilan butun parametrni yozişga töğri keladi:

```Python
commons: Annotated[dict, Depends(common_parameters)]
```

`Annotated` dan foydalanganimiz uçun uning qiymatini bitta özgaruvçiga berib, bir neçta joyda qayta işlatamiz:

{* ../../docs_src/dependencies/tutorial001_02.py hl[12,16,21] *}

/// tip | Maslahat

Bu standart Python imkoniyati — *type alias*. U **FastAPI** ga xos emas.

**FastAPI** Python standartlariga, jumladan `Annotated` ga tayangani uçun kodda bu usuldan foydalana olasiz. 😎

///

Dependency odatdagidek işlaydi. Eng qulay tomoni — **tip haqidagi ma’lumot saqlanadi**. Muharrir **autocompletion**, kod qatorida xatolarni körsatiş va boşqa imkoniyatlarni taqdim etaveradi. `mypy` kabi vositalar ham tipni taniydi.

Bu **katta loyihada**, ayni **dependency lar** köplab ***path operation* larda** qayta işlatilganda ayniqsa qulay.

## `async` qaçon kerak? { #to-async-or-not-to-async }

Dependency ni ham *path operation function* kabi **FastAPI** çaqiradi. Şuning uçun funksiya e’lon qiliş qoidalari bir xil.

`async def` ham, oddiy `def` ham böla oladi.

Oddiy `def` bilan yozilgan *path operation function* da `async def` dependency dan yoki aksinça, `async def` funksiyada `def` dependency dan foydalanişingiz mumkin.

Ikkala holatni ham **FastAPI** özi boşqaradi.

/// note | Eslatma

Ikkilanayotgan bölsangiz, `async` va `await` haqidagi [“Vaqtingiz kammi?”](../../async.md#in-a-hurry) bölimini öqing.

///

## OpenAPI bilan integratsiya { #integrated-with-openapi }

Dependency va uning sub-dependency larida e’lon qilingan barça request parametrlari, tekşiruvlar va talablar umumiy OpenAPI schema tarkibiga kiradi.

Natijada interaktiv hujjatlar dependency haqidagi ma’lumotni ham körsatadi:

<img src="/img/tutorial/dependencies/image01.png">

## Qanday işlaydi? { #simple-usage }

*Path operation function* muayyan *path* va *operation* mos kelganda bajariladi. **FastAPI** request dan kerakli ma’lumotlarni ajratib, funksiyani töğri argumentlar bilan çaqiradi.

Aksariyat web framework lar ham şu tamoyilda işlaydi.

Bu funksiyalarni bevosita özingiz çaqirmaysiz. Ularni framework (bu yerda **FastAPI**) çaqiradi.

Dependency Injection yordamida *path operation function* dan oldin yana nima bajarilişi kerakligini **FastAPI** ga bildirasiz. **FastAPI** uni bajarib, natijasini funksiyaga uzatadi.

Dependency injection bilan boğliq quyidagi atamalar ham uçraydi:

* resources
* providers
* services
* injectables
* components

## **FastAPI** plug-in lari { #fastapi-plug-ins }

**Dependency Injection** yordamida integratsiya va plug-in lar yaratiş mumkin. Buning uçun **alohida plug-in yaratiş şart ham emas**. Dependency yordamida *path operation function* bilan istalgança integratsiya va özaro aloqani e’lon qila olasiz.

Dependency yoziş oson. Kerakli Python paketini import qilib, uni bir-ikki qator kod bilan API funksiyasiga ulaysiz.

Keyingi boblarda buni relyatsion va NoSQL ma’lumotlar bazalari, xavfsizlik va boşqa mavzular misolida körasiz.

## **FastAPI** nimalar bilan işlaydi? { #fastapi-compatibility }

Dependency injection tizimining soddaligi tufayli **FastAPI** quyidagilar bilan birga işlay oladi:

* barça relyatsion ma’lumotlar bazalari
* NoSQL ma’lumotlar bazalari
* taşqi paketlar
* taşqi API lar
* authentication va authorization tizimlari
* API dan foydalanişni kuzatuvçi tizimlar
* response ga ma’lumot qöşuvçi tizimlar
* va boşqalar

## Sodda va imkoniyatlari keng { #simple-and-powerful }

Ierarxik dependency injection tizimini e’lon qiliş ham, işlatiş ham oson. Imkoniyatlari esa keng.

Har bir dependency öziga kerakli dependency larni e’lon qila oladi.

Natijada dependency lar daraxti hosil böladi. **Dependency Injection** tizimi daraxtdagi barça dependency va sub-dependency larni bajaradi va har bir bosqiçga kerakli natijani uzatadi.

Masalan, API da törtta endpoint (*path operation*) bor deylik:

* `/items/public/`
* `/items/private/`
* `/users/{user_id}/activate`
* `/items/pro/`

Faqat dependency va sub-dependency lar orqali har biriga alohida ruxsat talabini qöya olasiz:

```mermaid
graph TB

current_user(["current_user"])
active_user(["active_user"])
admin_user(["admin_user"])
paying_user(["paying_user"])

public["/items/public/"]
private["/items/private/"]
activate_user["/users/{user_id}/activate"]
pro_items["/items/pro/"]

current_user --> active_user
active_user --> admin_user
active_user --> paying_user

current_user --> public
active_user --> private
admin_user --> activate_user
paying_user --> pro_items
```

## **OpenAPI** bilan integratsiya { #integrated-with-openapi_1 }

Dependency da talab e’lon qilinganda *path operation* ga tegişli parametrlar, tekşiruvlar va boşqa ma’lumotlar ham qöşiladi.

**FastAPI** bularni OpenAPI schema tarkibiga kiritadi va interaktiv hujjatlarda körsatadi.
