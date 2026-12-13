# Concurrency hamda async / await { #concurrency-and-async-await }

*Path operation function* yozganda `async def` qayerda kerak böladi? Buni tuşuniş uçun asynchronous kod, concurrency va parallelism qanday işlaşini körib çiqamiz.

## Vaqtingiz kammi? { #in-a-hurry }

<abbr title="Qisqaça mazmuni"><strong>Qisqasi:</strong></abbr>

Agar taşqi kutubxonaning hujjatlarida funksiyani `await` bilan çaqiriş kerak deyilsa, masalan:

```Python
results = await some_library()
```

unda bu kutubxonani işlatadigan *path operation function* ni `async def` bilan yozing:

```Python hl_lines="2"
@app.get("/")
async def read_results():
    results = await some_library()
    return results
```

/// note | Eslatma

`await` ni faqat `async def` bilan yaratilgan funksiya içida işlata olasiz.

///

---

Agar kutubxona baza, API yoki fayl tizimi kabi taşqi manba bilan işlaydigan bölsa va `await` ni qöllamasa (köp baza kutubxonalarida şunday), *path operation function* ni oddiy `def` bilan yozing:

```Python hl_lines="2"
@app.get("/")
def results():
    results = some_library()
    return results
```

---

Ilova taşqi tizim bilan umuman muloqot qilmasa va uning javobini kutmasa, funksiya içida `await` kerak bölmasa ham `async def` dan foydalaning.

---

Hali qaysi variant mosligini bilmasangiz, oddiy `def` ni tanlang.

---

**Eslatma**: Bitta ilovada *path operation function* larning ba’zilarini `def`, boşqalarini `async def` bilan yozişingiz mumkin. Har biriga öziga mos usulni tanlang. FastAPI ikkalasi bilan ham töğri işlaydi.

Yuqoridagi holatlarning barçasida FastAPI asynchronous tarzda tez işlaydi.

Tavsiyalarga amal qilsangiz, FastAPI resurslardan yanada samarali foydalana oladi.

## Texnik tafsilotlar { #technical-details }

Python ning zamonaviy versiyalarida **asynchronous kod** yoziş uçun **coroutine** hamda **`async` va `await`** sintaksisi bor.

Bu ta’rifni bölib körib çiqaylik:

* **Asynchronous kod**
* **`async` va `await`**
* **Coroutine**

## Asynchronous kod { #asynchronous-code }

Asynchronous kodda dasturlaş tili 💬 dasturga 🤖 qaysi joyda *boşqa bir işning* tugaşini kutiş kerakligini bildira oladi. Masalan, bu işni “sekin fayl” 📝 deb ataylik.

“Sekin fayl” 📝 tayyor bölgunça kompyuter boşqa iş bilan şuğullanişi mumkin.

Dastur 🤖 hozirgi vazifasini bitirganda yoki u ham kutişga ötganda, oldin boşlangan vazifalarga qaytadi. Ulardan birortasi tugaganini tekşiradi.

Natijasi birinçi tayyor bölgan vazifani, masalan, “sekin fayl” 📝 ni olib, öşa joydan işni davom ettiradi.

“Boşqa işni kutiş” deganda köpinça <abbr title="Input and Output">I/O</abbr> amallari nazarda tutiladi. Ular CPU va RAM tezligiga nisbatan ança sekin. Masalan, dastur quyidagilarni kutadi:

* Client yuborgan ma’lumot tarmoq orqali yetib kelişini.
* Dastur yuborgan ma’lumot clientga yetişini.
* Tizim diskdagi faylni öqib, tarkibini dasturga berişini.
* Dastur bergan ma’lumot diskka yozilişini.
* Masofadagi API biror amalni bajarişini.
* Bazadagi amal yakunlanişini.
* Baza query natijalarini qaytarişini.
* Va hokazo.

Vaqtning katta qismi <abbr title="Input and Output">I/O</abbr> amallarini kutişga ketgani uçun bunday vazifa **I/O bound** deyiladi.

Bu usul “asynchronous” deyiladi, çunki dastur natijani oliş uçun butun vaqt davomida bekor kutib, sekin vazifa tugaydigan aniq lahzaga moslaşişi şart emas.

Natija tayyor bölsa, u navbatda bir oz (masalan, bir neçta mikrosoniya) turişi mumkin. Dastur joriy işni bitirgaç, qaytib kelib natijadan foydalanadi.

