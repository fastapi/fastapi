# `yield` bilan dependency yoziş { #dependencies-with-yield }

FastAPI dependency asosiy işini tugatgaç, <dfn title="exit code, cleanup code, teardown code yoki context manager exit code deb ham ataladi">yakunlovçi amallarni</dfn> bajarişi mumkin.

Buning uçun `return` örniga `yield` yozing. Qöşimça amallarni undan keyin joylaştiring.

/// tip | Maslahat

Har bir dependency içida `yield` faqat bir marta bajarilişi kerak.

///

/// note | Texnik tafsilotlar

Quyidagi decorator lardan biri bilan işlaydigan har qanday funksiya:

* [`@contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager) yoki
* [`@contextlib.asynccontextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager)

**FastAPI** da dependency sifatida ham işlaydi.

FastAPI içki kodida aynan şu ikki decorator dan foydalanadi.

///

## Ma’lumotlar bazasi uçun `yield` bilan dependency { #a-database-dependency-with-yield }

Masalan, ma’lumotlar bazasi bilan işlaş uçun session oçib, iş tugagandan keyin uni yopiş mumkin.

Response yaratilgunça faqat `yield` gaça bölgan kod bilan `yield` ning özi bajariladi:

{* ../../docs_src/dependencies/tutorial007.py hl[2:4] *}

`yield` uzatgan qiymat *path operation* va boşqa dependency larga beriladi:

{* ../../docs_src/dependencies/tutorial007.py hl[4] *}

`yield` dan keyingi kod response dan keyin bajariladi:

{* ../../docs_src/dependencies/tutorial007.py hl[5:6] *}

/// tip | Maslahat

Bunda `async` va oddiy funksiyalarning har ikkisini işlatiş mumkin.

**FastAPI** ularning har birini oddiy dependency kabi tegişli tartibda çaqiradi.

///

## `yield` va `try` bilan dependency { #a-dependency-with-yield-and-try }

`yield` işlatilgan joyni `try` içiga olsangiz, dependency dan foydalaniş vaqtida kötarilgan exception şu yerga ham yetib keladi.

Masalan, boşqa dependency yoki *path operation* içida ma’lumotlar bazasi transaction bekor qilinişiga (rollback) sabab bölgan exception yoki boşqa exception kötarilsa, uni dependency da qabul qilasiz.

Şu turdagi exception ni `except SomeException` bilan tutişingiz mumkin.

`finally` esa exception bölişidan qat’i nazar yakunlovçi amallarni bajariş imkonini beradi.

{* ../../docs_src/dependencies/tutorial007.py hl[3,5] *}

## `yield` bilan sub-dependency { #sub-dependencies-with-yield }

Istalgan çuqurlik va tuzilişdagi dependency daraxtini yaratişingiz mumkin. Uning istalgan qismida yoki hamma joyida `yield` işlatilişi mumkin.

**FastAPI** har bir `yield` li dependency ning yakunlovçi kodini töğri tartibda bajaradi.

Masalan, `dependency_c` uçun `dependency_b`, `dependency_b` uçun esa `dependency_a` kerak bölişi mumkin:

{* ../../docs_src/dependencies/tutorial008.py hl[6,14,22] *}

Uçalasida ham `yield` işlatsa böladi.

`dependency_c` yakunlanayotganda `dependency_b` bergan qiymat (bu yerda `dep_b`) hali ham mavjud bölişi lozim.

Xuddi şunday, `dependency_b` yakunlanayotganda ham `dependency_a` bergan qiymat (bu yerda `dep_a`) kerak.

{* ../../docs_src/dependencies/tutorial008.py hl[18:19,26:27] *}

Ayrim dependency larda `yield`, qolganlarida `return` işlatib, ularni bir-biriga boğlasa ham böladi.

Bitta dependency `yield` işlatadigan bir neça dependency qiymatini söraşi ham mumkin.

Dependency larni vazifangizga mos ravişda birlaştiring.

**FastAPI** bajariş tartibini özi boşqaradi.

/// note | Texnik tafsilotlar

