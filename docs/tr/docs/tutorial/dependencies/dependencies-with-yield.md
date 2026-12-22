# `yield` ile Dependency'ler { #dependencies-with-yield }

FastAPI, işini bitirdikten sonra <dfn title='bazen "çıkış kodu", "temizleme kodu", "sökme kodu", "kapatma kodu", "bağlam yöneticisi çıkış kodu" vb. olarak da adlandırılır'>ek adımlar</dfn> çalıştıran dependency'leri destekler.

Bunu yapmak için `return` yerine `yield` kullanın ve ek adımları (kodu) `yield` satırından sonra yazın.

/// tip | İpucu

Her dependency için yalnızca bir kez `yield` kullandığınızdan emin olun.

///

/// note | Teknik Detaylar

Şunlarla kullanılabilen herhangi bir fonksiyon:

* [`@contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager) veya
* [`@contextlib.asynccontextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager)

bir **FastAPI** dependency'si olarak kullanılabilir.

Hatta FastAPI bu iki decorator'ı içeride (internally) kullanır.

///

## `yield` ile Bir Veritabanı Dependency'si { #a-database-dependency-with-yield }

Örneğin bunu, bir veritabanı session'ı oluşturmak ve iş bittikten sonra kapatmak için kullanabilirsiniz.

Response oluşturulmadan önce yalnızca `yield` satırına kadar olan (ve `yield` dahil) kod çalıştırılır:

{* ../../docs_src/dependencies/tutorial007.py hl[2:4] *}

`yield` edilen değer, *path operation*'lara ve diğer dependency'lere enjekte edilen (injected) değerdir:

{* ../../docs_src/dependencies/tutorial007.py hl[4] *}

Response'dan sonra `yield` satırını takip eden kod çalıştırılır:

{* ../../docs_src/dependencies/tutorial007.py hl[5:6] *}

/// tip | İpucu

`async` ya da normal fonksiyonlar kullanabilirsiniz.

**FastAPI**, normal dependency'lerde olduğu gibi her ikisinde de doğru şekilde davranır.

///

## Lifespan Dependency'leri { #lifespan-dependencies }

Yukarıdaki veritabanı session'ı tek bir request'e aittir. Bazı kaynakların ise uygulamanın başlangıcından kapanışına kadar tüm **lifespan** (yaşam süresi) boyunca açık kalması gerekir.

Örneğin, `get_http_client()` fonksiyonunun bir HTTP client açıp `yield` ile döndürdüğünü varsayalım. `Depends(get_http_client, scope="lifespan")` kullanıldığında FastAPI, dependency'yi başlangıçta bir kez çağırır, client'ı request'ler arasında paylaştırır ve kapanışta `yield` sonrasındaki temizleme kodunu çalıştırır.

