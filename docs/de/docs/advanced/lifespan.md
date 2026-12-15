# Lifespan-Abhängigkeiten { #lifespan-dependencies }

Verwenden Sie `Depends(your_dependency, scope="lifespan")`, um eine Ressource einmalig beim Startup zu erstellen und über Requests hinweg gemeinsam zu nutzen. Das ist eine **Lifespan-Abhängigkeit**. Ihr Wert bleibt während des gesamten **Lifespans** der Anwendung verfügbar, vom Startup bis zum Shutdown.

Sie können die Abhängigkeit mit `def` oder `async def` schreiben. Wenn die Ressource keine Bereinigung benötigt, geben Sie sie mit `return` zurück. Andernfalls stellen Sie sie mit `yield` bereit und platzieren Sie die Bereinigung nach `yield`. FastAPI führt diese Bereinigung beim Shutdown aus.

Einige Anwendungsfälle sind:

* Datenbankverbindungspools.
* HTTP-Clients.
* Machine-Learning-Modelle.

## Einen HTTP-Client über Requests hinweg gemeinsam nutzen { #share-an-http-client-across-requests }

Angenommen, Sie möchten, dass eine Updateprüfung die neueste FastAPI-Version abruft und Benutzer nachlesen können, was sich geändert hat. Sie können die Version als JSON unter `/version` und die Release Notes als Text unter `/release-notes` bereitstellen. Beide benötigen das neueste Release von GitHub. Durch die gemeinsame Nutzung eines HTTP-Clients können sie offene Verbindungen zu GitHub wiederverwenden.

Installieren Sie den HTTP-Client mit `uv add httpx2`. Speichern Sie dieses Beispiel als `main.py` und führen Sie `uv run fastapi dev` aus.

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

Öffnen Sie [`/version`](http://127.0.0.1:8000/version), um die neueste Version anzuzeigen, und anschließend [`/release-notes`](http://127.0.0.1:8000/release-notes), um mehr über dieses Release zu erfahren.

### Auswählen, was beim Startup ausgeführt wird { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")` weist FastAPI an, `github_client()` einmalig beim Startup aufzurufen. Der `async with`-Block öffnet den Client, und `yield` stellt ihn für Requests bereit. Beim Shutdown wird der Block verlassen und der Client geschlossen. Wenn Sie [mehrere Workerprozesse](../deployment/server-workers.md) ausführen, hat jeder Worker seinen eigenen Client.

Eine Lifespan-Abhängigkeit kann ihrerseits von anderen Lifespan-Abhängigkeiten abhängen. Hier benötigt `github_client()` die URL der GitHub-API und deklariert deshalb auch `github_api_url` mit `scope="lifespan"`. FastAPI ermittelt zuerst die URL und übergibt sie an `github_client()`.

Beide *Pfadoperationen* deklarieren `get_latest_release()` über `ReleaseDep`. Diese reguläre Abhängigkeit verwendet den gemeinsam genutzten Client, um das Release bei jedem Request abzurufen. So erscheint eine neu veröffentlichte Version, ohne dass die Anwendung neu gestartet werden muss.

Wie Sie beide Routen mit einem bekannten Release testen, erfahren Sie unter [Lifespan-Abhängigkeiten testen](testing-lifespan.md).

### Eine Abhängigkeit für die gesamte Anwendung ausführen { #run-a-dependency-for-the-whole-application }

Manchmal möchten Sie beim Startup einen Task ausführen, auch wenn kein Endpunkt dessen Rückgabewert benötigt. Beispielsweise registriert das [SQL-Tutorial](../tutorial/sql-databases.md#create-database-tables-on-startup) die Funktion, die die Tabellen erstellt, als Anwendungsabhängigkeit.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI erstellt die Tabellen, bevor es Requests verarbeitet. Wenn der Task auch eine Bereinigung benötigt, kann er `yield` auf die gleiche Weise wie `github_client()` verwenden.

Für den Datenbankzugriff können Sie eine Engine oder einen Verbindungspool über Requests hinweg gemeinsam nutzen. Geben Sie jedem Request seine eigene [Datenbanksession](../tutorial/sql-databases.md#create-a-session-dependency), damit er seine eigene Transaktion committen oder zurückrollen kann.

## Eingebundene Router und gemountete Anwendungen { #included-routers-and-mounted-applications }

Routen, die Sie mit `app.include_router()` hinzufügen, gehören zur Hauptanwendung. Selbst wenn nur eine dieser Routen eine Lifespan-Abhängigkeit verwendet, initialisiert FastAPI diese beim Start der Anwendung.

Eine [gemountete Unteranwendung](sub-applications.md) hat ihren eigenen Lifespan. Beim Start der Hauptanwendung wird nur der Lifespan der Hauptanwendung ausgeführt.

## Einen Lifespan-Kontextmanager verwenden { #use-a-lifespan-context-manager }

Für Startup- und Shutdown-Logik in FastAPI wird empfohlen, [Lifespan-Abhängigkeiten](#share-an-http-client-across-requests) wie oben erklärt zu verwenden. Sie ermöglichen es Ihren *Pfadoperationen* und anderen Abhängigkeiten, die beim Startup erstellten Ressourcen über `Depends()` zu nutzen.

FastAPI unterstützt auch Starlettes systemnähere Lifespan-Schnittstelle. Wenn Sie bereits einen Lifespan-Handler haben oder eine Bibliothek einen bereitstellt, können Sie diese Funktion direkt an `FastAPI(lifespan=...)` übergeben. Im folgenden Beispiel ermöglicht Ihnen `@asynccontextmanager`, den Handler als asynchrone Funktion mit `yield` zu schreiben.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

In diesem Beispiel stellt der Code vor `yield` das Modell für `/predict` bereit. Der Code nach `yield` entfernt die Modelle beim Shutdown der Anwendung.

Um dieses Beispiel in eine Lifespan-Abhängigkeit umzuwandeln, entfernen Sie `@asynccontextmanager` und den ungenutzten Parameter `app`. Registrieren Sie die Funktion anschließend als [Anwendungsabhängigkeit](#run-a-dependency-for-the-whole-application).

## Alternative Events (deprecatet) { #alternative-events-deprecated }

Die Dekoratoren `@app.on_event("startup")` und `@app.on_event("shutdown")` sind deprecatet. Um die Einrichtung und Bereinigung aus zwei Eventhandlern in eine einzige Lifespan-Abhängigkeit zu verschieben, platzieren Sie die Einrichtung vor `yield` und die Bereinigung danach. Wenn Sie einen `lifespan`-Handler an `FastAPI()` übergeben, überspringt FastAPI die deprecateten Eventhandler.

## Technische Details { #technical-details }

Startup und Shutdown der Anwendung sind Teil des [ASGI-Lifespan-Protokolls](https://asgi.readthedocs.io/en/latest/specs/lifespan.html). Sie können auch mehr über [Lifespan-Handler in Starlette](https://starlette.dev/lifespan/) lesen.
