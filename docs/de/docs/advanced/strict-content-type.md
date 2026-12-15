# Strikte Content-Type-Prüfung { #strict-content-type-checking }

Standardmäßig parst **FastAPI** einen Requestbody nur dann als JSON, wenn der `Content-Type`-Header JSON angibt, zum Beispiel `application/json`.

/// warning | Pydantics Typ `Json`

Vermeiden Sie die Verwendung von Pydantics Typ `Json` für Requestdaten.

Deklarieren Sie für einen JSON-Requestbody den erwarteten Typ direkt, zum Beispiel `Item`. Wrappen Sie den Body-Typ nicht in Pydantics `Json[Item]`.

Dieser Typ weist Pydantic an, während der Validierung JSON aus einem String oder Bytes zu dekodieren. Ein so deklarierter Endpunkt kann als `text/plain` gesendetes JSON akzeptieren, selbst mit `strict_content_type=True`.

Ein Browser kann einen Klartext-Request ohne CORS-Preflight an ein anderes Origin senden. Der Endpunkt kann den Zustand ändern, selbst wenn der Browser die sendende Seite daran hindert, die Response zu lesen.

///

## CSRF-Risiko { #csrf-risk }

Die strikte Content-Type-Prüfung hilft, JSON-Endpunkte vor **Cross-Site Request Forgery (CSRF)** zu schützen, wenn eine App auf `localhost` oder in einem internen Netzwerk läuft und Requests aus diesem Netzwerk ohne Authentifizierung vertraut.

## Beispielangriff { #example-attack }

Stellen Sie sich vor, Sie bauen eine Möglichkeit, lokal einen KI-Agenten auszuführen.

Er stellt eine API bereit unter

```
http://localhost:8000/v1/agents/multivac
```

Es gibt auch ein Frontend unter

```
http://localhost:8000
```

/// tip | Tipp

Beachten Sie, dass beide denselben Host haben.

///

Dann können Sie über das Frontend den KI-Agenten Dinge in Ihrem Namen erledigen lassen.

Da er **lokal** läuft und nicht im offenen Internet, entscheiden Sie sich, **keine Authentifizierung** einzurichten und vertrauen stattdessen einfach auf den Zugriff im lokalen Netzwerk.

Dann könnte einer Ihrer Benutzer es installieren und lokal ausführen.

Anschließend könnte er eine bösartige Website öffnen, z. B. so etwas wie

```
https://evilhackers.example.com
```

Und diese bösartige Website sendet Requests mit `fetch()` und einem `Blob`-Body an die lokale API unter

```
http://localhost:8000/v1/agents/multivac
```

In diesem Beispiel hat der Request keinen `Content-Type`-Header oder andere Header, die einen CORS-Preflight auslösen würden. Die lokale API akzeptiert Requests ohne Authentifizierungsdaten, weil sie dem Zugriff aus dem lokalen Netzwerk vertraut.

Dann könnte die bösartige Website den lokalen KI-Agenten dazu bringen, wütende Nachrichten an den Ex-Chef des Benutzers zu schicken ... oder Schlimmeres. 😅

## Offenes Internet { #open-internet }

Wenn Ihre App im offenen Internet läuft, würden Sie nicht „dem Netzwerk vertrauen“ und jedem erlauben, privilegierte Requests ohne Authentifizierung zu senden.

Angreifer könnten einfach ein Skript ausführen, um Requests an Ihre API zu senden, es ist keine Browserinteraktion nötig. Daher sichern Sie wahrscheinlich schon alle privilegierten Endpunkte.

Das obige Beispiel setzt voraus, dass das lokale Netzwerk der einzige Schutz der App ist.

## Requests ohne Content-Type erlauben { #allowing-requests-without-content-type }

Wenn Sie Clients unterstützen müssen, die keinen `Content-Type`-Header senden, können Sie die strikte Prüfung deaktivieren, indem Sie `strict_content_type=False` setzen:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

Mit dieser Einstellung werden Requests ohne `Content-Type`-Header im Body als JSON geparst. Das entspricht dem Verhalten älterer FastAPI-Versionen.

/// note | Hinweis

Dieses Verhalten und diese Konfiguration wurden in FastAPI 0.132.0 hinzugefügt.

///