Daha fazla bilgi için gelişmiş kılavuzdaki [Lifespan Dependency'leri](../../advanced/lifespan.md) bölümünü okuyabilirsiniz.

## `yield` ve `try` ile Bir Dependency { #a-dependency-with-yield-and-try }

`yield` kullanan bir dependency içinde bir `try` bloğu kullanırsanız, dependency kullanılırken fırlatılan (raised) herhangi bir exception'ı alırsınız.

Örneğin, başka bir dependency'de veya bir *path operation* içinde çalışan bir kod, bir veritabanı transaction'ını "rollback" yaptıysa ya da başka bir exception oluşturduysa, o exception dependency'nizde size gelir.

Dolayısıyla `except SomeException` ile dependency içinde o spesifik exception'ı yakalayabilirsiniz.

Aynı şekilde, exception olsun ya da olmasın çıkış (exit) adımlarının çalıştırılmasını garanti etmek için `finally` kullanabilirsiniz.

{* ../../docs_src/dependencies/tutorial007.py hl[3,5] *}

## `yield` ile Alt Dependency'ler { #sub-dependencies-with-yield }

Her boyutta ve şekilde alt dependency'ler ve alt dependency "ağaçları" (trees) oluşturabilirsiniz; bunların herhangi biri veya hepsi `yield` kullanabilir.

**FastAPI**, `yield` kullanan her dependency'deki "exit code"'un doğru sırayla çalıştırılmasını sağlar.

Örneğin, `dependency_c`, `dependency_b`'ye; `dependency_b` de `dependency_a`'ya bağlı olabilir:

{* ../../docs_src/dependencies/tutorial008.py hl[6,14,22] *}

Ve hepsi `yield` kullanabilir.

Bu durumda `dependency_c`, exit code'unu çalıştırabilmek için `dependency_b`'den gelen değerin (burada `dep_b`) hâlâ erişilebilir olmasına ihtiyaç duyar.

Aynı şekilde `dependency_b` de exit code'u için `dependency_a`'dan gelen değerin (burada `dep_a`) erişilebilir olmasına ihtiyaç duyar.

{* ../../docs_src/dependencies/tutorial008.py hl[18:19,26:27] *}

Benzer şekilde, bazı dependency'ler `yield`, bazıları `return` kullanabilir ve bunların bazıları diğerlerine bağlı olabilir.

Ayrıca birden fazla `yield` kullanan dependency gerektiren tek bir dependency'niz de olabilir, vb.

**FastAPI** her şeyin doğru sırada çalışmasını sağlar.

/// note | Teknik Detaylar

Bu, Python'un [Context Managers](https://docs.python.org/3/library/contextlib.html) yapısı sayesinde çalışır.

**FastAPI** bunu sağlamak için içeride onları kullanır.

///

## `yield` ve `HTTPException` ile Dependency'ler { #dependencies-with-yield-and-httpexception }

`yield` kullanan dependency'lerde `try` bloklarıyla bazı kodları çalıştırıp ardından `finally` sonrasında exit code çalıştırabileceğinizi gördünüz.

Ayrıca `except` ile fırlatılan exception'ı yakalayıp onunla bir şey yapabilirsiniz.

Örneğin `HTTPException` gibi farklı bir exception fırlatabilirsiniz.

/// tip | İpucu

Bu biraz ileri seviye bir tekniktir ve çoğu durumda gerçekten ihtiyaç duymazsınız; çünkü exception'ları (`HTTPException` dahil) uygulamanızın geri kalan kodundan, örneğin *path operation function* içinden fırlatabilirsiniz.

Ama ihtiyaç duyarsanız diye burada. 🤓

///

{* ../../docs_src/dependencies/tutorial008b.py hl[18:22,31] *}

Exception yakalayıp buna göre özel bir response oluşturmak istiyorsanız bir [Özel Exception Handler](../handling-errors.md#install-custom-exception-handlers) oluşturun.

## `yield` ve `except` ile Dependency'ler { #dependencies-with-yield-and-except }

`yield` kullanan bir dependency içinde `except` ile bir exception yakalar ve bunu tekrar fırlatmazsanız (ya da yeni bir exception fırlatmazsanız), FastAPI normal Python'da olduğu gibi bir exception olduğunu fark edemez:

{* ../../docs_src/dependencies/tutorial008c.py hl[15:16] *}

Bu durumda client, biz `HTTPException` veya benzeri bir şey fırlatmadığımız için olması gerektiği gibi *HTTP 500 Internal Server Error* response'u görür; ancak server **hiç log üretmez** ve hatanın ne olduğuna dair başka bir işaret de olmaz. 😱

### `yield` ve `except` Kullanan Dependency'lerde Her Zaman `raise` Edin { #always-raise-in-dependencies-with-yield-and-except }

`yield` kullanan bir dependency içinde bir exception yakalarsanız, başka bir `HTTPException` veya benzeri bir şey fırlatmıyorsanız, **orijinal exception'ı tekrar raise etmelisiniz**.

Aynı exception'ı `raise` ile tekrar fırlatabilirsiniz:

{* ../../docs_src/dependencies/tutorial008d.py hl[17] *}

Artık client yine aynı *HTTP 500 Internal Server Error* response'unu alır, ama server log'larda bizim özel `InternalError`'ımızı görür. 😎

## `yield` Kullanan Dependency'lerin Çalıştırılması { #execution-of-dependencies-with-yield }

Bu diyagram, tek bir request'in akışını yukarıdan aşağıya gösterir. Request kapsamındaki dependency, `yield` ile bir veritabanı session'ı döndürür. Her session, bağlantısını başlangıçta bir lifespan dependency'sinin oluşturduğu havuzdan alır.

```mermaid
sequenceDiagram

participant client as Client
participant handler as Exception handler
participant dep as Dependency with yield
participant operation as Path Operation
participant tasks as Background tasks

    Note over client,tasks: At startup, a lifespan dependency creates and yields the shared connection pool
    Note over client,operation: Can raise exceptions, including HTTPException
    client ->> dep: Start request
    Note over dep: Get a connection from the pool
    opt raise Exception
        dep -->> handler: Raise Exception
        handler -->> client: HTTP error response
    end
    dep ->> operation: Yield the session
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
    Note over dep: Return the connection to the pool
    Note over client,tasks: At shutdown, the lifespan dependency closes the pool
```

/// note | Not

Client'a yalnızca **tek bir response** gönderilir. Bu, error response'lardan biri olabilir ya da *path operation*'dan dönen response olabilir.

Bu response'lardan biri gönderildikten sonra başka bir response gönderilemez.

///

/// tip | İpucu

Bir *path operation function*, `HTTPException` dahil herhangi bir exception fırlatırsa FastAPI, bunu o request için başlattığı `yield` kullanan dependency'lere geri aktarır. Çoğu durumda, doğru şekilde ele alındığından emin olmak için `yield` kullanan dependency'den aynı exception'ı (veya yeni bir tanesini) yeniden raise etmek istersiniz.

///

## Erken Çıkış ve `scope` { #early-exit-and-scope }

Normalde `yield` kullanan dependency'lerin exit code'u, client'a response gönderildikten **sonra** çalıştırılır.

Ama *path operation function*'dan döndükten sonra dependency'yi kullanmayacağınızı biliyorsanız, `Depends(scope="function")` kullanarak FastAPI'ye dependency'yi *path operation function* döndükten sonra kapatmasını, ancak **response gönderilmeden önce** kapatmasını söyleyebilirsiniz.

{* ../../docs_src/dependencies/tutorial008e.py hl[12,16] *}

`Depends()` şu değerleri alabilen bir `scope` parametresi alır:

* `"function"`: dependency'yi request'i işleyen *path operation function* çalışmadan önce başlat, *path operation function* bittikten sonra bitir, ancak response client'a geri gönderilmeden **önce** sonlandır. Yani dependency fonksiyonu, *path operation **function***'ın **etrafında** çalıştırılır.
* `"request"`: dependency'yi request'i işleyen *path operation function* çalışmadan önce başlat (`"function"` kullanımına benzer), ancak response client'a geri gönderildikten **sonra** sonlandır. Yani dependency fonksiyonu, **request** ve response döngüsünün **etrafında** çalıştırılır.
* `"lifespan"`: [Lifespan Dependency'leri](#lifespan-dependencies) bölümünde olduğu gibi, başlangıçtan kapanışa kadar request'lerin ortak bir değeri paylaşmasını sağlar.

Belirtilmezse ve dependency `yield` kullanıyorsa, varsayılan olarak `scope` `"request"` olur.

### Alt dependency'ler için `scope` { #scope-for-sub-dependencies }

`yield` kullanan bir dependency'nin alt dependency'leri, temizleme işlemi tamamlanana kadar erişilebilir kalmalıdır.

* Bir `"lifespan"` dependency'si yalnızca diğer `"lifespan"` dependency'lerini kullanabilir. FastAPI, kapanışta bunların temizleme kodunu ters sırayla çalıştırır.
* `yield` kullanan bir `"request"` dependency'si, `"request"` veya `"lifespan"` dependency'lerini kullanabilir.
* Bir `"function"` dependency'si üç kapsamı da kullanabilir.

Örneğin, request kapsamındaki bir dependency, paylaşılan bir veritabanı bağlantı havuzunu kullanarak session oluşturabilir. Ardından function kapsamındaki bir dependency, request kapsamındaki dependency'nin `yield` ile döndürdüğü değeri kullanabilir.

```mermaid
sequenceDiagram

participant client as Client
participant app as FastAPI
participant life as scope="lifespan"
participant dep_req as scope="request"
participant dep_func as scope="function"

    app ->> life: Create connection pool at startup
    life -->> app: Yield connection pool
    loop Each request
        client ->> app: Send request
        app ->> dep_req: Pass shared connection pool
        dep_req -->> app: Yield request-scoped value
        app ->> dep_func: Pass request-scoped value
        dep_func -->> app: Yield function-scoped value
        app ->> app: Run path operation
        app ->> dep_func: Run cleanup after yield
        app -->> client: Send response
        app ->> dep_req: Run cleanup after yield
    end
    app ->> life: Close connection pool at shutdown
```

## `yield`, `HTTPException`, `except` ve Background Tasks ile Dependency'ler { #dependencies-with-yield-httpexception-except-and-background-tasks }

`yield` kullanan dependency'ler, zaman içinde farklı kullanım senaryolarını kapsamak ve bazı sorunları düzeltmek için gelişti.

FastAPI'nin farklı sürümlerinde nelerin değiştiğini görmek isterseniz, gelişmiş kılavuzda şu bölümü okuyabilirsiniz: [Gelişmiş Dependency'ler - `yield`, `HTTPException`, `except` ve Background Tasks ile Dependency'ler](../../advanced/advanced-dependencies.md#dependencies-with-yield-httpexception-except-and-background-tasks).

## Context Managers { #context-managers }

### "Context Managers" Nedir? { #what-are-context-managers }

"Context Managers", `with` ifadesiyle kullanabildiğiniz Python nesneleridir.

Örneğin, [bir dosyayı okumak için `with` kullanabilirsiniz](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files):

```Python
with open("./somefile.txt") as f:
    contents = f.read()
    print(contents)
```

Temelde `open("./somefile.txt")`, "Context Manager" olarak adlandırılan bir nesne oluşturur.

`with` bloğu bittiğinde, exception olsa bile dosyanın kapatılmasını garanti eder.

`yield` ile bir dependency oluşturduğunuzda, **FastAPI** içeride bunun için bir context manager oluşturur ve bazı ilgili başka araçlarla birleştirir.

### Decorator Uygulanmış Bir Fonksiyonu Dependency Olarak Kullanma { #use-a-decorated-function-as-a-dependency }

`yield` kullanan ve `@contextlib.contextmanager` veya `@contextlib.asynccontextmanager` ile decorate edilmiş bir dependency'niz varsa, fonksiyonun kendisini `Depends()` içine geçirebilirsiniz. FastAPI context manager'a girer, fonksiyonun `yield` ile döndürdüğü değeri enjekte eder ve dependency'nin kapsamı sona erdiğinde temizleme kodunu çalıştırır.

Örneğin, bir lifespan dependency'si ile request'ler arasında bir HTTP client paylaşabilirsiniz.

{* ../../docs_src/dependencies/tutorial010b.py hl[10:13,16] *}

Burada FastAPI, başlangıçta tek bir client açar ve kapanışta kapatır. Varsayılan request kapsamında ise dependency'yi kullanan her request için yeni bir client oluşturulur.

Yalnızca FastAPI için bir dependency yazıyorsanız decorator kullanmayabilirsiniz. Aynı fonksiyonu bir `with` veya `async with` bloğunda da çağırmak istiyorsanız decorator kullanın.

### `yield` kullanan dependency'lerde context manager kullanma { #using-context-managers-in-dependencies-with-yield }

/// warning | Uyarı

Bu, az çok "ileri seviye" bir fikirdir.

**FastAPI**'ye yeni başlıyorsanız şimdilik bunu atlamak isteyebilirsiniz.

///

Python'da Context Manager'ları, [iki method'a sahip bir class oluşturarak: `__enter__()` ve `__exit__()`](https://docs.python.org/3/reference/datamodel.html#context-managers) yaratabilirsiniz.

Ayrıca dependency fonksiyonunun içinde `with` veya `async with` ifadeleri kullanarak **FastAPI**'de `yield` kullanan dependency'lerin içinde de kullanabilirsiniz:

{* ../../docs_src/dependencies/tutorial010.py hl[1:9,13] *}
