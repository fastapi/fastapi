# WebSockets { #websockets }

**FastAPI** bilan [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) protokolidan foydalaniş mumkin.

## `websockets` ni örnatiş { #install-websockets }

WebSocket protokoli bilan işlaşni osonlaştiradigan `websockets` Python kutubxonasini loyihangizga qöşing:

<div class="termy">

```console
$ uv add websockets

---> 100%
```

</div>

## WebSocket client { #websockets-client }

### Production muhitida { #in-production }

Production tizimingizda frontend React, Vue.js yoki Angular kabi zamonaviy framework bilan yozilgan bölişi mumkin.

Backend bilan WebSocket orqali boğlaniş uçun odatda frontend vositalaridan foydalanasiz.

Yoki mobil ilovangiz özining native kodi orqali WebSocket backend bilan bevosita boğlanadi.

WebSocket endpoint ga ulanişning boşqa usulidan ham foydalanişingiz mumkin.

---

Misolimizda esa kiçik JavaScript kodi bor oddiy HTML hujjatni bitta uzun satrga yozamiz.

Bu usul production uçun qulay emas.

Production da yuqoridagi usullardan birini tanlagan bölardingiz.

Bu yerda esa maqsad — işlaydigan misol orqali WebSocket ning server tomoniga e’tibor qaratiş:

{* ../../docs_src/websockets_/tutorial001.py hl[2,6:38,41:43] *}

## `websocket` yaratiş { #create-a-websocket }

**FastAPI** ilovasida `websocket` yarating:

{* ../../docs_src/websockets_/tutorial001.py hl[1,46:47] *}

/// note | Texnik tafsilotlar

`from starlette.websockets import WebSocket` deb yozsa ham böladi.

**FastAPI** qulaylik uçun ayni `WebSocket` class ni bevosita taqdim etadi. Uning özi Starlette dan keladi.

///

## Xabarni kutiş va yuboriş { #await-for-messages-and-send-messages }

WebSocket route da `await` bilan xabar kelişini kutiş va javob yuboriş mumkin.

{* ../../docs_src/websockets_/tutorial001.py hl[48:52] *}

Ikkilik ma’lumot, matn va JSON ni yuboriş ham, qabul qiliş ham mumkin.

## Sinab köriş { #try-it }

Kodni `main.py` fayliga yozing va ilovani işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

Brauzerda [http://127.0.0.1:8000](http://127.0.0.1:8000) manzilini oçing.

Quyidagidek oddiy sahifa oçiladi:

<img src="/img/tutorial/websockets/image01.png">

Maydonga xabar yozib, uni yuboring:

<img src="/img/tutorial/websockets/image02.png">

WebSocket bilan işlayotgan **FastAPI** ilovangiz javob qaytaradi:

<img src="/img/tutorial/websockets/image03.png">

Bir neçta xabar yuborib, javoblarini olişingiz mumkin:

<img src="/img/tutorial/websockets/image04.png">

Hammasi bitta WebSocket ulanişi orqali ötadi.

## `Depends` va boşqa vositalar { #using-depends-and-others }

WebSocket endpoint içida `fastapi` dan quyidagilarni import qilib işlatişingiz mumkin:

* `Depends`
* `Security`
* `Cookie`
* `Header`
* `Path`
* `Query`

Ular FastAPI ning boşqa endpoint va *path operation* laridagi kabi işlaydi:

{* ../../docs_src/websockets_/tutorial002.py hl[68:69,82] *}

/// note | Eslatma

Bu WebSocket ulanişi bölgani uçun `HTTPException` kötariş örniga `WebSocketException` kötaramiz.

Ulanişni yopiş kodini [spetsifikatsiyada belgilangan yaroqli kodlardan](https://tools.ietf.org/html/rfc6455#section-7.4.1) tanlaş mumkin.

///

### Dependency bilan WebSocket ni sinab köriş { #try-the-websockets-with-dependencies }

Ilovani işga tuşiring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

Brauzerda [http://127.0.0.1:8000](http://127.0.0.1:8000) manzilini oçing.

Bu yerda quyidagi qiymatlarni berasiz:

* “Item ID” — path içida işlatiladi.
* “Token” — query parameter sifatida uzatiladi.

/// tip | Maslahat

Query orqali kelgan `token` qiymatini dependency qabul qilişiga e’tibor bering.

///

Endi WebSocket orqali ulanib, xabar almaşişingiz mumkin:

<img src="/img/tutorial/websockets/image05.png">

## Ulaniş uzilişi va bir neçta client bilan işlaş { #handling-disconnections-and-multiple-clients }

WebSocket ulanişi yopilganda, `await websocket.receive_text()` ifodasi `WebSocketDisconnect` exception kötaradi. Quyidagi misoldagi kabi uni tutib, kerakli amalni bajarişingiz mumkin.

{* ../../docs_src/websockets_/tutorial003.py hl[79:81] *}

Sinab köriş uçun:

* Ilovani brauzerning bir neçta varağida oçing.
* Har biridan xabar yuboring.
* Söng varaqlardan birini yoping.

Şunda `WebSocketDisconnect` kötariladi va qolgan client larga quyidagiga öxşaş xabar boradi:

```
Client #1596980209979 left the chat
```

/// tip | Maslahat

Bu sodda misol bir neçta WebSocket ulanişidan xabar qabul qiliş va xabarni barçasiga tarqatişni körsatadi.

Ulanişlarning barçasi xotirada, bitta röyxatda saqlanadi. Şu sababli misol faqat bitta process bilan va öşa process işlab turgan vaqtda işlaydi.

FastAPI bilan oson ulanadigan, Redis, PostgreSQL yoki boşqa tizimlarga tayana oladigan işonçliroq yeçim kerak bölsa, [encode/broadcaster](https://github.com/encode/broadcaster) bilan tanişing.

///

## Batafsil ma’lumot { #more-info }

Imkoniyatlar haqida Starlette hujjatlarida öqing:

* [`WebSocket` class](https://starlette.dev/websockets/).
* [WebSocket ni class asosida boşqariş](https://starlette.dev/endpoints/#websocketendpoint).