“Synchronous” bajarilişni köpinça “ketma-ket” deb ham ataşadi. Dastur bir vazifaning qadamlarini, ular orasidagi kutişni ham, tugatgandan keyingina boşqasiga ötadi.

### Concurrency va burgerlar { #concurrency-and-burgers }

Yuqoridagi **asynchronous** işlaş usuli **concurrency** ga misol. **Parallelism** esa boşqa tuşunça.

**Concurrency** va **parallelism** ning ikkalasi ham bir neçta işning taxminan bir vaqtda borişiga aloqador.

Farq — bu işlar qanday bajarilişida.

Buni burger buyurtma qiliş misolida köraylik.

### Concurrency bilan burger buyurtma qiliş { #concurrent-burgers }

Yoqtirgan insoningiz bilan tez tayyorlanadigan ovqat olişga bordingiz. Kassir sizdan oldindagilarning buyurtmalarini olayotganida navbatda turasiz. 😍

<img src="/img/async/concurrent-burgers/concurrent-burgers-01.png" class="illustration">

Navbatingiz kelganda ikkingizga ikkita ajoyib burger buyurasiz. 🍔🍔

<img src="/img/async/concurrent-burgers/concurrent-burgers-02.png" class="illustration">

Kassir buyurtmani oşpazga aytadi. Oşpaz oldingi mijozlarga burger tayyorlayotgan bölsa ham, sizning buyurtmangizni ham bilib oldi.

<img src="/img/async/concurrent-burgers/concurrent-burgers-03.png" class="illustration">

Pulini tölaysiz. 💸

Kassir buyurtma raqamingizni beradi.

<img src="/img/async/concurrent-burgers/concurrent-burgers-04.png" class="illustration">

Stoldan joy olasiz. Buyurtmangiz tayyor bölişi uçun biroz vaqt kerak, şu bois bemalol suhbatlaşib ötirasiz.

Burger kutar ekansiz, hamrohingizning naqadar yoqimli va aqlli ekanini yana bir bor payqaysiz. ✨😍✨

<img src="/img/async/concurrent-burgers/concurrent-burgers-05.png" class="illustration">

Suhbat orasida vaqti-vaqti bilan kassadagi ekranga qaraysiz: sizning raqamingiz çiqdimikan?

Nihoyat raqamingiz çiqadi. Kassaga borib burgerlarni olasiz va stolga qaytasiz.

<img src="/img/async/concurrent-burgers/concurrent-burgers-06.png" class="illustration">

Birgalikda burger yeb, vaqtni xoş ötkazasiz. ✨

<img src="/img/async/concurrent-burgers/concurrent-burgers-07.png" class="illustration">

/// note | Eslatma