Bunga Python tilidagi [context manager](https://docs.python.org/3/library/contextlib.html) imkon beradi.

**FastAPI** bu işni içkarida ular yordamida bajaradi.

///

## `yield` li dependency va `HTTPException` { #dependencies-with-yield-and-httpexception }

`yield` li dependency içidagi `try` da kodni bajarib, yakunlovçi amallarni `finally` ga yozişni körib çiqdik.

Kötarilgan exception ni `except` bilan tutib, unga işlov beriş ham mumkin.

Masalan, uning örniga `HTTPException` kabi boşqa exception kötara olasiz.

/// tip | Maslahat

Bu nisbatan murakkab usul. Odatda exception ni, jumladan `HTTPException` ni ilovaning boşqa qismida, masalan, *path operation function* içida ham kötara olasiz.

Kerak bölsa, şu imkoniyatdan foydalaning. 🤓

///

{* ../../docs_src/dependencies/tutorial008b.py hl[18:22,31] *}

Exception ni tutib, unga mos response yaratmoqçi bölsangiz, [özingizning exception handler funksiyangizni](../handling-errors.md#install-custom-exception-handlers) yozing.

## `yield` li dependency da `except` işlatiş { #dependencies-with-yield-and-except }

`yield` li dependency da exception ni `except` bilan tutib, uni qayta kötarmasangiz (yoki yangisini kötarmasangiz), FastAPI exception kötarilganini bilolmaydi. Bu oddiy Python kodi kabi işlaydi:

{* ../../docs_src/dependencies/tutorial008c.py hl[15:16] *}

Bu misolda `HTTPException` yoki unga öxşaş exception kötarilmagani uçun client kutilganidek *HTTP 500 Internal Server Error* oladi. Biroq serverda asl xato haqida **log ham, boşqa ma’lumot ham qolmaydi**. 😱

### `yield` va `except` birga kelganda exception ni qayta kötaring { #always-raise-in-dependencies-with-yield-and-except }

`yield` li dependency da exception ni tutsangiz va uning örniga `HTTPException` yoki boşqa exception kötarmasangiz, **asl exception ni qayta kötaring**.

Aynan öşa exception ni qayta kötariş uçun `raise` kifoya:

{* ../../docs_src/dependencies/tutorial008d.py hl[17] *}

Client yana *HTTP 500 Internal Server Error* oladi. Bu safar server logida özimiz belgilagan `InternalError` körinadi. 😎

## `yield` li dependency qanday bajariladi? { #execution-of-dependencies-with-yield }

Diagrammada vaqt yuqoridan pastga ötadi. Har bir ustun özaro boğlanadigan yoki kod bajaradigan alohida qismni bildiradi.

```mermaid
sequenceDiagram

participant client as Client
participant handler as Exception handler
participant dep as Dep with yield
participant operation as Path Operation
participant tasks as Background tasks

    Note over client,operation: Can raise exceptions, including HTTPException
    client ->> dep: Start request
    Note over dep: Run code up to yield
    opt raise Exception
        dep -->> handler: Raise Exception
        handler -->> client: HTTP error response
    end
    dep ->> operation: Run dependency, e.g. DB session
    opt raise
        operation -->> dep: Raise Exception (e.g. HTTPException)
        opt handle
            dep -->> dep: Can catch exception, raise a new HTTPException, raise other exception
        end
        handler -->> client: HTTP error response
    end

    operation ->> client: Return response to client
    Note over client,operation: Response is already sent, can't change it anymore
    opt Tasks
        operation -->> tasks: Send background tasks
    end
    opt Raise other exception
        tasks -->> tasks: Handle exceptions in the background task code
    end
```

/// note | Eslatma

Clientga **bitta response** yuboriladi. Bu xato javobi yoki *path operation* qaytargan natija bölişi mumkin.

Bir javob yuborilgaç, keyin yana birini yuborib bölmaydi.

///

/// tip | Maslahat

*Path operation function* içida kötarilgan exception `yield` li dependency larga uzatiladi. Bu `HTTPException` ga ham tegişli. Odatda uni qayta kötariş yoki örniga yangisini kötariş kerak. Şunda xato tegişli tartibda qayta işlanadi.

///

## Erta yakunlaş va `scope` { #early-exit-and-scope }

Odatda `yield` li dependency ning yakunlovçi kodi response clientga **yuborilgandan keyin** bajariladi.

Agar *path operation function* natijani qaytargaç dependency kerak bölmasa, `Depends(scope="function")` dan foydalaning. Şunda FastAPI dependency ni funksiya tugagandan keyin, lekin **response yuborilişidan oldin** yopadi.

{* ../../docs_src/dependencies/tutorial008e.py hl[12,16] *}

`Depends()` ning `scope` parametri quyidagi qiymatlarni qabul qiladi:

* `"function"` — dependency request ga işlov beradigan *path operation function* dan oldin boşlanadi va funksiya tugagandan keyin, response clientga **yuborilişidan oldin** yakunlanadi. U **funksiya bajariliş vaqtini** qamrab oladi.
* `"request"` — dependency yana *path operation function* dan oldin boşlanadi, lekin response clientga **yuborilgandan keyin** yakunlanadi. U butun **request–response siklini** qamrab oladi.

Qiymat körsatilmasa, `yield` li dependency uçun standart `scope` — `"request"`.

### Sub-dependency uçun `scope` { #scope-for-sub-dependencies }

`scope="request"` (standart qiymat) bilan e’lon qilingan dependency ning sub-dependency lari ham `scope="request"` bilan işlaşi kerak.

`scope="function"` bölgan dependency esa `scope="function"` bilan ham, `scope="request"` bilan ham işlaydigan dependency ga tayana oladi.

Sababi dependency ning yakunlovçi kodi sub-dependency lardan foydalanişi mumkin. Demak, u sub-dependency lar yopilişidan oldin tugay olişi kerak.

```mermaid
sequenceDiagram

participant client as Client
participant dep_req as Dep scope="request"
participant dep_func as Dep scope="function"
participant operation as Path Operation

    client ->> dep_req: Start request
    Note over dep_req: Run code up to yield
    dep_req ->> dep_func: Pass dependency
    Note over dep_func: Run code up to yield
    dep_func ->> operation: Run path operation with dependency
    operation ->> dep_func: Return from path operation
    Note over dep_func: Run code after yield
    Note over dep_func: ✅ Dependency closed
    dep_func ->> client: Send response to client
    Note over client: Response sent
    Note over dep_req: Run code after yield
    Note over dep_req: ✅ Dependency closed
```

## `yield` li dependency, `HTTPException`, `except` va background task { #dependencies-with-yield-httpexception-except-and-background-tasks }

Turli vazifalarni qamrab oliş va ayrim muammolarni tuzatiş uçun `yield` li dependency larning işlaş tartibi vaqt ötişi bilan özgargan.

FastAPI versiyalari orasidagi farqlar [Çuqurlaştirilgan dependency lar — `yield`, `HTTPException`, `except` va background task](../../advanced/advanced-dependencies.md#dependencies-with-yield-httpexception-except-and-background-tasks) bölimida tuşuntirilgan.

## Context manager { #context-managers }

### Context manager nima? { #what-are-context-managers }

Python tilida `with` operatori bilan işlatib böladigan obyekt *context manager* deyiladi.

Masalan, [faylni `with` orqali öqiş](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files) mumkin:

```Python
with open("./somefile.txt") as f:
    contents = f.read()
    print(contents)
```

`open("./somefile.txt")` aslida context manager vazifasini bajaradigan obyekt yaratadi.

`with` bloki tugaganda, exception bölsa ham fayl yopiladi.

`yield` bilan dependency yaratganingizda **FastAPI** içkarida unga mos context manager yaratadi va uni boşqa tegişli vositalar bilan birga işlatadi.

### `yield` li dependency içida context manager işlatiş { #using-context-managers-in-dependencies-with-yield }

/// warning | Ogohlantiriş

Bu nisbatan murakkabroq mavzu.

**FastAPI** bilan endi tanişayotgan bölsangiz, uni keyinroq öqişingiz mumkin.

///

Python tilida [`__enter__()` va `__exit__()` methodlari bor class yozib](https://docs.python.org/3/reference/datamodel.html#context-managers), context manager yaratiş mumkin.

Bunday obyektlarni **FastAPI** ning `yield` li dependency lari içida ham işlatişingiz mumkin. Buning uçun dependency funksiyasida
`with` yoki `async with` yozing:

{* ../../docs_src/dependencies/tutorial010.py hl[1:9,13] *}

/// tip | Maslahat

Context manager yaratişning yana bir usuli bor:

* [`@contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager) yoki
* [`@contextlib.asynccontextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager)

Şu decorator lardan biri bilan bir marta `yield` qiladigan funksiyani bezang.

**FastAPI** `yield` li dependency lar uçun içkarida aynan şu usuldan foydalanadi.

FastAPI dependency siga bu decorator larni özingiz qöymang.

FastAPI ularni özi qöllaydi.

///
