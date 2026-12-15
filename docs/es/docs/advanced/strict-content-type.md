# Chequeo estricto de Content-Type { #strict-content-type-checking }

Por defecto, **FastAPI** hace el parse de un request body como JSON solo cuando el header `Content-Type` indica JSON, por ejemplo `application/json`.

/// warning | El tipo `Json` de Pydantic

Evita usar el tipo `Json` de Pydantic para los datos de la request.

Para un request body JSON, declara directamente el tipo que esperas, por ejemplo `Item`. No envuelvas el tipo del body en `Json[Item]` de Pydantic.

Ese tipo le pide a Pydantic que decodifique JSON a partir de un string o bytes durante la validación. Un endpoint declarado de esta manera puede aceptar JSON enviado como `text/plain` incluso con `strict_content_type=True`.

Un navegador puede enviar una request de texto plano entre distintos orígenes sin un preflight de CORS. El endpoint puede cambiar el estado incluso si el navegador impide que la página que envía la request lea la response.

///

## Riesgo de CSRF { #csrf-risk }

El chequeo estricto de Content-Type ayuda a proteger los endpoints JSON contra **Cross-Site Request Forgery (CSRF)** cuando una app corre en `localhost` o en una red interna y confía en las requests de esa red sin autenticación.

## Ejemplo de ataque { #example-attack }

Imagina que construyes una forma de ejecutar un agente de IA local.

Provee un API en

```
http://localhost:8000/v1/agents/multivac
```

También hay un frontend en

```
http://localhost:8000
```

/// tip | Consejo

Ten en cuenta que ambos tienen el mismo host.

///

Luego, usando el frontend, puedes hacer que el agente de IA haga cosas en tu nombre.

Como está corriendo **localmente** y no en Internet abierta, decides **no tener ninguna autenticación** configurada, confiando simplemente en el acceso a la red local.

Entonces, uno de tus usuarios podría instalarlo y ejecutarlo localmente.

Después podría abrir un sitio web malicioso, por ejemplo algo como

```
https://evilhackers.example.com
```

Y ese sitio malicioso envía requests usando `fetch()` con un body `Blob` al API local en

```
http://localhost:8000/v1/agents/multivac
```

En este ejemplo, la request no tiene un header `Content-Type` ni otros headers que dispararían un preflight de CORS. El API local acepta requests sin credenciales porque confía en el acceso desde la red local.

Entonces el sitio malicioso podría hacer que el agente de IA local envíe mensajes agresivos al exjefe del usuario... o peor. 😅

## Internet abierta { #open-internet }

Si tu app está en Internet abierta, no “confiarías en la red” ni permitirías que cualquiera envíe requests privilegiadas sin autenticación.

Los atacantes podrían simplemente ejecutar un script para enviar requests a tu API, sin necesidad de interacción del navegador, así que probablemente ya estás asegurando cualquier endpoint privilegiado.

El ejemplo anterior depende de que la red local sea la única protección de la app.

## Permitir requests sin Content-Type { #allowing-requests-without-content-type }

Si necesitas soportar clientes que no envían un header `Content-Type`, puedes desactivar el chequeo estricto configurando `strict_content_type=False`:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

Con esta configuración, las requests sin un header `Content-Type` tendrán su body parseado como JSON, que es el mismo comportamiento de versiones anteriores de FastAPI.

/// note | Nota

Este comportamiento y configuración se añadieron en FastAPI 0.132.0.

///