Rasmlarni [Ketrina Thompson](https://www.instagram.com/ketrinadrawsalot) çizgan. 🎨

///

---

Endi şu hikoyadagi kompyuter yoki dastur 🤖 siz deb tasavvur qiling.

Navbatda turganingizda bekorsiz 😴, navbat kelişini kutasiz. Ammo kassir faqat buyurtma olgani uçun navbat tez yuradi.

Navbat kelganda haqiqiy iş boşlanadi: menyuni öqiysiz, ikkalangizning tanlovingizni aniqlaysiz, pulni yoki kartani uzatasiz, hisob va buyurtmani tekşirasiz.

Burgerlar hali qölingizda yöq. Tayyor bölişini kutiş 🕙 kerakligi uçun kassa bilan işingiz vaqtinça töxtadi ⏸.

Ammo raqamni olib stolga ötganingizda e’tiboringizni hamrohingizga qarata olasiz 🔀. Suhbatni davom ettirasiz ⏯ 🤓. Bu ham öziga yaraşa “unumli” iş. 😍

Kassir 💁 ekranga raqamingizni çiqarib, burger tayyorligini bildiradi. Şu zahoti sakrab turiş şart emas. Har kimning öz raqami bor, burgerlaringizni boşqa odam olib ketmaydi.

Hamrohingiz hikoyasini tugatişini kutasiz (joriy vazifa yakunlandi ⏯ 🤓), jilmayib burgerlarni olib kelişingizni aytasiz ⏸.

Kassaga qaytib 🔀, tayyor bölgan vazifani davom ettirasiz ⏯: burgerlarni olasiz, rahmat aytib stolga keltirasiz. Kassa bilan muloqot tugadi ⏹. Endi “burgerlarni yeyiş” degan yangi vazifa bor 🔀 ⏯, “burgerlarni oliş” esa yakunlandi ⏹.

### Parallelism bilan burger buyurtma qiliş { #parallel-burgers }

Endi burgerlar “concurrent” emas, “parallel” tarzda tayyorlanadigan joyni tasavvur qiling.

Yana hamrohingiz bilan burger olgani borasiz.

Oldingizda navbat turibdi. Bir neçta, deylik, sakkizta kassir buyurtma oladi. Ularning har biri oşpaz ham.

Har bir kassir keyingi buyurtmaga ötişdan oldin öz mijoziga burger tayyorlab beradi. Şu sababli oldingizdagilar burgerini olgunça kassadan ketmaydi.

<img src="/img/async/parallel-burgers/parallel-burgers-01.png" class="illustration">

Nihoyat navbatingiz keladi va ikkingizga ikkita ajoyib burger buyurasiz.

Pulni tölaysiz. 💸

<img src="/img/async/parallel-burgers/parallel-burgers-02.png" class="illustration">

Kassir oşxonaga ötadi.

Navbat raqami berilmagani uçun burgerlaringizni boşqa odam olib ketmasin deb kassa oldida kutib turasiz. 🕙

<img src="/img/async/parallel-burgers/parallel-burgers-03.png" class="illustration">

Ikkingiz ham kimdir oldinga ötib olmasligini kuzatib turasiz. Şu tufayli hamrohingizga e’tibor berolmaysiz. 😞

Bu “synchronous” iş: siz kassir-oşpaz 👨‍🍳 bilan bir maromda harakat qilişga majbursiz. U burgerlarni uzatgan paytda aynan öşa yerda bölişingiz kerak 🕙, aks holda ularni boşqa odam olişi mumkin.

<img src="/img/async/parallel-burgers/parallel-burgers-04.png" class="illustration">

Kassa oldida uzoq kutgandan söng 🕙 kassir-oşpaz 👨‍🍳 nihoyat burgerlarni olib keladi.

<img src="/img/async/parallel-burgers/parallel-burgers-05.png" class="illustration">

Burgerlarni olib, hamrohingiz bilan stolga borasiz.

Ovqatni yeb bölasiz. Şu bilan iş tamom. ⏹

<img src="/img/async/parallel-burgers/parallel-burgers-06.png" class="illustration">

Vaqtning köpi kassa oldida kutişga 🕙 ketgani uçun suhbatga ham, köngil izhoriga ham unça imkon bölmadi. 😞

/// note | Eslatma

Rasmlarni [Ketrina Thompson](https://www.instagram.com/ketrinadrawsalot) çizgan. 🎨

///

---

Şu misolda siz va hamrohingiz ikki protsessorli kompyuter 🤖 bölasiz. Ikki protsessor ham uzoq vaqt davomida e’tiborini ⏯ “kassa oldida kutiş”ga 🕙 sarfladi.

Bu oşxonada sakkizta protsessor (kassir-oşpaz) bor. Concurrency misolidagi oşxonaga esa atigi ikkitasi — bitta kassir va bitta oşpaz — yetgan bölişi mumkin.

Şunça odam işlaganiga qaramay, sizning taassurotingiz unça yaxşi bölmadi. 😞

---

Burgerlarni parallel tayyorlaş misoli ana şunday. 🍔

Hayotga yaqinroq misol uçun bankni köz oldingizga keltiring.

Yaqin vaqtlargaça köp banklarda bir neçta kassir 👨‍💼👨‍💼👨‍💼👨‍💼 va uzun navbat 🕙🕙🕙🕙🕙🕙🕙🕙 bölar edi.

Har bir kassir bir mijozning barça işini bitirgaç, keyingisini qabul qilardi. 👨‍💼⏯

Navbatingizni yöqotmaslik uçun uzoq kutib turişga töğri kelardi. 🕙

Yoqtirgan insoningizni 😍 bankdagi yumuşlarga 🏦 birga olib borişni istamasangiz kerak.

### Burger misolidan xulosa { #burger-conclusion }

Burger olgani borganda vaqtning köpi kutişga 🕙 sarflanadi. Şunday joyda concurrency usuli ⏸🔀⏯ qulayroq.

Köplab web ilovalarda ham ahvol şunday.

Foydalanuvçilar köp, server esa ularning sekinroq ulanişi orqali request lar yetib kelişini kutadi 🕙.

Keyin response lar yetib borişini ham kutadi 🕙.

Bitta kutiş 🕙 mikrosoniyalarda ölçansa ham, jamlanganda ança vaqtga aylanadi.

Şuning uçun web API larda asynchronous ⏸🔀⏯ kod qöl keladi.

NodeJS ning ommalaşişiga ham şu asynchronous işlaş usuli hissa qöşgan, hatto bitta oqimda parallel bajarişsiz ham. Bu Go tilining ham kuçli tomonlaridan biri.

**FastAPI** bilan ham şunday darajadagi unumdorlikka erişasiz.

Asynchronous işlaşni parallelism bilan birga qöllaş mumkin. [Starlette yordamida ötkazilgan şu sinovlarda](https://www.techempower.com/benchmarks/#section=data-r17&hw=ph&test=query&l=zijmkf-1) FastAPI köplab NodeJS framework laridan tezroq natija bergan va C tiliga yaqinroq kompilyatsiya qilinadigan Go bilan bir darajada bölgan.

### Concurrency parallelism dan yaxşiroqmi? { #is-concurrency-better-than-parallelism }

Yöq! Hikoyaning ma’nosi bu emas.

Concurrency aynan **kutiş köp bölgan holatlarda** afzal. Web ilovalarda bu tez-tez uçraydi. Lekin har qanday vazifa ham şunday emas.

Endi manzarani töldiriş uçun yana bir qisqa hikoya:

> Katta, kir uyni tozalaşingiz kerak.

*Ha, hikoya bundan iborat.*

---

Heç narsani kutiş 🕙 kerak emas. Faqat uyning har xil burçagida bajariladigan köp iş bor.

Avval mehmonxonani, keyin oşxonani tozalaş yoki ularni navbat bilan almaştiriş mumkin. Lekin ikkala joyda ham faqat tozalaysiz, heç narsani kutmaysiz 🕙. Navbat almaştirişning özi tezlik bermaydi.

Işni navbatma-navbat (concurrency bilan) bajarsangiz ham, ketma-ket bajarsangiz ham, jami mehnat va vaqt bir xil bölib qoladi.

Haligi sakkizta kassir-oşpaz endi tozalovçi bölib yordamga kelsa-çi? Har biringiz alohida joyni olib, **parallel** işlasangiz, uyni tezroq yiğiştirasiz.

Har bir tozalovçi, siz ham, öz vazifasini bajaradigan bir protsessor örnida.

Vaqtning köpi kutişga emas, haqiqiy hisoblaşga sarflansa, bunday masalalar “CPU bound” deyiladi. Çunki kompyuterda bu işni <abbr title="Central Processing Unit">CPU</abbr> bajaradi.

---

CPU bound amallarga odatda murakkab matematik hisoblar kiradi.

Masalan:

* **Audio** yoki **tasvirni qayta işlaş**.
* **Computer vision**: tasvir millionlab pikseldan iborat. Har bir pikselda odatda uçta rang komponenti bor. Tasvirni qayta işlaşda köplab piksellar ustida birgalikda hisoblaş kerak böladi.
* **Machine Learning**: matritsa va vektorlarni köp marta köpaytiriş talab qilinadi. Sonlarga töla ulkan jadvaldagi qiymatlarni bir paytda köpaytirişni tasavvur qiling.
* **Deep Learning**: bu Machine Learning sohasi bölgani uçun öşa tamoyil amal qiladi. Faqat bitta jadval örniga juda köp matritsa bilan işlanadi. Modelni quriş yoki işlatişda köpinça maxsus protsessor kerak böladi.

### Concurrency va parallelism birga: web va Machine Learning { #concurrency-parallelism-web-machine-learning }

**FastAPI** bilan web dasturlaşga xos concurrency dan foydalana olasiz. Bu NodeJS ning ham asosiy afzalliklaridan biridir.

**CPU bound** vazifalarda, masalan, Machine Learning tizimlarida, parallelism va multiprocessing dan ham foydalaniş mumkin. Bunda bir neçta process bir vaqtda işlaydi.

Python **Data Science**, Machine Learning va ayniqsa Deep Learning da asosiy tillardan biri. Şu imkoniyatlar FastAPI ni bu sohalardagi web API va ilovalar uçun qulay tanlovga aylantiradi.

Production muhitida parallelism ni qanday yölga qöyişni [Deployment](deployment/index.md) bölimida öqing.

## `async` va `await` { #async-and-await }

Zamonaviy Python da asynchronous kodni oddiy ketma-ket kodga öxşatib yoziş mumkin. Kerakli paytda kutişni Python boşqaradi.

Natijasi kutişni talab qiladigan amal şu imkoniyatni qöllasa, uni quyidagiça yozasiz:

```Python
burgers = await get_burgers(2)
```

Bu yerda muhim söz — `await`. U Pythonga `get_burgers(2)` tugagunça 🕙 natijani `burgers` ga yozmay turişni ⏸ bildiradi. Şu orada Python boşqa işga ötişi 🔀 ⏯, masalan, keyingi request ni qabul qilişi mumkin.

`await` ni işlatiş uçun uni öz içiga olgan funksiya asynchronous işlaşga mos bölişi kerak. Uni `async def` bilan e’lon qiling:

```Python hl_lines="1"
async def get_burgers(number: int):
    # Do some asynchronous stuff to create the burgers
    return burgers
```

oddiy `def` örniga:

```Python hl_lines="2"
# This is not asynchronous
def get_sequential_burgers(number: int):
    # Do some sequential stuff to create the burgers
    return burgers
```

`async def` orqali Python funksiya içida `await` uçraşi mumkinligini biladi. Kerak bölganda bajarilişni vaqtinça töxtatib ⏸, boşqa işga ötadi 🔀 va keyin qaytadi.

`async def` funksiyasidan natija oliş uçun uni `await` bilan kutiş kerak. Şuning uçun quyidagi kod kutilgandek işlamaydi:

```Python
# This won't work, because get_burgers was defined with: async def
burgers = get_burgers(2)
```

---

Kutubxona hujjatida funksiyasini `await` orqali çaqiriş körsatilgan bölsa, uni işlatadigan *path operation function* ni `async def` bilan yozing:

```Python hl_lines="2-3"
@app.get("/burgers")
async def read_burgers():
    burgers = await get_burgers(2)
    return burgers
```

### Yana bir neçta texnik tafsilot { #more-technical-details }

`await` ni `async def` bilan yozilgan funksiya içida işlatiş mumkinligini payqagan bölsangiz kerak.

Ayni vaqtda, `async def` funksiya natijasini oliş uçun uni kutiş kerak. Demak, uni `await` bilan çaqiradigan funksiya ham `async def` bölişi kerak.

Unda hammasi qayerdan boşlanadi? Birinçi `async` funksiyani kim çaqiradi?

**FastAPI** da bu haqda qayğuriş şart emas. *Path operation function* siz yozadigan birinçi funksiya böladi va uni FastAPI özi töğri çaqiradi.

FastAPI siz ham `async` / `await` dan foydalanişingiz mumkin.

### Öz asynchronous kodingizni yoziş { #write-your-own-async-code }

Starlette va **FastAPI** [AnyIO](https://anyio.readthedocs.io/en/stable/) asosida qurilgan. Şu tufayli ular Python standart kutubxonasidagi [asyncio](https://docs.python.org/3/library/asyncio-task.html) hamda [Trio](https://trio.readthedocs.io/en/stable/) bilan mos.

Murakkabroq concurrency usullarini talab qiladigan öz kodingizda ham [AnyIO](https://anyio.readthedocs.io/en/stable/) dan bevosita foydalanişingiz mumkin.

FastAPI işlatmasangiz ham [AnyIO](https://anyio.readthedocs.io/en/stable/) bilan turli muhitlarga mos asynchronous ilovalar yozib, *structured concurrency* kabi imkoniyatlardan foydalana olasiz.

Men AnyIO ustiga yupqa qatlam qöşadigan [Asyncer](https://asyncer.tiangolo.com/) kutubxonasini yaratdim. U type annotation larni yaxşilab, aniqroq **autocompletion** va **muharrirda xato xabarlarini** beradi. Unda **öz asynchronous kodingizni** yozişga yordam beradigan kiriş qismi va qöllanma bor. Ayniqsa, **async kodni oddiy blocking yoki synchronous kod bilan birga** işlat iş kerak bölsa, qöl keladi.

### Asynchronous kod yozişning boşqa usullari { #other-forms-of-asynchronous-code }

`async` va `await` orqali kod yoziş tilga nisbatan keyin qöşilgan.

Bu sintaksis asynchronous kod bilan işlaşni ança soddalaştirdi.

Brauzer va NodeJS da işlatiladigan JavaScript ning zamonaviy versiyalarida ham xuddi şunday, deyarli bir xil sintaksis bor.

Avval asynchronous kodni tartibga soliş ança murakkab edi.

Python ning eski versiyalarida thread lar yoki [Gevent](https://www.gevent.org/) dan foydalaniş mumkin edi. Bunday kodning bajarilişini kuzatiş, uni tuşuniş va xatosini topiş qiyinroq.

Ilgari NodeJS va brauzer JavaScript ida callback lar işlatilar edi. Ular içma-iç ketganda kod “callback hell” deb ataladigan çalkaş körinişga kelardi.

## Coroutine { #coroutines }

`async def` funksiyani çaqirganda olinadigan obyekt **coroutine** deyiladi. Python uni boşlata oladi, u bir payt kelib tugaydi. Içida `await` uçraganda esa vaqtinça töxtaşi ⏸ ham mumkin.

`async` va `await` bilan asynchronous kod yozişni qisqaça “coroutine işlatiş” deb ham ataşadi. Bu Go tilidagi maşhur “Goroutines” tuşunçasiga qiyoslanadi.

## Xulosa { #conclusion }

Endi yuqoridagi jumlaga qaytaylik:

> Python ning zamonaviy versiyalarida **asynchronous kod** yoziş uçun **coroutine** hamda **`async` va `await`** sintaksisi bor.

Endi bu jumla tuşunarliroq bölsa kerak. ✨

FastAPI Starlette orqali aynan şu imkoniyatlarga tayanadi va yuqori unumdorlikka erişadi.

## FastAPI ning içki işlaşi haqida { #very-technical-details }

/// warning | Ogohlantiriş

Bu qismni ötkazib yuborişingiz mumkin.

Bu yerda **FastAPI** ning içki mexanizmlariga oid texnik tafsilotlar berilgan.

Coroutine, thread va blocking kabi tuşunçalar bilan taniş bölsangiz hamda FastAPI `async def` va oddiy `def` ni qanday bajarişiga qiziqsangiz, davom eting.

///

### Path operation function lar { #path-operation-functions }

Oddiy `def` bilan yozilgan *path operation function* ni FastAPI bevosita çaqirsa, u serverni band qilib qöyişi mumkin. Şuning uçun FastAPI uni alohida thread pool da bajarib, natijasini asynchronous tarzda kutadi.

Ba’zi async framework larda faqat oddiy hisob-kitob qiladigan *path operation function* ni `def` bilan yoziş juda oz vaqt (taxminan 100 nanosoniya) tejaydi. **FastAPI** da bunday funksiya alohida thread ga ötkazilgani uçun ta’siri aksinça bölişi mumkin. Funksiyada blocking <abbr title="Input/Output: diskdan öqiş, diskka yoziş yoki tarmoq orqali muloqot">I/O</abbr> bölmasa, `async def` yaxşiroq.

Har ikki holatda ham **FastAPI** ning unumdorligi avval işlatgan framework ingiz bilan teng yoki [undan yuqori](index.md#performance) bölişi mumkin.

### Dependency lar { #dependencies }

[Dependency lar](tutorial/dependencies/index.md) uçun ham şu qoida amal qiladi. Dependency `async def` örniga oddiy `def` bilan yozilgan bölsa, u taşqi thread pool da işlaydi.

### Sub-dependency lar { #sub-dependencies }

Bir-biriga funksiya parametri orqali boğlangan bir neçta dependency va [sub-dependency](tutorial/dependencies/sub-dependencies.md) yaratişingiz mumkin. Ayrimlari `async def`, qolganlari oddiy `def` bilan yozilsa ham tizim işlaydi. Oddiy `def` bilan yozilganlari thread pool dan ajratilgan thread da bajariladi.

### Boşqa yordamçi funksiyalar { #other-utility-functions }

Özingiz bevosita çaqiradigan yordamçi funksiyani oddiy `def` yoki `async def` bilan yozaverasiz. FastAPI uni qanday çaqirişingizga ta’sir qilmaydi.

FastAPI siz uçun çaqiradigan funksiyalar esa *path operation function* va dependency lardir.

Yordamçi funksiya oddiy `def` bilan yozilgan bölsa, kodingiz qayerda çaqirsa, öşa yerda bevosita bajariladi. U avtomatik ravişda thread pool ga ötmaydi. `async def` bilan yozilgan yordamçi funksiyaning natijasini esa öz kodingizda `await` bilan kuting.

---

Bu tafsilotlar aynan FastAPI ning içki işlaşini bilişga qiziqqanlar uçun.

Kundalik iş uçun yuqoridagi <a href="#in-a-hurry">Vaqtingiz kammi?</a> bölimidagi tavsiyalar kifoya.
