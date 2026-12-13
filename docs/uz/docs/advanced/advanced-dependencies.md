# Dependency bilan çuqurroq işlaş { #advanced-dependencies }

## Parametr orqali sozlanadigan dependency { #parameterized-dependencies }

Hozirgaça dependency sifatida tayin bir funksiya yoki class dan foydalandik.

Ba’zan esa alohida funksiyalar yoki class lar yaratmasdan, bitta dependency ni turli parametrlar bilan sozlaş kerak böladi.

Masalan, `q` query parameter qiymati içida oldindan belgilangan matn borligini tekşiradigan dependency kerak, deylik.

Tekşiriladigan matnni esa dependency dan foydalanganda tanlamoqçimiz.

## Funksiya kabi çaqiriladigan obyekt { #a-callable-instance }

Python da class asosida yaratilgan obyektni funksiya kabi çaqiriladigan (*callable*) qiliş mumkin.

Class ning özini allaqaçon çaqira olasiz. Bu yerda undan yaratilgan muayyan obyekt haqida gap ketyapti.

Buning uçun `__call__` methodini yozing:

{* ../../docs_src/dependencies/tutorial011.py hl[12] *}

**FastAPI** qöşimça parametrlar va sub-dependency larni aynan `__call__` dan aniqlaydi. Keyin uni çaqirib, natijani *path operation function* parametriga uzatadi.

## Obyekt parametrlarini sozlaş { #parameterize-the-instance }

`__init__` da obyekt yaratilayotganda beriladigan parametrlarni belgilaymiz. Ular dependency qanday işlaşini belgilaydi:

{* ../../docs_src/dependencies/tutorial011.py hl[9] *}

Bu misolda **FastAPI** `__init__` bilan işlamaydi. Uni obyektni öz kodimizda yaratayotganimizda işlatamiz.

## Obyekt yaratiş { #create-an-instance }

Class dan quyidagiça obyekt yarating:

{* ../../docs_src/dependencies/tutorial011.py hl[18] *}

Şunda dependency mizning `checker.fixed_content` atributiga `"bar"` qiymati yoziladi. Keyin şu qiymat tekşiriladi.

## Obyektni dependency sifatida işlatiş { #use-the-instance-as-a-dependency }

Dependency sifatida tayyor `checker` obyektini beramiz: `Depends(checker)`. `Depends(FixedContentQueryChecker)` deb yozilsa, class ning özi uzatilgan bölardi.

**FastAPI** dependency qiymatini olişda `checker` ni quyidagiça çaqiradi:

```Python
checker(q="somequery")
```

Qaytgan qiymat *path operation function* içidagi `fixed_content_included` parametriga uzatiladi:

{* ../../docs_src/dependencies/tutorial011.py hl[22] *}

/// tip | Maslahat

Hozirça misol sun’iy tuyulib, undan qayerda foydalaniş darrov bilinmasligi mumkin.

Uning vazifasi — mexanizmni sodda holatda körsatiş.

Xavfsizlik boblarida xuddi şunday yozilgan yordamçi vositalarni uçratasiz.

Bu misolni tuşungan bölsangiz, öşa xavfsizlik vositalarining içki işlaş tartibini ham bilasiz.

///

## Dependency dan bir vaqtda foydalanişni çegaralaş { #limit-dependency-concurrency }

Ba’zan bitta dependency dan bir vaqtda neçta request foydalana olişini çegaralaş kerak.

Masalan, bazada ulanişlar soni çeklangan. Yangi request session yaratişdan oldin avvalgi request öz session ini yopişini kutişi mumkin.

Buning uçun `Depends()` da `max_concurrency` ni belgilang.

[SQL ma’lumotlar bazalari qöllanmasidagi](../tutorial/sql-databases.md) `SessionDep` alias ini yangilaymiz:

```Python
SessionDep = Annotated[Session, Depends(get_session, max_concurrency=5)]
```

Endi bu dependency orqali bir vaqtda köpi bilan **beşta request** database session ni oçiq saqlay oladi.

Navbatdagi request ga session kerak bölsa, u avvalgilardan biri yopilişini kutadi.

Kutiş vaqtida u **worker thread ni egallamaydi**. Thread lar boşqa kodni bajara oladi.

Limit musbat butun son bölişi kerak. Standart qiymat `None`, ya’ni FastAPI dependency ning bir vaqtdagi çaqiruvlari sonini çeklamaydi.

### Bir neçta route uçun umumiy limit { #share-the-limit-between-routes }

Misoldagi barça route lar ayni `SessionDep` alias idan foydalanadi. Beşta session uçun limit ularning barçasiga umumiy.

Umumiy limit uçun **aynan bir `Depends()` obyektini** qayta işlatiş kerak. Masalan, uni yuqoridagidek `Annotated` alias iga joylaştiring.

Har bir route da yangidan `Depends(get_session, max_concurrency=5)` yozsangiz, har biri uçun alohida beştalik limit hosil böladi. Hammasida bir xil `get_session` funksiyasi işlatilsa ham şunday.

