# Requestbody-Limits { #request-body-limits }

Stellen Sie sich vor, Ihre Anwendung empfängt kleine JSON-Requests, aber Sie möchten Benutzern auch erlauben, größere Dateien hochzuladen.

Sie können `max_body_size` in Bytes festlegen, wenn Sie Ihre `FastAPI`-Anwendung erstellen. Anschließend können Sie ein anderes Limit für einen `APIRouter` oder eine einzelne *Pfadoperation* festlegen.

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items` verwendet das Limit der Anwendung von 1 MiB (`1024 * 1024` Bytes).
* `POST /uploads/` verwendet das Limit des Routers von 100 MiB.
* `POST /uploads/small` hat ein eigenes Limit von 10 MiB.

## Was zählt zum Limit? { #what-counts-toward-the-limit }

Das Limit gilt für den **gesamten Requestbody**. Wenn Sie zwei Dateien im selben Request hochladen, zählen beide Dateien, alle Formularfelder und die zur Codierung des Multipart-Formulars verwendeten Bytes zu diesem einen Limit. Die URL und die Requestheader gehören nicht zum Body.

**FastAPI** zählt die gelesenen Bytes, auch wenn der Client den Body in Teilen ohne einen `Content-Length`-Header sendet. Wenn ein Lesevorgang das Limit überschreitet, hört FastAPI auf zu lesen und gibt eine HTTP-Response **413 Content Too Large** zurück, sofern die Response noch nicht begonnen hat.

Wenn Ihre *Pfadoperation* den Body selbst liest, kann ihre Ausführung beginnen, bevor FastAPI die Gesamtgröße kennt. Wenn Sie beispielsweise einen Upload in eine temporäre Datei streamen, lesen Sie ihn vollständig ein, bevor Sie die Datei veröffentlichen.

Bei [`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile) kann eine Datei mit zunehmender Größe vom Arbeitsspeicher auf die Festplatte verschoben werden. Ihr Inhalt zählt weiterhin zu demselben Limit.

## Einen Defaultwert für einen Router festlegen { #set-a-default-for-a-router }

Sie können `max_body_size` auch an `include_router()` übergeben. Der eingebundene Router verwendet diesen Defaultwert, sofern er kein eigenes Limit deklariert. Eine *Pfadoperation* kann immer ein eigenes kleineres oder größeres Limit deklarieren.

Wenn Sie `max_body_size` beim Defaultwert `None` belassen, wird das Limit des übergeordneten Routers oder der übergeordneten Anwendung geerbt. Gemountete Anwendungen erben das Limit der übergeordneten Anwendung auf dieselbe Weise. Wenn Sie nirgends ein Limit festlegen, lässt FastAPI die Größe des Bodys unbegrenzt. Verwenden Sie eine positive Ganzzahl für die Anzahl der Bytes oder `0`, um nur einen leeren Body zuzulassen.

/// note | Middleware, die den Body liest

Wenn Ihre Middleware den Body liest, bevor FastAPI eine *Pfadoperation* auswählt, gilt für diesen Lesevorgang das Limit der Anwendung. Im obigen Beispiel würde eine Middleware, die `await request.body()` aufruft, einen Upload von 2 MiB ablehnen, bevor dieser den Router erreicht, der 100 MiB erlaubt.

Wenn die Middleware den Request an eine gemountete Anwendung weitergibt, gilt das Limit der gemounteten Anwendung auch für die bereits gelesenen Bytes.

Wenn Ihre Middleware diese Uploads lesen muss, legen Sie das Limit der Anwendung groß genug dafür fest und setzen Sie kleinere Limits für die *Pfadoperationen*, die diese benötigen.

///

## Limits für Formularfelder und Dateien festlegen { #set-limits-for-form-fields-and-files }

Sie können Limits für Formularfelder und Dateien in der Konfiguration `form_limits` festlegen.

Jede Einstellung wird unabhängig vererbt, sodass Sie nur die benötigten Limits überschreiben können: in der Anwendung, in einem Router, in `include_router()` oder in einer einzelnen *Pfadoperation*.

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields` legt die maximale Anzahl von Textfeldern fest. Der Defaultwert ist 1.000.
* `max_files` legt die maximale Anzahl von Dateien in einem Multipart-Formular fest. Der Defaultwert ist 1.000.
* `max_part_size` legt die maximale Größe jedes Textfelds in Bytes fest. Der Defaultwert ist 1 MiB. Bei URL-codierten Formularen zählt Starlette den codierten Namen und den codierten Wert zusammen.

FastAPI übergibt diese Einstellungen an Starlette, wenn es einen Request für einen Parameter vom Typ `Form`, `File` oder `UploadFile` parst, einschließlich Parametern in Abhängigkeiten. Das Überschreiten eines Parser-Limits führt zu HTTP 400. Verwenden Sie `max_body_size`, um den gesamten Request zu begrenzen, einschließlich der Inhalte hochgeladener Dateien.

Wenn Sie ein Formular selbst parsen, übergeben Sie Ihre Limits beim ersten Aufruf von `request.form()`. Starlette speichert das geparste Formular für diesen Request zwischen.
