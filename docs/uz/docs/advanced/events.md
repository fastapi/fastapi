# Lifespan hodisalari { #lifespan-events }

Ilova **işga tuşayotganda**, hali **request qabul qilişni boşlamasidan oldin**, **bir marta** bajariladigan kod yozişingiz mumkin.

Ilova **töxtayotganda** ham kod bajarişi mumkin. Bu kod ilova qança request ga xizmat körsatganidan qat’i nazar, ular **qayta işlab bölingandan keyin bir marta** bajariladi.

Bir qism request larni qabul qilişdan oldin, ikkinçisi esa ularga xizmat körsatiş tugagaç bajariladi. Ikkalasi birgalikda ilovaning butun **işlaş davrini (lifespan)** qamrab oladi. Bu atama quyida yana uçraydi. 😉

Bu imkoniyat butun ilova va turli request lar **birgalikda foydalanadigan resurslarni** tayyorlaş va oxirida **böşatiş** uçun qulay. Masalan, database connection pool yaratiş yoki bitta machine learning modelini xotiraga yuklaş.

## Qayerda qöl keladi? { #use-case }

Avval bir **amaliy vazifani** olaylik, keyin yeçimini körib çiqamiz.

Deylik, request larni qayta işlaşda **machine learning modellaridan** foydalanasiz. 🤖

Turli request lar aynan bir xil modellardan foydalanadi. Har bir request yoki foydalanuvçi uçun alohida model yaratiş kerak emas.

Modelni yuklaş **ança vaqt oladi**, çunki **diskdan köp ma’lumot öqiladi**. Bu işni har bir request uçun takrorlaşni istamaysiz.

Modelni modulning yuqori darajasida yuklaş mumkin. Lekin şunda oddiy avtomatik test ham modul import qilinganda **model yuklanişini** kutadi. Hatto kodning modelga aloqasi yöq qismini tekşiriş ham **sekinlaşadi**.

Modelni kod import qilinganda emas, ilova birinçi request ni qabul qilişga tayyorlanayotganda yuklaymiz. Şunda u barça request lar uçun tayyor böladi.

## Lifespan { #lifespan }

*Startup* va *shutdown* da bajariladigan amallarni `FastAPI` ilovasining `lifespan` parametri va context manager orqali belgilaş mumkin. Context manager qanday işlaşini quyida körib çiqamiz.

Avval misolni köring, söng uning qismlarini tahlil qilamiz.

`yield` işlatadigan `lifespan()` nomli async funksiya yozamiz:

{* ../../docs_src/events/tutorial003.py hl[16,19] *}

Misolda uzoq davom etadigan *startup* amalini taqlid qilamiz: `yield` dan oldin namunaviy model funksiyasini modellar luğatiga qöşamiz. Bu kod *startup* paytida, ilova **request qabul qilişidan oldin** bajariladi.

`yield` dan keyin esa modelni olib taşlaymiz. Bu qism ilova **request larni qayta işlab bölgandan keyin**, töxtaş arafasida bajariladi. Şu tariqa xotira yoki GPU kabi resurslarni böşatiş mumkin.

/// tip | Maslahat

`shutdown` ilovani **töxtatayotganingizda** yuz beradi.

Masalan, yangi versiyani işga tuşirmoqçisiz yoki ilovani hozirça işlatib bölgansiz. 🤷

///

### Lifespan funksiyasi { #lifespan-function }

Bu `yield` qatnaşgan async funksiya ekaniga e’tibor bering. U `yield` bilan yoziladigan dependency larga juda öxşaydi.

{* ../../docs_src/events/tutorial003.py hl[14:19] *}

Funksiyaning `yield` gaça bölgan qismi ilova **işga tuşişidan oldin** bajariladi.

`yield` dan keyingi qismi esa ilova **işini yakunlagandan keyin** bajariladi.

### Async context manager { #async-context-manager }

Funksiya ustiga `@asynccontextmanager` decorator i qöyilgan.

Şu decorator funksiyani **async context manager** ga aylantiradi.

{* ../../docs_src/events/tutorial003.py hl[1,13] *}

Python da **context manager** — `with` bilan işlatiş mumkin bölgan obyekt. Masalan, `open()` dan context manager sifatida foydalanasiz:

```Python
with open("file.txt") as file:
    file.read()
```

Python ning yangi versiyalarida **async context manager** ham bor. Uni `async with` bilan işlatasiz:

```Python
async with lifespan(app):
    await do_stuff()
```

