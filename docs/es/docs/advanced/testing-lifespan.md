# Escribe pruebas para dependencias de lifespan { #testing-lifespan-dependencies }

Para escribir pruebas para una *path operation* que usa una dependencia de lifespan, haz el request dentro de `with TestClient(app) as client`. Al entrar en el bloque se ejecuta el inicio. Al salir se ejecuta la limpieza.

Por ejemplo, `/version` y `/release-notes` de [Dependencias de lifespan](lifespan.md#share-an-http-client-across-requests) usan GitHub. Sobrescribe el cliente HTTP compartido una sola vez para escribir pruebas para ambas rutas sin conexión con una versión publicada conocida.

## Escribe pruebas con un response fijo de GitHub { #test-with-a-fixed-github-response }

Asigna al cliente HTTP de la aplicación un `MockTransport` que llame a `github_response()` para cada request saliente. La función devuelve una versión publicada con un número de versión y unas Release Notes conocidos.

Coloca un `__init__.py` vacío y el siguiente `test_main.py` junto a `main.py` para que la prueba pueda importar la aplicación desde `.main`.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

Ejecuta `uv run pytest`. FastAPI busca las dependencias de lifespan al inicio, así que la prueba establece `app.dependency_overrides[github_client]` **antes de entrar** en `with TestClient(app)`. Dentro del bloque, los dos requests leen el número de versión y las notas de la versión publicada de prueba. Al salir del bloque se cierra el cliente HTTP compartido. Eliminar la [sobrescritura de la dependencia](testing-dependencies.md) en `finally` restaura la dependencia original para las pruebas posteriores.

Las aplicaciones que pasan un manejador de lifespan a `FastAPI(lifespan=...)` usan el mismo patrón `with TestClient(app)`.
