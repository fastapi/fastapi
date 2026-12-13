# Ma’lumotni oqim tarzida yuboriş { #stream-data }

Agar yuboriladigan ma’lumotni JSON sifatida ifodalaş mumkin bölsa, [JSON Lines orqali oqim yuboriş](../tutorial/stream-json-lines.md) bölimiga qarang.

Bu yerda **ikkilik ma’lumot** yoki matnni bevosita oqim tarzida yuborişni körib çiqamiz.

/// note | Eslatma

Bu imkoniyat FastAPI 0.134.0 da qöşilgan.

///

## Qayerda qöl keladi? { #use-cases }

Masalan, **AI LLM** xizmati yaratgan matn parçalarini tayyor bölişi bilan uzatiş mumkin.

**Yirik ikkilik fayllarni** ham butunlay xotiraga yuklamasdan, har bir bölagini öqigan zahoti yubora olasiz.

Şu usul bilan **video** yoki **audio** ham uzatiladi. Hatto uni jarayon davomida yaratib, tayyor qismini yuborib boriş mumkin.

## `yield` bilan `StreamingResponse` { #a-streamingresponse-with-yield }

*Path operation function* uçun `response_class=StreamingResponse` deb e’lon qilsangiz, `yield` orqali har bir bölakni navbati bilan yubora olasiz.

{* ../../docs_src/stream_data/tutorial001.py ln[1:23] hl[20,23] *}

FastAPI har bir bölakni öz holiça `StreamingResponse` ga uzatadi. Uni JSON yoki boşqa formatga ötkazişga urinmaydi.

### Oddiy *path operation function* { #non-async-path-operation-functions }

`async` siz oddiy `def` funksiyasida ham `yield` xuddi şunday işlaydi.

{* ../../docs_src/stream_data/tutorial001.py ln[26:29] hl[27] *}

### Type annotation siz { #no-annotation }

Ikkilik ma’lumotni oqim tarzida yuborişda return type annotation yoziş şart emas.

FastAPI bu holatda Pydantic orqali ma’lumotni JSON ga ötkazmaydi va boşqaça serialization ham qilmaydi. Type annotation faqat kod muharriri va vositalaringiz uçun xizmat qiladi.

{* ../../docs_src/stream_data/tutorial001.py ln[32:35] hl[33] *}

`StreamingResponse` bilan yuboriladigan baytlarni özingizga kerakli körinişda tayyorlaş va kodlaşda **erkinlik ham, mas’uliyat ham** sizda. Bu type annotation ga boğliq emas. 🤓

### Baytlarni oqim tarzida yuboriş { #stream-bytes }

Keng tarqalgan holatlardan biri — matn örniga `bytes` yuboriş. Buni ham xuddi şunday bajarasiz.

{* ../../docs_src/stream_data/tutorial001.py ln[44:47] hl[47] *}

## Öz `PNGStreamingResponse` class ingiz { #a-custom-pngstreamingresponse }

Yuqoridagi misollarda baytlar yuborildi, lekin javobda `Content-Type` header yöq edi. Şu sababli client ma’lumot qaysi tipda ekanini bilmadi.

`StreamingResponse` dan meros oladigan class yaratib, `Content-Type` ni yuboriladigan ma’lumotga mos qilib belgilaş mumkin.

Masalan, `media_type` atributi orqali `Content-Type` ni `image/png` qiladigan `PNGStreamingResponse` yarating:

{* ../../docs_src/stream_data/tutorial002.py ln[6,19:20] hl[20] *}

Keyin *path operation function* da yangi class ni `response_class=PNGStreamingResponse` deb körsating:

{* ../../docs_src/stream_data/tutorial002.py ln[23:27] hl[23] *}

### Faylni xotirada ifodalaş { #simulate-a-file }

Misolda fayl örniga `io.BytesIO` dan foydalanyapmiz. Bu xotirada saqlanadigan, ammo fayldagi kabi interfeysni beradigan obyekt.

Masalan, faylni aylanib öqigandek, bu obyekt tarkibini ham ketma-ket öqisa böladi.

{* ../../docs_src/stream_data/tutorial002.py ln[1:27] hl[3,12:13,25] *}

/// note | Texnik tafsilotlar

Qolgan ikki özgaruvçi — `image_base64` va `binary_image`. Birinçisida rasm Base64 körinişida, ikkinçisida öşa rasm baytlarga ötkazilgan. Baytlar `io.BytesIO` ga uzatiladi.

Maqsad — misolni bitta faylda saqlaş, toki uni öz holiça köçirib işga tuşira oling. 🥚

///

`with` bloki generator funksiya (`yield` bor funksiya) işini tugatgaç, ya’ni javobni yuboriş yakunlangaç, faylga öxşaş obyekt yopilişini ta’minlaydi.

Aynan bu misolda obyekt xotirada (`io.BytesIO`) bölgani uçun buning ahamiyati unça katta emas. Haqiqiy fayl bilan işlaganda esa undan foydalaniş tugagandan söng uni yopiş muhim.

### Fayllar va async { #files-and-async }

Odatda faylga öxşaş obyektlar async va await bilan bevosita işlamaydi.

Masalan, ularda `await file.read()` yoki `async for chunk in file` imkoniyati bölmasligi mumkin.

Disk yoki tarmoqdan öqiş köpinça blocking operation hisoblanadi. Bu event loop ni töxtatib qöyişi mumkin.

/// note | Eslatma

Yuqoridagi misol bundan mustasno. `io.BytesIO` allaqaçon xotirada, uni öqişda disk yoki tarmoq kutilmaydi.

Biroq haqiqiy fayl yoki faylga öxşaş obyektni öqiş köp holatda kutişga majbur qiladi.

///

Event loop töxtab qolmasligi uçun *path operation function* ni `async def` örniga oddiy `def` bilan yozing. Şunda FastAPI uni thread pool worker içida işga tuşiradi va asosiy loop erkin qoladi.

{* ../../docs_src/stream_data/tutorial002.py ln[30:34] hl[31] *}

/// tip | Maslahat

Async funksiya içida blocking kodni yoki blocking funksiya içida async funksiyani çaqiriş uçun FastAPI ga qarindoş [Asyncer](https://asyncer.tiangolo.com) kutubxonasidan foydalanişingiz mumkin.

///

### `yield from` { #yield-from }

Faylga öxşaş obyektni aylanib, har bir elementni `yield` qilayotgan bölsangiz, `for` sikli örniga `yield from` yozib, elementlarni bevosita uzata olasiz.

Bu FastAPI ga xos emas, Python ning öz imkoniyati. Bilib qöygan yaxşi. 😎

{* ../../docs_src/stream_data/tutorial002.py ln[37:40] hl[40] *}
