# Зависимости с yield { #dependencies-with-yield }

FastAPI поддерживает зависимости, которые выполняют некоторые <dfn title='иногда также называемые "код выхода", "код очистки", "код завершения", "код закрытия", "код выхода менеджера контекста" и т.п.'>дополнительные шаги после завершения</dfn>.

Для этого используйте `yield` вместо `return`, а дополнительные шаги (код) напишите после него.

/// tip | Подсказка

Убедитесь, что используете `yield` только один раз на одну зависимость.

///

/// note | Технические детали

Любая функция, с которой можно корректно использовать:

* [`@contextlib.contextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.contextmanager) или
* [`@contextlib.asynccontextmanager`](https://docs.python.org/3/library/contextlib.html#contextlib.asynccontextmanager)

будет корректной для использования в качестве зависимости **FastAPI**.

На самом деле, FastAPI использует эти два декоратора внутренне.

///

## Зависимость базы данных с помощью `yield` { #a-database-dependency-with-yield }

Например, с его помощью можно создать сессию работы с базой данных и закрыть её после завершения.

Перед созданием HTTP-ответа будет выполнен только код до и включая оператор `yield`:

{* ../../docs_src/dependencies/tutorial007.py hl[2:4] *}

Значение, полученное из `yield`, внедряется в *операции пути* и другие зависимости:

{* ../../docs_src/dependencies/tutorial007.py hl[4] *}

Код, следующий за оператором `yield`, выполняется после HTTP-ответа:

{* ../../docs_src/dependencies/tutorial007.py hl[5:6] *}

/// tip | Подсказка

Можно использовать как `async`, так и обычные функции.

**FastAPI** корректно обработает каждый вариант, так же как и с обычными зависимостями.

///

## Зависимости lifespan { #lifespan-dependencies }

Сессия базы данных выше относится к одному HTTP-запросу. Некоторые ресурсы должны оставаться открытыми на протяжении всего **жизненного цикла** приложения, от запуска до завершения работы.

Например, предположим, что `get_http_client()` открывает HTTP-клиент и возвращает его через `yield`. При использовании `Depends(get_http_client, scope="lifespan")` FastAPI вызывает зависимость один раз при запуске, использует общий клиент для HTTP-запросов и выполняет код очистки после `yield` при завершении работы.

Подробнее об этом можно прочитать в продвинутом руководстве по [зависимостям lifespan](../../advanced/lifespan.md).

## Зависимость с `yield` и `try` { #a-dependency-with-yield-and-try }

Если использовать блок `try` в зависимости с `yield`, то вы получите любое исключение, которое было выброшено при использовании зависимости.

Например, если какой-то код в какой-то момент в середине, в другой зависимости или в *операции пути*, сделал "откат" транзакции базы данных или создал любое другое исключение, то вы получите это исключение в своей зависимости.

Таким образом, можно искать конкретное исключение внутри зависимости с помощью `except SomeException`.

Точно так же можно использовать `finally`, чтобы убедиться, что обязательные шаги при выходе выполнены независимо от того, было ли исключение или нет.

{* ../../docs_src/dependencies/tutorial007.py hl[3,5] *}

## Подзависимости с `yield` { #sub-dependencies-with-yield }

Вы можете иметь подзависимости и "деревья" подзависимостей любого размера и формы, и любая из них или все они могут использовать `yield`.

**FastAPI** проследит за тем, чтобы «код выхода» в каждой зависимости с `yield` выполнялся в правильном порядке.

Например, `dependency_c` может зависеть от `dependency_b`, а `dependency_b` — от `dependency_a`:

{* ../../docs_src/dependencies/tutorial008.py hl[6,14,22] *}

И все они могут использовать `yield`.

В этом случае `dependency_c` для выполнения своего кода выхода нуждается в том, чтобы значение из `dependency_b` (здесь `dep_b`) всё ещё было доступно.

И, в свою очередь, `dependency_b` нуждается в том, чтобы значение из `dependency_a` (здесь `dep_a`) было доступно для её кода выхода.

{* ../../docs_src/dependencies/tutorial008.py hl[18:19,26:27] *}

Точно так же можно иметь часть зависимостей с `yield`, часть — с `return`, и какие-то из них могут зависеть друг от друга.

Либо у вас может быть одна зависимость, которая требует несколько других зависимостей с `yield` и т.д.

**FastAPI** проследит за тем, чтобы всё выполнялось в правильном порядке.

/// note | Технические детали

Это работает благодаря [менеджерам контекста](https://docs.python.org/3/library/contextlib.html) в Python.

**FastAPI** использует их внутренне для достижения этого.

///

## Зависимости с `yield` и `HTTPException` { #dependencies-with-yield-and-httpexception }

Вы видели, что можно использовать зависимости с `yield` и иметь блоки `try`, которые пытаются выполнить некоторый код, а затем запускают код выхода в `finally`.

Также вы можете использовать `except`, чтобы поймать вызванное исключение и что-то с ним сделать.

Например, вы можете <abbr title="«raise» дословно - «поднять», но «вызвать», «сгенерировать» или «выбросить» употребляется чаще">вызвать</abbr> другое исключение, например `HTTPException`.

/// tip | Подсказка

Это довольно продвинутая техника, и в большинстве случаев она вам не понадобится, так как вы можете вызывать исключения (включая `HTTPException`) в остальном коде вашего приложения, например, в *функции-обработчике пути*.

Но если понадобится — возможность есть. 🤓

///

{* ../../docs_src/dependencies/tutorial008b.py hl[18:22,31] *}

Если вы хотите перехватывать исключения и формировать на их основе пользовательский HTTP-ответ, создайте [Пользовательский обработчик исключений](../handling-errors.md#install-custom-exception-handlers).

## Зависимости с `yield` и `except` { #dependencies-with-yield-and-except }

Если вы ловите исключение с помощью `except` в зависимости с `yield` и не вызываете его снова (или не вызываете новое исключение), FastAPI не сможет заметить, что было исключение — так же, как это происходит в обычном Python:

{* ../../docs_src/dependencies/tutorial008c.py hl[15:16] *}

В этом случае клиент получит HTTP-ответ *HTTP 500 Internal Server Error*, как и должно быть, поскольку мы не вызываем `HTTPException` или что-то подобное, но на сервере **не будет никаких логов** или других указаний на то, какая была ошибка. 😱

### Всегда делайте `raise` в зависимостях с `yield` и `except` { #always-raise-in-dependencies-with-yield-and-except }

Если вы ловите исключение в зависимости с `yield`, то, если вы не вызываете другой `HTTPException` или что-то подобное, **вам следует повторно вызвать исходное исключение**.

Вы можете повторно вызвать то же самое исключение с помощью `raise`:

{* ../../docs_src/dependencies/tutorial008d.py hl[17] *}

Теперь клиент получит тот же HTTP-ответ *HTTP 500 Internal Server Error*, но на сервере в логах будет наше пользовательское `InternalError`. 😎

## Выполнение зависимостей с `yield` { #execution-of-dependencies-with-yield }

Эта схема показывает обработку одного HTTP-запроса сверху вниз. Зависимость уровня HTTP-запроса возвращает сессию базы данных через `yield`. Каждая сессия получает соединение из пула, который зависимость lifespan создала при запуске.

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

/// note | Примечание

Клиенту будет отправлен только **один HTTP-ответ**. Это может быть один из HTTP-ответов об ошибке или HTTP-ответ от *операции пути*.

После отправки одного из этих HTTP-ответов никакой другой HTTP-ответ отправить нельзя.

///

/// tip | Подсказка

Если *функция-обработчик пути* вызывает исключение, включая `HTTPException`, FastAPI передаёт его обратно зависимостям с `yield`, в которые он вошёл для этого HTTP-запроса. В большинстве случаев вы захотите повторно вызвать то же самое исключение или новое из зависимости с `yield`, чтобы убедиться, что оно корректно обработано.

///

## Ранний выход и `scope` { #early-exit-and-scope }

Обычно «код выхода» зависимостей с `yield` выполняется **после того, как HTTP-ответ** отправлен клиенту.

Но если вы знаете, что не будете использовать зависимость после возврата из *функции-обработчика пути*, вы можете использовать `Depends(scope="function")`, чтобы сообщить FastAPI, что он должен закрыть зависимость после возврата из *функции-обработчика пути*, но **до того**, как **HTTP-ответ будет отправлен**.

{* ../../docs_src/dependencies/tutorial008e.py hl[12,16] *}

`Depends()` принимает параметр `scope`, который может быть:

* `"function"`: начать зависимость до *функции-обработчика пути*, которая обрабатывает HTTP-запрос, завершить зависимость после окончания *функции-обработчика пути*, но **до того**, как HTTP-ответ будет отправлен обратно клиенту. То есть функция зависимости будет выполнена **вокруг** ***функции**-обработчика пути*.
* `"request"`: начать зависимость до *функции-обработчика пути*, которая обрабатывает HTTP-запрос (как и при использовании `"function"`), но завершить **после** того, как HTTP-ответ будет отправлен обратно клиенту. То есть функция зависимости будет выполнена **вокруг** цикла HTTP-запроса (**request**) и HTTP-ответа.
* `"lifespan"` позволяет HTTP-запросам использовать общее значение от запуска до завершения работы, как в разделе о [зависимостях lifespan](#lifespan-dependencies).

Если не указано и в зависимости есть `yield`, по умолчанию будет `scope` со значением `"request"`.

### `scope` для подзависимостей { #scope-for-sub-dependencies }

Зависимости с `yield` необходимо, чтобы её подзависимости оставались доступными до завершения её кода очистки.

* Зависимость со значением `"lifespan"` может использовать только другие зависимости со значением `"lifespan"`. FastAPI выполняет их код очистки в обратном порядке при завершении работы.
* Зависимость с `yield` и значением `"request"` может использовать зависимости со значением `"request"` или `"lifespan"`.
* Зависимость со значением `"function"` может использовать все три области действия.

Например, зависимость уровня HTTP-запроса может создать сессию, используя общий пул соединений с базой данных. Затем зависимость уровня функции может использовать значение, возвращённое через `yield` зависимостью уровня HTTP-запроса.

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

## Зависимости с `yield`, `HTTPException`, `except` и фоновыми задачами { #dependencies-with-yield-httpexception-except-and-background-tasks }

Зависимости с `yield` со временем эволюционировали, чтобы покрыть разные сценарии и исправить некоторые проблемы.

Если вы хотите посмотреть, что менялось в разных версиях FastAPI, вы можете прочитать об этом подробнее в продвинутом руководстве: [Продвинутые зависимости — зависимости с `yield`, `HTTPException`, `except` и фоновыми задачами](../../advanced/advanced-dependencies.md#dependencies-with-yield-httpexception-except-and-background-tasks).

## Менеджеры контекста { #context-managers }

### Что такое «менеджеры контекста» { #what-are-context-managers }

«Менеджеры контекста» — это любые объекты Python, которые можно использовать в операторе `with`.

Например, [можно использовать `with` для чтения файла](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files):

```Python
with open("./somefile.txt") as f:
    contents = f.read()
    print(contents)
```

Под капотом вызов `open("./somefile.txt")` создаёт объект, называемый «менеджером контекста».

Когда блок `with` завершается, он обязательно закрывает файл, даже если были исключения.

Когда вы создаёте зависимость с `yield`, **FastAPI** внутренне создаёт для неё менеджер контекста и сочетает его с некоторыми другими связанными инструментами.

### Использование декорированной функции в качестве зависимости { #use-a-decorated-function-as-a-dependency }

Если у вас есть зависимость, которая использует `yield` и декорирована с помощью `@contextlib.contextmanager` или `@contextlib.asynccontextmanager`, вы можете передать саму функцию в `Depends()`. FastAPI входит в менеджер контекста, внедряет значение, возвращённое функцией через `yield`, и выполняет код очистки, когда заканчивается область действия зависимости.

Например, с помощью зависимости lifespan можно использовать общий HTTP-клиент для HTTP-запросов.

{* ../../docs_src/dependencies/tutorial010b.py hl[10:13,16] *}

Здесь FastAPI открывает один клиент при запуске и закрывает его при завершении работы. При использовании области действия уровня HTTP-запроса, заданной по умолчанию, каждый HTTP-запрос, использующий зависимость, получает новый клиент.

Можно не добавлять декоратор, если вы пишете зависимость только для FastAPI. Используйте декоратор, если вы также хотите вызывать ту же функцию в блоке `with` или `async with`.

### Использование менеджеров контекста в зависимостях с `yield` { #using-context-managers-in-dependencies-with-yield }

/// warning | Внимание

Это, более или менее, «продвинутая» идея.

Если вы только начинаете работать с **FastAPI**, то лучше пока пропустить этот пункт.

///

В Python можно создавать менеджеры контекста, [создав класс с двумя методами: `__enter__()` и `__exit__()`](https://docs.python.org/3/reference/datamodel.html#context-managers).

Их также можно использовать внутри зависимостей **FastAPI** с `yield`, применяя операторы
`with` или `async with` внутри функции зависимости:

{* ../../docs_src/dependencies/tutorial010.py hl[1:9,13] *}
