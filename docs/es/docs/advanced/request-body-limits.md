# Límites del request body { #request-body-limits }

Imagina que tu app recibe requests JSON pequeños, pero también quieres permitir que los usuarios suban archivos más grandes.

Puedes establecer `max_body_size` en bytes al crear tu app de `FastAPI`. Luego puedes establecer un límite diferente para un `APIRouter` o para una sola *path operation*.

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` usa el límite de la app de 1 MiB (`1024 * 1024` bytes).
* `POST /uploads/` usa el límite del router de 100 MiB.
* `POST /uploads/small` tiene su propio límite de 10 MiB.

## ¿Qué cuenta para el límite? { #what-counts-toward-the-limit }

El límite se aplica al **request body completo**. Si subes dos archivos en el mismo request, ambos archivos, todos los campos del formulario y los bytes usados para codificar el formulario multipart cuentan para ese único límite. La URL y los headers del request quedan fuera del body.

**FastAPI** cuenta los bytes que lee, incluso si el cliente envía el body en fragmentos sin un header `Content-Length`. Si una lectura supera el límite, FastAPI deja de leer y devuelve un response HTTP **413 Content Too Large** si el response aún no ha comenzado.

Si tu *path operation* lee el body por su cuenta, puede empezar a ejecutarse antes de que FastAPI conozca el tamaño total. Por ejemplo, si estás guardando una subida en un archivo temporal mediante streaming, termina de leerla antes de publicar el archivo.

Con [`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile), un archivo puede pasar de la memoria al disco a medida que crece. Su contenido sigue contando para el mismo límite.

## Establece un valor por defecto para un router { #set-a-default-for-a-router }

También puedes pasar `max_body_size` a `include_router()`. El router incluido usa ese valor por defecto a menos que declare su propio límite. Una *path operation* siempre puede declarar su propio límite, ya sea menor o mayor.

Si dejas `max_body_size` con su valor por defecto de `None`, hereda el límite del router o de la app que lo contiene. Las apps montadas heredan el límite de la app principal de la misma manera. Si no estableces un límite en ningún lugar, FastAPI deja el tamaño del body sin límite. Usa un entero positivo para el número de bytes, o `0` para permitir únicamente un body vacío.

/// note | Middleware que lee el body

Si tu middleware lee el body antes de que FastAPI seleccione una *path operation*, el límite de la app se aplica a esa lectura. En el ejemplo anterior, un middleware que llame a `await request.body()` rechazaría una subida de 2 MiB antes de que llegue al router que permite 100 MiB.

Si el middleware pasa el request a una app montada, el límite de la app montada también se aplica a los bytes ya leídos.

Si tu middleware necesita leer esas subidas, establece un límite para la app lo suficientemente grande para ellas y establece límites menores en las *path operations* que los necesiten.

///

## Establece límites para los campos del formulario y los archivos { #set-limits-for-form-fields-and-files }

Puedes establecer límites para los campos del formulario y los archivos en la configuración `form_limits`.

Cada ajuste se hereda de forma independiente, así que puedes sobrescribir solo los límites que necesites en la app, en un router, en `include_router()` o en una sola *path operation*.

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` establece el número máximo de campos de texto. El valor por defecto es 1000.
* `max_files` establece el número máximo de archivos en un formulario multipart. El valor por defecto es 1000.
* `max_part_size` establece el tamaño máximo en bytes de cada campo de texto. El valor por defecto es 1 MiB. Para los formularios codificados como URL, Starlette cuenta juntos el nombre y el valor codificados.

FastAPI pasa estos ajustes a Starlette cuando hace parsing de un request para un parámetro `Form`, `File` o `UploadFile`, incluidos los parámetros en dependencias. Superar un límite del parser devuelve HTTP 400. Usa `max_body_size` para limitar el request completo, incluido el contenido de los archivos subidos.

Si haces parsing de un formulario por tu cuenta, pasa tus límites a la primera llamada a `request.form()`. Starlette guarda en caché el formulario procesado en ese request.
