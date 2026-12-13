# Xavfsizlik: birinçi qadamlar { #security-first-steps }

Deylik, **backend** API bir domenda joylaşgan.

**Frontend** esa boşqa domenda, öşa domenning boşqa path qismida yoki mobil ilovada işlaydi.

Frontend backend ga **foydalanuvçi nomi** va **parol** bilan kirişini xohlaysiz.

Buni **FastAPI** va **OAuth2** yordamida amalga oşira olamiz.

Kerakli bir-ikki qoidani topiş uçun butun spetsifikatsiyani öqib çiqişga vaqt sarflaş şart emas.

Xavfsizlikni sozlaşda **FastAPI** taqdim etadigan vositalardan foydalanamiz.

## Natija qanday körinadi? { #how-it-looks }

Avval kodni işga tuşirib, natijani köraylik. Keyin uning qanday işlaşini tuşuntiramiz.

## `main.py` yaratiş { #create-main-py }

Misolni `main.py` fayliga köçiring:

{* ../../docs_src/security/tutorial001.py *}

## Işga tuşiriş { #run-it }

/// note | Eslatma

`uv add "fastapi[standard]"` buyruği bilan **FastAPI** örnatilganda [`python-multipart`](https://github.com/Kludex/python-multipart) ham avtomatik örnatiladi.

Faqat `uv add fastapi` buyruğini bajarsangiz, `python-multipart` standart paketlar qatoriga kirmaydi.

Uni loyihangizga alohida qöşiş uçun:

```console
$ uv add python-multipart
```

Sababi — **OAuth2** `username` va `password` ni yuborişda form data formatidan foydalanadi.

///

Misolni şu buyruq bilan işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

## Tekşiriş { #check-it }

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilidagi interaktiv hujjatlarni oçing.

Taxminan quyidagi körinişni körasiz:

<img src="/img/tutorial/security/image01.png">

/// tip | “Authorize” tugmasi

Endi sizda yangi “Authorize” tugmasi bor.

*Path operation* ning yuqori öng burçagida ham bosiş mumkin bölgan kiçik qulf belgisi bor.

///

Uni bossangiz, `username`, `password` va ixtiyoriy boşqa maydonlarni kiritiş uçun authorization form oçiladi:

<img src="/img/tutorial/security/image02.png">

/// note | Eslatma

Hozirça nima kiritsangiz ham authentication işlamaydi. Uni keyingi qadamlarda yozamiz.

///

Bu yakuniy foydalanuvçi interfeysi emas. U butun API ni interaktiv hujjatlaştiriş uçun avtomatik yaratiladigan vosita.

Undan frontend jamoasi foydalanişi mumkin. Frontend ni ham özingiz yozayotgandirsiz.

Taşqi ilovalar va tizimlar bilan işlaydiganlar ham undan foydalanadi.

Özingiz ham ilovani tekşiriş, test qiliş va xato izlaşda foydalana olasiz.

## `password` flow { #the-password-flow }

Endi orqaga qaytib, bu qismlar nimani anglatişini köraylik.

`password` flow — OAuth2 da xavfsizlik va authentication uçun belgilangan jarayonlardan biri.

OAuth2 da backend yoki API foydalanuvçini tekşiradigan serverdan mustaqil bölişi mumkin.

Bizning misolda esa API ham, authentication ham bitta **FastAPI** ilovasi içida.

Soddalaştirilgan jarayon quyidagiça:

* Foydalanuvçi frontend da `username` va `password` ni kiritib, `Enter` ni bosadi.
* Brauzerdagi frontend ularni API dagi alohida manzilga yuboradi. Bu manzil `tokenUrl="token"` bilan berilgan.
* API `username` va `password` ni tekşiradi va javobda token qaytaradi. Bu qismni hali yozmadik.
    * Token — keyinroq foydalanuvçini tekşiriş uçun işlatiladigan matnli qiymat.
    * Odatda tokenning amal qiliş muddati böladi.
        * Muddati tugagaç, foydalanuvçi qaytadan kirişi kerak.
        * Token öğirlangan holatda ham xavf çeklanganroq: odatda u abadiy işlaydigan kalit emas.
* Frontend tokenni vaqtinça saqlaydi.
* Foydalanuvçi web ilovaning boşqa bölimini oçadi.
* Frontend API dan yana ma’lumot olişi kerak.
    * Tegişli endpoint authentication talab qiladi.
    * Şu sababli frontend API ga `Authorization` header yuboradi. Qiymati `Bearer ` bilan boşlanadi, keyin token keladi.
    * Token `foobar` bölsa, `Authorization` header qiymati `Bearer foobar` böladi.

## **FastAPI** da `OAuth2PasswordBearer` { #fastapis-oauth2passwordbearer }

Bu xavfsizlik imkoniyatlarini amalga oşiriş uçun **FastAPI** turli darajadagi vositalarni beradi.

Misolda **OAuth2** ning **Password** flow va **Bearer** token idan foydalanamiz. Buning uçun `OAuth2PasswordBearer` class ni işlatamiz.

/// note | Eslatma

Bearer token yagona variant emas.

Lekin u bizning misolimizga mos.

OAuth2 ni yaxşi bilib, vazifangiz uçun boşqa variant nega mosroq ekanini aniq ayta olmasangiz, köp holatda şu tanlov qulay.

Boşqa usul kerak bölsa ham, **FastAPI** uni yaratiş uçun vositalar beradi.

///

`OAuth2PasswordBearer` obyektini yaratganda `tokenUrl` parametrini beramiz. Unda client (brauzerdagi frontend) token oliş uçun `username` va `password` ni yuboradigan manzil körsatiladi.

{* ../../docs_src/security/tutorial001.py hl[8] *}

/// tip | Maslahat

Bu yerda `tokenUrl="token"` hali yaratmagan nisbiy `token` manzilini bildiradi. U `./token` bilan bir xil.

API `https://example.com/` manzilida bölsa, nisbiy URL `https://example.com/token` ga olib boradi. API `https://example.com/api/v1/` da bölsa, manzil `https://example.com/api/v1/token` böladi.

[Proxy ortida işlaş](../../advanced/behind-a-proxy.md) kabi murakkabroq sozlamalarda ham ilova töğri işlaşi uçun nisbiy URL muhim.

///

Bu parametr endpoint yoki *path operation* yaratmaydi. U client token oliş uçun `/token` manzilidan foydalanişi kerakligini e’lon qiladi. OpenAPI va interaktiv API hujjatlari şu ma’lumotni işlatadi.

Haqiqiy path operation ni ham tez orada yaratamiz.

/// note | Eslatma

Python nomlaş uslubiga könikkan bölsangiz, `token_url` örniga `tokenUrl` yozilganiga e’tibor berarsiz.

Nom OpenAPI spetsifikatsiyasidan olingan. Biror security scheme haqida batafsilroq ma’lumot izlaganda, ayni nomni köçirib qidirişingiz mumkin.

///

`oauth2_scheme` — `OAuth2PasswordBearer` obyekti. Uni funksiya kabi çaqiriş ham mumkin, ya’ni u callable.

Uni quyidagiça çaqirsa böladi:

```Python
oauth2_scheme(some, parameters)
```

Demak, uni `Depends` bilan işlatiş mumkin.

### Qanday işlatiladi? { #use-it }

Endi `oauth2_scheme` ni `Depends` ga dependency sifatida bering.

{* ../../docs_src/security/tutorial001.py hl[12] *}

Dependency qaytargan `str` qiymati *path operation function* ning `token` parametriga beriladi.

**FastAPI** şu dependency asosida OpenAPI schema va avtomatik hujjatlarda security scheme e’lon qilişni biladi.

/// note | Texnik tafsilotlar

**FastAPI** dependency sifatida berilgan `OAuth2PasswordBearer` ni taniydi, çunki u `fastapi.security.oauth2.OAuth2` dan, u esa `fastapi.security.base.SecurityBase` dan meros olgan.

OpenAPI va hujjatlar bilan işlaydigan barça xavfsizlik vositalari `SecurityBase` dan meros oladi. Şu tariqa **FastAPI** ularni OpenAPI ga qanday qöşişni biladi.

///

## U nima qiladi? { #what-it-does }

Request da `Authorization` header borligini va uning qiymati `Bearer ` dan keyin keladigan token ekanini tekşiradi. Tokenni `str` sifatida qaytaradi.

`Authorization` kelmasa yoki qiymatida `Bearer ` token bölmasa, darhol 401 (`UNAUTHORIZED`) xato javobi qaytadi.

Token yöqligini özingiz tekşirib, xato qaytarişingiz ham şart emas. Funksiyangiz bajarilayotgan bölsa, u tokenni `str` sifatida olgan böladi.

Buni interaktiv hujjatlarda hozir sinab köring:

<img src="/img/tutorial/security/image03.png">

Tokenning haqiqiyligini hali tekşirmadik. Bu hozirça birinçi qadam.

## Xulosa { #recap }

Atigi uç-tört qöşimça qator bilan dastlabki xavfsizlik tekşiruvi tayyor böldi.
