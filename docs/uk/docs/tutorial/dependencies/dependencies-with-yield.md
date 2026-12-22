# Залежності з yield { #dependencies-with-yield }

FastAPI підтримує залежності, які виконують деякі <dfn title='інколи також називається «код виходу», «код очищення», «код завершення», «код закриття», «код виходу менеджера контексту» тощо'>додаткові кроки після завершення</dfn>.

Щоб це зробити, використовуйте `yield` замість `return` і напишіть додаткові кроки (код) після нього.

/// tip | Порада

Переконайтесь, що ви використовуєте `yield` лише один раз на залежність.

///

/// note | Технічні деталі

Будь-яка функція, яку можна використовувати з:

* [`@contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager) або
* [`@contextlib.asynccontextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager)

буде придатною як залежність у **FastAPI**.

Насправді FastAPI використовує ці два декоратори внутрішньо.

///

## Залежність бази даних з `yield` { #a-database-dependency-with-yield }

Наприклад, ви можете використати це, щоб створити сесію бази даних і закрити її після завершення.

Перед створенням відповіді виконується лише код до і включно з оператором `yield`:

{* ../../docs_src/dependencies/tutorial007.py hl[2:4] *}

Значення, передане `yield`, впроваджується в *операції шляху* та інші залежності:

{* ../../docs_src/dependencies/tutorial007.py hl[4] *}

Код після оператора `yield` виконується після відповіді:

{* ../../docs_src/dependencies/tutorial007.py hl[5:6] *}

/// tip | Порада

Можете використовувати як `async`, так і звичайні функції.

**FastAPI** зробить усе правильно з кожною з них, так само як і зі звичайними залежностями.

///

## Залежності тривалості життя { #lifespan-dependencies }

Сесія бази даних вище належить одному запиту. Деякі ресурси мають залишатися відкритими протягом усієї **тривалості життя** застосунку, від запуску до вимкнення.

Наприклад, припустімо, що `get_http_client()` відкриває HTTP-клієнт і передає його через `yield`. З `Depends(get_http_client, scope="lifespan")` FastAPI викликає залежність один раз під час запуску, надає спільний клієнт для всіх запитів і виконує очищення після `yield` під час вимкнення.

Докладніше ви можете прочитати в просунутому навчальному посібнику про [Залежності тривалості життя](../../advanced/lifespan.md).

## Залежність з `yield` та `try` { #a-dependency-with-yield-and-try }

Якщо ви використовуєте блок `try` в залежності з `yield`, ви отримаєте будь-який виняток, який був згенерований під час використання залежності.

Наприклад, якщо якийсь код десь посередині, в іншій залежності або в *операції шляху*, зробив «rollback» транзакції бази даних або створив будь-який інший виняток, ви отримаєте цей виняток у своїй залежності.

Тож ви можете обробити цей конкретний виняток усередині залежності за допомогою `except SomeException`.

Так само ви можете використовувати `finally`, щоб гарантувати виконання завершальних кроків незалежно від того, був виняток чи ні.

{* ../../docs_src/dependencies/tutorial007.py hl[3,5] *}

## Підзалежності з `yield` { #sub-dependencies-with-yield }

Ви можете мати підзалежності та «дерева» підзалежностей будь-якого розміру і форми, і будь-яка або всі з них можуть використовувати `yield`.

**FastAPI** гарантує, що «код виходу» у кожній залежності з `yield` буде виконано в правильному порядку.

Наприклад, `dependency_c` може залежати від `dependency_b`, а `dependency_b` - від `dependency_a`:

{* ../../docs_src/dependencies/tutorial008.py hl[6,14,22] *}

І всі вони можуть використовувати `yield`.

У цьому випадку `dependency_c`, щоб виконати свій завершальний код, потребує, щоб значення з `dependency_b` (тут `dep_b`) все ще було доступним.

І, у свою чергу, `dependency_b` потребує, щоб значення з `dependency_a` (тут `dep_a`) було доступним для свого завершального коду.

{* ../../docs_src/dependencies/tutorial008.py hl[18:19,26:27] *}

Так само ви можете мати деякі залежності з `yield`, а інші - з `return`, і частина з них може залежати від інших.

І ви можете мати одну залежність, яка вимагає кілька інших залежностей з `yield` тощо.

