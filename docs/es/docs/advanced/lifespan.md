# Dependencias de lifespan { #lifespan-dependencies }

Usa `Depends(your_dependency, scope="lifespan")` para crear un recurso una sola vez al iniciar y compartirlo entre requests. Esta es una **dependencia de lifespan**. Su valor permanece disponible durante todo el **lifespan** de la aplicación, desde el inicio hasta el cierre.

Puedes escribir la dependencia con `def` o `async def`. Si el recurso no necesita limpieza, devuélvelo con `return`. En caso contrario, usa `yield` y coloca la limpieza después de `yield`. FastAPI ejecuta esa limpieza al cerrar.

Algunos casos de uso incluyen:

* Pools de conexiones a bases de datos.
* Clientes HTTP.
* Modelos de Machine Learning.

## Comparte un cliente HTTP entre requests { #share-an-http-client-across-requests }

Supongamos que quieres que un verificador de actualizaciones lea la versión más reciente de FastAPI y que los usuarios puedan leer qué cambió. Puedes servir la versión como JSON en `/version` y las Release Notes como texto en `/release-notes`. Ambos necesitan la versión más reciente de GitHub. Compartir un cliente HTTP les permite reutilizar las conexiones abiertas a GitHub.

Instala el cliente HTTP con `uv add httpx2`. Guarda este ejemplo como `main.py` y ejecuta `uv run fastapi dev`.

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

Abre [`/version`](http://127.0.0.1:8000/version) para ver la versión más reciente y luego [`/release-notes`](http://127.0.0.1:8000/release-notes) para leer sobre esa versión.

### Elige qué se ejecuta al iniciar { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` le indica a FastAPI que llame a `github_client()` una sola vez al iniciar. El bloque `async with` abre el cliente y `yield` lo pone a disposición de los requests. Al cerrar, se sale del bloque y se cierra el cliente. Si ejecutas [varios worker processes](../deployment/server-workers.md), cada worker tiene su propio cliente.

Una dependencia de lifespan puede, a su vez, depender de otras dependencias de lifespan. Aquí, `github_client()` necesita la URL de la API de GitHub, así que también declara `github_api_url` con `scope="lifespan"`. FastAPI obtiene primero la URL y se la pasa a `github_client()`.

Ambas *path operations* declaran `get_latest_release()` a través de `ReleaseDep`. Esta dependencia normal usa el cliente compartido para obtener la versión en cada request, por lo que una versión recién publicada aparece sin reiniciar la aplicación.

Para probar ambas rutas con una versión conocida, consulta [Escribir pruebas para dependencias de lifespan](testing-lifespan.md).

### Ejecuta una dependencia para toda la aplicación { #run-a-dependency-for-the-whole-application }

A veces quieres ejecutar una tarea al iniciar aunque ningún endpoint necesite su valor de retorno. Por ejemplo, el [tutorial de SQL](../tutorial/sql-databases.md#create-database-tables-on-startup) registra la función que crea las tablas como una dependencia de la aplicación.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI crea las tablas antes de atender requests. Si la tarea también necesita limpieza, puede usar `yield` de la misma manera que `github_client()`.

Para acceder a la base de datos, puedes compartir un motor o un pool de conexiones entre requests. Dale a cada request su propia [sesión de base de datos](../tutorial/sql-databases.md#create-a-session-dependency) para que pueda confirmar o revertir su propia transacción.

## Routers incluidos y aplicaciones montadas { #included-routers-and-mounted-applications }

Las rutas que añades con `app.include_router()` pertenecen a la aplicación principal. Aunque solo una de esas rutas use una dependencia de lifespan, FastAPI la inicializa cuando se inicia la aplicación.

Una [subaplicación montada](sub-applications.md) tiene su propio lifespan. Iniciar la aplicación principal ejecuta únicamente el lifespan de la aplicación principal.

## Usa un context manager de lifespan { #use-a-lifespan-context-manager }

Para la lógica de inicio y cierre en FastAPI, se recomienda usar [dependencias de lifespan](#share-an-http-client-across-requests), como se explicó anteriormente. Permiten que tus *path operations* y otras dependencias usen los recursos que creas al iniciar a través de `Depends()`.

FastAPI también admite la interfaz de lifespan de más bajo nivel de Starlette. Si ya tienes un manejador de lifespan, o un paquete proporciona uno, puedes pasar esa función directamente a `FastAPI(lifespan=...)`. En el siguiente ejemplo, `@asynccontextmanager` te permite escribir el manejador como una función asíncrona con `yield`.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

En este ejemplo, el código anterior a `yield` pone el modelo a disposición de `/predict`. El código posterior a `yield` elimina los modelos cuando se cierra la aplicación.

Para convertir este ejemplo en una dependencia de lifespan, elimina `@asynccontextmanager` y el parámetro `app` que no se usa. Luego registra la función como una [dependencia de la aplicación](#run-a-dependency-for-the-whole-application).

## Eventos alternativos (obsoletos) { #alternative-events-deprecated }

Los decoradores `@app.on_event("startup")` y `@app.on_event("shutdown")` están obsoletos. Para trasladar la configuración y la limpieza de dos manejadores de eventos a una sola dependencia de lifespan, coloca la configuración antes de `yield` y la limpieza después. Si pasas un manejador de `lifespan` a `FastAPI()`, FastAPI omite los manejadores de eventos obsoletos.

## Detalles técnicos { #technical-details }

El inicio y el cierre de la aplicación forman parte del [protocolo de lifespan de ASGI](https://asgi.readthedocs.io/en/latest/specs/lifespan.html). También puedes leer más sobre los [manejadores de lifespan en Starlette](https://starlette.dev/lifespan/).
