# SDK yaratiş { #generating-sdks }

**FastAPI** **OpenAPI** spetsifikatsiyasiga asoslangan. Şu sababli uning API larini köplab vositalar taniydigan standart formatda tavsiflaş mumkin.

Bu ma’lumot asosida kodingizga mos **hujjatlar**, turli tillar uçun client kutubxonalari (<abbr title="Software Development Kits">**SDK**</abbr>), **testlar** yoki **avtomatlaştirilgan jarayonlar** yaratiş oson.

Bu qöllanmada FastAPI backend uçun **TypeScript SDK** yaratamiz.

## Oçiq kodli SDK generatorlari { #open-source-sdk-generators }

[OpenAPI Generator](https://openapi-generator.tech/) — **köplab dasturlaş tillarini** qöllaydigan va OpenAPI spetsifikatsiyangizdan SDK yarata oladigan vosita.

**TypeScript client** uçun esa [Hey API](https://heyapi.dev/) bor. U aynan TypeScript ekotizimi bilan qulay işlaşga möljallangan.

[OpenAPI.Tools](https://openapi.tools/categories/sdk-generators) katalogida boşqa SDK generatorlari ham keltirilgan.

/// tip | Maslahat

FastAPI avtomatik ravişda **OpenAPI 3.1** spetsifikatsiyasini yaratadi. Tanlagan vositangiz şu versiyani qöllaşi kerak.

///

## TypeScript SDK yaratiş { #create-a-typescript-sdk }

Oddiy FastAPI ilovasidan boşlaymiz:

{* ../../docs_src/generate_clients/tutorial001.py hl[7:9,12:13,16:17,21] *}

*Path operation* lar request va response da yuboriladigan ma’lumotni `Item` va `ResponseMessage` modellari bilan belgilaydi.

### API hujjatlari { #api-docs }

`/docs` manzilida request bilan yuboriladigan va response da olinadigan ma’lumotning **schema** larini körasiz:

<img src="/img/tutorial/generate-clients/image01.png">

Ular ilovada model orqali e’lon qilingani uçun şu yerda körinadi.

Ilovaning **OpenAPI schema** si mazkur ma’lumotni saqlaydi va API hujjatlari uni aks ettiradi.

Aynan modellardan olingan şu OpenAPI ma’lumoti bilan **client kodini yaratiş** mumkin.

### Hey API { #hey-api }

Modelli FastAPI ilovasi tayyor bölgaç, Hey API yordamida TypeScript client yaratamiz. Eng tez yöl — npx ni işlatiş.

```sh
npx @hey-api/openapi-ts -i http://localhost:8000/openapi.json -o src/client
```

Buyruq `./src/client` içida TypeScript SDK yaratadi.

Hey API saytida [`@hey-api/openapi-ts` ni örnatiş](https://heyapi.dev/openapi-ts/get-started) va [yaratiladigan fayllar](https://heyapi.dev/openapi-ts/output) haqida öqişingiz mumkin.

### SDK dan foydalaniş { #using-the-sdk }

Endi client kodini import qilib işlating. Misolda muharrir method nomlarini yozayotganda autocompletion taklif qilişiga e’tibor bering:

<img src="/img/tutorial/generate-clients/image02.png">

Yuboriladigan ma’lumotni (payload) yozayotganda ham takliflar çiqadi:

<img src="/img/tutorial/generate-clients/image03.png">

/// tip | Maslahat

`name` va `price` takliflari FastAPI ilovasidagi `Item` modelining maydonlariga mos keladi.

///

Yuborayotgan ma’lumotingizdagi xato kod satrining özida körinadi:

<img src="/img/tutorial/generate-clients/image04.png">

Response obyekti bilan işlaganda ham autocompletion bor:

<img src="/img/tutorial/generate-clients/image05.png">

## Tag işlatadigan FastAPI ilovasi { #fastapi-app-with-tags }

Ilova kattalaşgan sari *path operation* larni guruhlarga ajratiş uçun tag lardan foydalaniş qulay.

Masalan, **items** va **users** bölimlarini alohida tag lar bilan belgilay olasiz:

{* ../../docs_src/generate_clients/tutorial002.py hl[21,26,34] *}

### Tag lar asosida TypeScript client yaratiş { #generate-a-typescript-client-with-tags }

FastAPI ilovasidagi tag lardan client yaratsangiz, uning kodi ham odatda öşa tag lar böyiça ajratiladi.

Şunda client kodidagi method lar tegişli guruhda tartib bilan joylaşadi:

<img src="/img/tutorial/generate-clients/image06.png">

Bu misolda ikkita guruh bor:

* `ItemsService`
* `UsersService`

### Client method larining nomlari { #client-method-names }

Hozirça yaratilgan `createItemItemsPost` kabi nomlar unça qulay emas:

```TypeScript
ItemsService.createItemItemsPost({name: "Plumbus", price: 5})
```

Sababi — client generator har bir *path operation* uçun OpenAPI içidagi **operation ID** ni işlatadi.

OpenAPI barça *path operation* lar orasida har bir operation ID yagona bölişini talab qiladi. FastAPI buni ta’minlaş uçun **funksiya nomi**, **path** va **HTTP method/operation** ni birlaştirib ID yaratadi.

Quyida nomlarni yaxşilaymiz. 🤓

## Öz operation ID laringiz va qulayroq method nomlari { #custom-operation-ids-and-better-method-names }

Operation ID larni **yaratiş usulini özgartirib**, client dagi **method nomlarini soddalaştira** olasiz.

Bunda har bir operation ID **yagona** bölişini özingiz ta’minlaşingiz kerak.

Masalan, har bir *path operation* ga tag belgilang va operation ID ni **tag** bilan *path operation* **nomi** (funksiya nomi) dan hosil qiling.

### Yagona ID yaratuvçi funksiya { #custom-generate-unique-id-function }

FastAPI har bir *path operation* uçun **yagona ID** yaratadi. Undan **operation ID** sifatida ham, kerakli maxsus request va response modellarini nomlaşda ham foydalaniladi.

Buni bajaradigan funksiyani özgartirişingiz mumkin. U `APIRoute` ni qabul qilib, satr qaytaradi.

Quyidagi misolda birinçi tag (odatda bitta tag böladi) va *path operation* nomi, ya’ni funksiya nomi olinadi.

Şu funksiyani **FastAPI** ga `generate_unique_id_function` parametri orqali uzating:

{* ../../docs_src/generate_clients/tutorial003.py hl[6:7,10] *}

### Öz operation ID laringiz bilan TypeScript client yaratiş { #generate-a-typescript-client-with-custom-operation-ids }

Endi client ni qayta yaratsangiz, method nomlari yaxşilanganini körasiz:

<img src="/img/tutorial/generate-clients/image07.png">

Nom tag dan boşlanadi, söng funksiya nomi keladi. Endi URL path va HTTP operation haqidagi ma’lumot nomda qatnaşmaydi.

### Client generator uçun OpenAPI spetsifikatsiyasini oldindan qayta işlaş { #preprocess-the-openapi-specification-for-the-client-generator }

Yaratilgan kodda ayrim ma’lumotlar hali ham **takrorlanadi**.

`ItemsService` nomining özidan (tag dan olingan) method **items** bilan boğliqligi ravşan. Lekin method nomi ham ayni tag bilan boşlanadi. 😕

Asosiy OpenAPI da buni saqlagan ma’qul, çunki şu orqali operation ID lar **yagona** bölib qoladi.

Client ni yaratiş oldidan esa nusxadagi OpenAPI operation ID larini **özgartirib**, method nomlarini **ixçamroq** qiliş mumkin.

OpenAPI JSON ni `openapi.json` fayliga yuklab olib, quyidagi kabi script bilan **nom boşidagi tag ni olib taşlang**:

{* ../../docs_src/generate_clients/tutorial004.py *}

//// tab | Node.js

```Javascript
{!> ../../docs_src/generate_clients/tutorial004.js!}
```

////

Masalan, `items-get_items` ID si `get_items` ga aylanadi. Şunda generator soddaroq method nomlarini yaratadi.

### Oldindan tayyorlangan OpenAPI asosida TypeScript client yaratiş { #generate-a-typescript-client-with-the-preprocessed-openapi }

Natija endi `openapi.json` faylida. Generator ma’lumotni qayerdan öqişini yangilang:

```sh
npx @hey-api/openapi-ts -i ./openapi.json -o src/client
```

Client qayta yaratilganda **ixçam method nomlari**, **autocompletion** va **satrning özidagi xato xabarlari** birga işlaydi:

<img src="/img/tutorial/generate-clients/image08.png">

## Afzalliklar { #benefits }

Avtomatik yaratilgan client quyidagilar uçun **autocompletion** beradi:

* Method lar.
* Request body, query parameter va boşqa joylarda yuboriladigan ma’lumotlar.
* Response da keladigan ma’lumotlar.

Bularning barçasida **xatolar satrning özida** körinadi.

Backend kodini yangilab, frontend client ni **qayta yaratganingizda**, yangi *path operation* lar method ga aylanadi, öçirilganlari yöqoladi va boşqa özgarişlar ham yaratilgan kodga köçadi. 🤓

Şunday qilib, backend dagi özgariş client kodida **avtomatik aks etadi**. Client ni **build** qilganingizda işlatilayotgan ma’lumot tiplari **mos kelmasa**, xato çiqadi.

Şu tariqa **köp xatolarni ertaroq topasiz**. Ularni foydalanuvçi production da uçratgandan keyin sababini qidirib ötirişga hojat qolmaydi. ✨
