# Formulardaten { #form-data }


Wenn Sie Felder aus Formularen statt JSON empfangen müssen, können Sie `Form` verwenden.

/// note | Hinweis

Um Formulare zu verwenden, installieren Sie zuerst [`python-multipart`](https://github.com/Kludex/python-multipart).

Fügen Sie es Ihrem Projekt hinzu:

```console
$ uv add python-multipart
```

///

## `Form` importieren { #import-form }

Importieren Sie `Form` von `fastapi`:

{* ../../docs_src/request_forms/tutorial001.py hl[3] *}

## `Form`-Parameter definieren { #define-form-parameters }

Erstellen Sie Formular-Parameter, so wie Sie es auch mit `Body` oder `Query` machen würden:

{* ../../docs_src/request_forms/tutorial001.py hl[9] *}

Zum Beispiel stellt eine der Möglichkeiten, die OAuth2-Spezifikation zu verwenden (genannt „password flow“), die Bedingung, einen `username` und ein `password` als Formularfelder zu senden.

Die <dfn title="Spezifikation">Spezifikation</dfn> erfordert, dass die Felder exakt `username` und `password` genannt werden und als Formularfelder, nicht JSON, gesendet werden.

Mit `Form` haben Sie die gleichen Konfigurationsmöglichkeiten wie mit `Body` (und `Query`, `Path`, `Cookie`), inklusive Validierung, Beispielen, einem Alias (z. B. `user-name` statt `username`), usw.

/// note | Hinweis

`Form` ist eine Klasse, die direkt von `Body` erbt.

///

/// tip | Tipp

Um Formularbodys zu deklarieren, verwenden Sie explizit `Form`, da diese Parameter sonst als Query-Parameter oder Body (JSON)-Parameter interpretiert werden würden.

///

## Boolesche Formularfelder { #boolean-form-fields }

Browser lassen nicht angekreuzte Checkboxen beim Absenden von HTML-Formularen weg. Deklarieren Sie einen booleschen Formular-Parameter mit dem Defaultwert `False`, um `False` zu erhalten, wenn die Checkbox nicht angekreuzt ist:

{* ../../docs_src/request_forms/tutorial002.py hl[9] *}

Eine angekreuzte Checkbox sendet ihren Wert, der standardmäßig `"on"` ist. **FastAPI** akzeptiert `"on"` als `True`.

## Über „Formularfelder“ { #about-form-fields }

HTML-Formulare (`<form></form>`) senden die Daten in einer „speziellen“ Kodierung zum Server, die sich von JSON unterscheidet.

**FastAPI** stellt sicher, dass diese Daten korrekt ausgelesen werden, statt JSON zu erwarten.

/// warning | `Json` in einem Formularfeld

Ein Formularfeld, das JSON enthält, ist weiterhin Teil der Formulardaten. Wenn Sie das Feld mit Pydantics `Json[Item]` deklarieren, parst Pydantic den Text in diesem Feld, nachdem **FastAPI** das Formular gelesen hat. Ein Browser kann das Formular von einem anderen Origin aus ohne CORS-Preflight absenden.

Sie benötigen Pydantics `Json` selten in einem Formularfeld, und wir raten hier von dessen Verwendung ab. Wenn das Absenden des Formulars Daten ändert, sollten Sie berücksichtigen, wie Ihre Anwendung Cross-Site Request Forgery (CSRF) verhindert.

///

/// note | Technische Details

Daten aus Formularen werden normalerweise mit dem <abbr title="Medientyp">„media type“</abbr> `application/x-www-form-urlencoded` kodiert.

Wenn das Formular stattdessen Dateien enthält, werden diese mit `multipart/form-data` kodiert. Im nächsten Kapitel erfahren Sie mehr über die Handhabung von Dateien.

Sie können `Form(media_type="multipart/form-data")` verwenden, um ein Multipart-Formular in OpenAPI zu beschreiben. Beim Kombinieren von Formular-Parametern oder Modellen reicht es aus, dies bei einem Parameter festzulegen.

Wenn Sie mehr über Formularfelder und ihre Kodierungen lesen möchten, besuchen Sie die [<abbr title="Mozilla Developer Network - Mozilla-Entwicklernetzwerk">MDN</abbr>-Webdokumentation für `POST`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST).

///

/// warning | Achtung

Sie können mehrere `Form`-Parameter in einer *Pfadoperation* deklarieren, aber Sie können nicht gleichzeitig auch `Body`-Felder deklarieren, welche Sie als JSON erwarten, da der <abbr title="Request – Anfrage: Daten, die der Client zum Server sendet">Request</abbr> den Body mittels `application/x-www-form-urlencoded` statt `application/json` kodiert.

Das ist keine Limitation von **FastAPI**, sondern Teil des HTTP-Protokolls.

///

## Zusammenfassung { #recap }

Verwenden Sie `Form`, um Eingabe-Parameter für Formulardaten zu deklarieren.