**FastAPI** подбає, щоб усе виконувалося в правильному порядку.

/// note | Технічні деталі

Це працює завдяки Python [Менеджерам контексту](https://docs.python.org/3/library/contextlib.html).

**FastAPI** використовує їх внутрішньо, щоб досягти цього.

///

## Залежності з `yield` та `HTTPException` { #dependencies-with-yield-and-httpexception }

Ви бачили, що можна використовувати залежності з `yield` і мати блоки `try`, які намагаються виконати деякий код, а потім запускають завершальний код після `finally`.

Також можна використовувати `except`, щоб перехопити згенерований виняток і щось із ним зробити.

Наприклад, ви можете підняти інший виняток, як-от `HTTPException`.

/// tip | Порада

Це доволі просунута техніка, і в більшості випадків вона вам не знадобиться, адже ви можете піднімати винятки (включно з `HTTPException`) всередині іншого коду вашого застосунку, наприклад, у *функції операції шляху*.

Але вона є, якщо вам це потрібно. 🤓

///

{* ../../docs_src/dependencies/tutorial008b.py hl[18:22,31] *}

Якщо ви хочете перехоплювати винятки та створювати на їх основі користувацьку відповідь, створіть [Користувацький обробник винятків](../handling-errors.md#install-custom-exception-handlers).

## Залежності з `yield` та `except` { #dependencies-with-yield-and-except }

Якщо ви перехоплюєте виняток за допомогою `except` у залежності з `yield` і не піднімаєте його знову (або не піднімаєте новий виняток), FastAPI не зможе помітити, що стався виняток, так само як це було б у звичайному Python:

{* ../../docs_src/dependencies/tutorial008c.py hl[15:16] *}

У цьому випадку клієнт побачить відповідь *HTTP 500 Internal Server Error*, як і має бути, з огляду на те, що ми не піднімаємо `HTTPException` або подібний виняток, але на сервері **не буде жодних логів** чи інших ознак того, що це була за помилка. 😱

### Завжди використовуйте `raise` у залежностях з `yield` та `except` { #always-raise-in-dependencies-with-yield-and-except }

Якщо ви перехоплюєте виняток у залежності з `yield`, якщо тільки ви не піднімаєте інший `HTTPException` або подібний, **вам слід повторно підняти початковий виняток**.

Ви можете повторно підняти той самий виняток, використовуючи `raise`:

{* ../../docs_src/dependencies/tutorial008d.py hl[17] *}

Тепер клієнт отримає ту саму відповідь *HTTP 500 Internal Server Error*, але сервер матиме наш користувацький `InternalError` у логах. 😎

## Виконання залежностей з `yield` { #execution-of-dependencies-with-yield }

Ця діаграма показує обробку одного запиту зверху вниз. Залежність запиту передає сесію бази даних через `yield`. Кожна сесія отримує з'єднання з пулу, який залежність тривалості життя створила під час запуску.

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

/// note | Примітка

Лише **одна відповідь** буде надіслана клієнту. Це може бути одна з помилкових відповідей або відповідь від *операції шляху*.

Після відправлення однієї з цих відповідей іншу відправити не можна.

///

/// tip | Порада

Якщо *функція операції шляху* піднімає виняток, включно з `HTTPException`, FastAPI передає його назад у залежності з `yield`, у які він увійшов для цього запиту. У більшості випадків ви захочете повторно підняти той самий виняток або новий із залежності з `yield`, щоб переконатися, що його коректно оброблено.

///

## Ранній вихід і `scope` { #early-exit-and-scope }

Зазвичай завершальний код залежностей з `yield` виконується **після того**, як відповідь надіслано клієнту.

Але якщо ви знаєте, що вам не потрібно використовувати залежність після повернення з *функції операції шляху*, ви можете використати `Depends(scope="function")`, щоб сказати FastAPI, що слід закрити залежність після повернення з *функції операції шляху*, але **до** надсилання **відповіді**.

{* ../../docs_src/dependencies/tutorial008e.py hl[12,16] *}

`Depends()` приймає параметр `scope`, який може бути:

* `"function"`: запустити залежність перед *функцією операції шляху*, що обробляє запит, завершити залежність після завершення *функції операції шляху*, але **до** того, як відповідь буде відправлена клієнту. Тобто функція залежності буде виконуватися **навколо** ***функції** операції шляху*.
* `"request"`: запустити залежність перед *функцією операції шляху*, що обробляє запит (подібно до `"function"`), але завершити **після** того, як відповідь буде відправлена клієнту. Тобто функція залежності буде виконуватися **навколо** циклу **запиту** та відповіді.
* `"lifespan"` дозволяє запитам використовувати спільне значення від запуску до вимкнення, як у розділі про [Залежності тривалості життя](#lifespan-dependencies).

Якщо не вказано, і залежність має `yield`, за замовчуванням `scope` дорівнює `"request"`.

### `scope` для підзалежностей { #scope-for-sub-dependencies }

Залежність з `yield` потребує, щоб її підзалежності залишалися доступними до завершення її очищення.

* Залежність `"lifespan"` може використовувати лише інші залежності `"lifespan"`. FastAPI виконує їх очищення у зворотному порядку під час вимкнення.
* Залежність `"request"` з `yield` може використовувати залежності `"request"` або `"lifespan"`.
* Залежність `"function"` може використовувати всі три області дії.

Наприклад, залежність з областю дії запиту може створити сесію, використовуючи спільний пул з'єднань з базою даних. Потім залежність з областю дії функції може використовувати значення, передане через `yield` залежністю з областю дії запиту.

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

## Залежності з `yield`, `HTTPException`, `except` і фоновими задачами { #dependencies-with-yield-httpexception-except-and-background-tasks }

Залежності з `yield` еволюціонували з часом, щоб покрити різні сценарії та виправити деякі проблеми.

Якщо ви хочете дізнатися, що змінювалося в різних версіях FastAPI, прочитайте про це в просунутому посібнику користувача: [Розширені залежності - Залежності з `yield`, `HTTPException`, `except` і фоновими задачами](../../advanced/advanced-dependencies.md#dependencies-with-yield-httpexception-except-and-background-tasks).

## Менеджери контексту { #context-managers }

### Що таке «Менеджери контексту» { #what-are-context-managers }

«Менеджери контексту» - це будь-які Python-об'єкти, які можна використовувати в операторі `with`.

Наприклад, [можна використати `with`, щоб прочитати файл](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files):

```Python
with open("./somefile.txt") as f:
    contents = f.read()
    print(contents)
```

Під капотом `open("./somefile.txt")` створює об'єкт, який називається «Менеджер контексту».

Коли блок `with` завершується, він гарантує закриття файлу, навіть якщо були винятки.

Коли ви створюєте залежність з `yield`, **FastAPI** внутрішньо створить для неї менеджер контексту й поєднає його з іншими пов'язаними інструментами.

### Використовуйте декоровану функцію як залежність { #use-a-decorated-function-as-a-dependency }

Якщо у вас є залежність, яка використовує `yield` і декорована за допомогою `@contextlib.contextmanager` або `@contextlib.asynccontextmanager`, ви можете передати саму функцію в `Depends()`. FastAPI входить у менеджер контексту, впроваджує значення, яке функція передає через `yield`, і виконує очищення, коли завершується область дії залежності.

Наприклад, ви можете використовувати спільний HTTP-клієнт для всіх запитів за допомогою залежності тривалості життя.

{* ../../docs_src/dependencies/tutorial010b.py hl[10:13,16] *}

Тут FastAPI відкриває один клієнт під час запуску й закриває його під час вимкнення. З типовою областю дії запиту кожен запит, який використовує залежність, отримує новий клієнт.

Ви можете не використовувати декоратор, коли пишете залежність лише для FastAPI. Використовуйте декоратор, якщо також хочете викликати ту саму функцію в блоці `with` або `async with`.

### Використання менеджерів контексту в залежностях з `yield` { #using-context-managers-in-dependencies-with-yield }

/// warning | Попередження

Це, загалом, «просунута» ідея.

Якщо ви тільки починаєте з **FastAPI**, можливо, варто наразі пропустити це.

///

У Python ви можете створювати Менеджери контексту, [створивши клас із двома методами: `__enter__()` і `__exit__()`](https://docs.python.org/3/reference/datamodel.html#context-managers).

Ви також можете використовувати їх усередині залежностей **FastAPI** з `yield`, використовуючи
`with` або `async with` у середині функції залежності:

{* ../../docs_src/dependencies/tutorial010.py hl[1:9,13] *}