Yuqoridagidek yaratilgan context manager yoki async context manager `with` blokiga kirişdan oldin `yield` gaça bölgan kodni, blokdan çiqqandan keyin esa `yield` dan keyingi kodni bajaradi.

Misolimizda context manager ni bevosita çaqirmaymiz. Uni FastAPI ga beramiz va FastAPI kerakli paytda işlatadi.

`FastAPI` ilovasining `lifespan` parametri **async context manager** qabul qiladi. Unga özimiz yozgan `lifespan` ni uzatamiz.

{* ../../docs_src/events/tutorial003.py hl[22] *}

## Muqobil event handler lar (eskirgan usul) { #alternative-events-deprecated }

/// warning | Ogohlantiriş

*Startup* va *shutdown* amallari uçun yuqorida körsatilgan `lifespan` parametri tavsiya etiladi. Uni bersangiz, alohida `startup` va `shutdown` event handler lari çaqirilmaydi. Ilova şu ikki usuldan faqat bittasini işlatadi.

Istasangiz, bu qismni ötkazib yuboring.

///

Ilova işga tuşayotganda va töxtayotganda bajariladigan kodni yozişning yana bir usuli bor edi.

Ilova boşlanişidan oldin yoki töxtayotganda çaqiriladigan event handler larni (funksiyalarni) e’lon qilişingiz mumkin.

Bu funksiyalar `async def` yoki oddiy `def` bilan yoziladi.

### `startup` hodisasi { #startup-event }

Ilova işga tuşişidan oldin bajariladigan funksiyani `"startup"` hodisasi bilan e’lon qiling:

{* ../../docs_src/events/tutorial001.py hl[8] *}

Bu misolda `startup` handler i elementlar “bazasi”ga (aslida oddiy `dict` ga) dastlabki qiymatlarni kiritadi.

Bir neçta event handler qöşiş mumkin.

Ilova barça `startup` handler lari işini tugatgunça request qabul qilişni boşlamaydi.

### `shutdown` hodisasi { #shutdown-event }

Ilova töxtayotganda bajariladigan funksiyani `"shutdown"` hodisasi bilan e’lon qiling:

{* ../../docs_src/events/tutorial002.py hl[6] *}

Misolda `shutdown` handler i `log.txt` fayliga `"Application shutdown"` qatorini yozadi.

/// note | Eslatma

`open()` funksiyasidagi `mode="a"` “append” degani: yangi qator fayl oxiriga qöşiladi va avvalgi matn saqlanib qoladi.

///

/// tip | Maslahat

Bu yerda fayl bilan işlaş uçun standart Python `open()` funksiyasidan foydalandik.

Bunda I/O, ya’ni kiriş-çiqiş amali bor: ma’lumot diskka yozilişini kutiş kerak.

Lekin `open()` `async` va `await` bilan işlamaydi.

Şuning uçun event handler ni `async def` örniga oddiy `def` bilan e’lon qilamiz.

///

### `startup` va `shutdown` amallarini birga yoziş { #startup-and-shutdown-together }

Bu amallar köpinça özaro boğliq: avval biror işni boşlaysiz, oxirida tugatasiz yoki avval resursni olasiz, oxirida böşatasiz.

Umumiy özgaruvçilari yöq ikkita alohida funksiyada buni bajariş qiyinroq. Qiymatlarni global özgaruvçida saqlaş yoki öxşaş usul qöllaşga töğri keladi.

Şu sababli yuqorida körsatilgan `lifespan` usuli tavsiya etiladi.

## Texnik tafsilotlar { #technical-details }

Qanday işlaşiga qiziquvçilar uçun bir tafsilot. 🤓

ASGI spetsifikatsiyasida bu [Lifespan Protocol](https://asgi.readthedocs.io/en/latest/specs/lifespan.html) qismidir. Unda `startup` va `shutdown` nomli hodisalar belgilangan.

/// note | Eslatma

Starlette dagi `lifespan` handler lari haqida [Starlette hujjatlarida](https://starlette.dev/lifespan/) batafsil öqing.

U yerda lifespan state ni saqlaş va kodning boşqa qismlarida undan foydalaniş ham tuşuntirilgan.

///

## Içki ilovalar { #sub-applications }

🚨 Lifespan hodisalari (startup va shutdown) faqat asosiy ilova uçun bajariladi. [Mount qilingan içki ilovalar](sub-applications.md) uçun ular avtomatik çaqirilmaydi.