Öşa `SessionDep` ni boşqa ilovada qayta işlatsangiz va ikkala ilova ayni event loop da bajarilsa, ular ham limitni bölişadi. Bu mount qilingan ilovalarga ham tegişli.

Masalan, ikki ilova bitta database pool uçun şu `SessionDep` dan foydalansa, ikki ilova böyiça jami beşta session oçiq bölişi mumkin.

Ilovalar alohida pool işlatsa va mustaqil limit talab qilsa, har biri uçun alohida `Depends()` obyekti yarating.

### Yangi session ga joy berişdan oldin avvalgisini yopiş { #close-the-session-before-allowing-another-one }

Misolda `get_session` `yield` dan foydalanadi. Yakunlovçi kod session ni yopib bölgunça u limit hisobida qoladi.

Yakunlovçi kod qaçon bajarilişini dependency ning `scope` parametri belgilaydi:

* Standart `scope="request"` bilan u response yuborilgandan keyin bajariladi.
* `scope="function"` bilan esa *path operation function* tugagaç, response yuborilişidan oldin bajariladi.

[Erta yakunlaş va scope](../tutorial/dependencies/dependencies-with-yield.md#early-exit-and-scope) haqida batafsil öqing.

`yield` siz dependency çaqiruvi faqat funksiya tugagunça limit hisobida turadi.

WebSocket handler içida `yield` bilan dependency işlatilsa, handler tugab, dependency ning yakunlovçi kodi ham bajarilib bölgunça u limit hisobida qoladi.

/// note | Eslatma

[Cache da saqlangan dependency qiymati](../tutorial/dependencies/sub-dependencies.md#using-the-same-dependency-multiple-times) qayta işlatilganda yana bitta örin olinmaydi. Bir neçta e’lon bitta qiymatdan foydalansa, faqat dependency ni amalda çaqirgan e’lonning limitidan joy olinadi.

///

### Ilovaga mos limit tanlaş { #choose-a-limit-for-your-application }

Limitni şu session larga ajratilişi mumkin bölgan baza ulanişlari soniga qarab tanlang.

Ilovaning boşqa qismlari ham şu ulanişlardan foydalansa, ular uçun joy qoldiring. FastAPI database connection pool hajmini bilmaydi.

Har bir worker process ning öz limiti bor. Masalan, ikkita worker process bu dependency orqali jami öntagaça session oçiq tutişi mumkin.

/// note | Texnik tafsilotlar

Turli event loop lar uçun ham limitlar alohida. Ilovalar bitta `Depends()` obyektidan foydalansa ham, turli event loop da işlasa, ularning limiti umumiy bölmaydi.

///

### Bir neçta resurs talab qiladigan dependency { #dependencies-that-need-more-than-one-resource }

FastAPI dependency ning öz limitini qöllaşdan oldin uning sub-dependency larini bajaradi.

Şu bois database session sonini çeklaş uçun `max_concurrency` ni session yaratiladigan `Depends(get_session, ...)` ga qöying.

Request session ni uşlab turib, yana bitta session ni kutsa, bajariliş töxtab qolişi mumkin. Ayniqsa birinçi session faqat request oxirida yopilsa.

Masalan, bitta umumiy `Depends(get_session, max_concurrency=1, use_cache=False)` bir request içida ikki marta işlatiladi, deylik.

Birinçi çaqiruv session oçadi. Ikkinçisi uning yopilişini kutadi. Lekin birinçi session faqat request tugaganda yopiladi, request esa ikkinçi çaqiruvni kutmoqda.

Ikki request ham bir-birini kutib qolişi mumkin: biri session ni egallab, boşqa resursni kutadi, ikkinçisi esa öşa resursni egallab, session kutadi.

Bir neçta resurs talab qiladigan request larda resurslarni doim bir xil tartibda oling. FastAPI har bir limitni alohida qöllaydi. Request ga kerak bölgan barça resurslarni oldindan band qilmaydi.

## `yield` bilan dependency, `HTTPException`, `except` va background task { #dependencies-with-yield-httpexception-except-and-background-tasks }

/// warning | Ogohlantiriş

Bu texnik tafsilotlar odatda şart emas.

Ular asosan FastAPI 0.121.0 dan oldingi ilovada `yield` işlatadigan dependency lar bilan muammoga duç kelganlarga kerak böladi.

///

`yield` li dependency lar turli ehtiyojlarni hisobga oliş va xatolarni tuzatiş uçun vaqt ötişi bilan özgargan. Quyida özgarişlar keltirilgan.

### `yield` bilan dependency va `scope` { #dependencies-with-yield-and-scope }

FastAPI 0.121.0 da `yield` li dependency lar uçun `Depends(scope="function")` qöşildi.

Bu sozlama bilan `yield` dan keyingi kod *path operation function* tugagandan keyin, clientga response yuborilişidan oldin bajariladi.

Standart `Depends(scope="request")` bilan `yield` dan keyingi kod response yuborilgandan söng bajariladi.

[Erta yakunlaş va `scope`](../tutorial/dependencies/dependencies-with-yield.md#early-exit-and-scope) bölimida batafsil öqing.

### `yield` bilan dependency va `StreamingResponse` ning işlaş tartibi { #dependencies-with-yield-and-streamingresponse-technical-details }

FastAPI 0.118.0 dan oldingi ayrim versiyalarda `yield` dan keyingi kod *path operation function* qaytgaç, response yuborilişi arafasida bajarilar edi.

Maqsad — response tarmoq orqali yuborilişini kutayotganda resursni ortiqça uşlab turmaslik edi.

Bunda funksiya `StreamingResponse` qaytarsa ham, dependency ning yakunlovçi kodi oqim boşlanişidan oldin bajarilib bölgan bölar edi.

Masalan, `yield` li dependency yaratgan database session allaqaçon yopilganligi uçun `StreamingResponse` ma’lumot yuboriş vaqtida undan foydalana olmas edi.

0.118.0 da bu tartib özgartirildi: `yield` dan keyingi kod yana response yuborilgandan keyin bajariladigan böldi.

/// note | Eslatma

Bu 0.106.0 dan oldingi tartibga öxşaydi, lekin ayrim noodatiy holatlardagi xatolar tuzatilgan va boşqa yaxşilanişlar kiritilgan.

///

#### Erta yakunlaş kerak böladigan holatlar { #use-cases-with-early-exit-code }

Muayyan şartlarda `yield` li dependency ni response yuborilişidan oldin yakunlaş foydali.

Masalan, database session faqat dependency içida foydalanuvçini tekşirişga kerak. *Path operation function* bazadan foydalanmaydi, lekin response yuborilişi uzoq davom etadi. `StreamingResponse` ma’lumotni sekin yuborişi va baza bilan umuman işlamasligi mumkin.

Odatda session response yuborib bölingunça oçiq turadi. Biroq bu misolda unga ortiq ehtiyoj qolmagan.

Kod quyidagiça bölişi mumkin:

{* ../../docs_src/dependencies/tutorial013.py *}

Bu yerda `Session` ni avtomatik yopadigan yakunlovçi kod:

{* ../../docs_src/dependencies/tutorial013.py ln[19:21] *}

ma’lumot sekin yuborib bölingandan keyin bajariladi:

{* ../../docs_src/dependencies/tutorial013.py ln[30:38] hl[31:33] *}

`generate_stream()` database session dan foydalanmagani uçun response yuborilayotganda uni oçiq saqlaş şart emas.

SQLModel yoki SQLAlchemy bilan aynan şu holatda session ni kerak bölmay qolişi bilanoq özingiz yopişingiz mumkin:

{* ../../docs_src/dependencies/tutorial014.py ln[24:28] hl[28] *}

Şunda baza ulanişi böşaydi va undan boşqa request lar foydalana oladi.

Agar `yield` li dependency ni erta yakunlaş uçun boşqa sabab bölsa, [GitHub Discussions da savol oçing](https://github.com/fastapi/fastapi/discussions/new?category=questions). Holatingizni va erta yopiş nima uçun asqotişini tuşuntiring.

Bunday holatlar yetarli asos bersa, erta yopişni ixtiyoriy ravişda yoqişning yangi usulini körib çiqaman.

### `yield` bilan dependency va `except` ning işlaş tartibi { #dependencies-with-yield-and-except-technical-details }

FastAPI 0.110.0 dan oldin `yield` li dependency içida exception ni `except` bilan uşlab, uni qayta kötarmasangiz ham, u avtomatik ravişda tegişli exception handler yoki serverning içki xato handler iga uzatilar edi.

0.110.0 da bu tartib özgartirildi. Handler i yöq exception larni uzatiş ortiqça xotira sarfiga olib kelar edi. Yangi tartib oddiy Python kodining işlaşiga ham mos.

### Background task va `yield` bilan dependency ning işlaş tartibi { #background-tasks-and-dependencies-with-yield-technical-details }

FastAPI 0.106.0 dan oldin `yield` dan keyin exception kötariş mumkin emas edi. Yakunlovçi kod response yuborilgandan keyin bajarilardi va [exception handler lar](../tutorial/handling-errors.md#install-custom-exception-handlers) bu paytda allaqaçon işlab bölgan bölar edi.

Bu tartib dependency bergan obyektlarni background task içida ham işlatişga imkon berar edi: yakunlovçi kod background task lar tugagandan keyin bajarilardi.

0.106.0 da response tarmoq orqali yuborilişini kutayotganda resurslarni band qilmaslik maqsadida tartib özgartirildi.

/// tip | Maslahat

Background task odatda mustaqil vazifa. Uning öz resurslari, masalan, öz database connection i bölgani ma’qul.

Şunda kod ham tuşunarliroq böladi.

///

Avvalgi tartibga tayangan bölsangiz, endi background task ga kerakli resurslarni vazifaning özida yarating. Unga `yield` li dependency ning resurslariga boğliq bölmagan ma’lumot uzating.

Masalan, öşa database session ni uzatiş örniga background task içida yangi session yarating. Bazadan olingan obyektning özini uzatmang: uning ID sini bering va obyektni background task içida yangi session orqali qayta öqing.
