# Lifespan-Abhängigkeiten testen { #testing-lifespan-dependencies }

Um eine *Pfadoperation* zu testen, die eine Lifespan-Abhängigkeit verwendet, führen Sie den Request innerhalb von `with TestClient(app) as client` aus. Beim Betreten des Blocks wird der Startup ausgeführt. Beim Verlassen werden die Aufräumarbeiten ausgeführt.

Zum Beispiel verwenden `/version` und `/release-notes` aus [Lifespan-Abhängigkeiten](lifespan.md#share-an-http-client-across-requests) beide GitHub. Überschreiben Sie den gemeinsam genutzten HTTP-Client einmal, um beide Routen offline mit einem bekannten Release zu testen.

## Mit einer festen GitHub-Response testen { #test-with-a-fixed-github-response }

Geben Sie dem HTTP-Client der App einen `MockTransport`, der für jeden ausgehenden Request `github_response()` aufruft. Die Funktion gibt ein Release mit einer bekannten Version und bekannten Release Notes zurück.

Legen Sie eine leere `__init__.py` und die folgende `test_main.py` neben `main.py` ab, damit der Test die App aus `.main` importieren kann.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

Führen Sie `uv run pytest` aus. FastAPI ermittelt Lifespan-Abhängigkeiten beim Startup, daher setzt der Test `app.dependency_overrides[github_client]` **vor dem Betreten** von `with TestClient(app)`. Innerhalb des Blocks lesen die beiden Requests die Version und die Release Notes aus dem Test-Release. Beim Verlassen des Blocks wird der gemeinsam genutzte HTTP-Client geschlossen. Das Entfernen der [Abhängigkeitsüberschreibung](testing-dependencies.md) in `finally` stellt die ursprüngliche Abhängigkeit für spätere Tests wieder her.

Apps, die einen Lifespan-Handler an `FastAPI(lifespan=...)` übergeben, verwenden dasselbe Muster mit `with TestClient(app)`.
