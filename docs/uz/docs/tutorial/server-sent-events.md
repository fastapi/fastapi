# Server-Sent Events (SSE) { #server-sent-events-sse }

**Server-Sent Events** (SSE) orqali clientga ma’lumotni oqim tarzida yuboriş mumkin.

Bu [JSON Lines oqimi](stream-json-lines.md) ga öxşaydi, lekin `text/event-stream` formatidan foydalanadi. Brauzerlar bu formatni [`EventSource` API](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) orqali bevosita qöllaydi.

/// note | Eslatma

FastAPI 0.135.0 da qöşilgan.

///

## Server-Sent Events nima? { #what-are-server-sent-events }

SSE — serverdan clientga HTTP orqali ma’lumotni oqim tarzida yuboriş standarti.

Har bir event — `data`, `event`, `id`, `retry` kabi maydonlari bor kiçik matn bloki. Eventlar böş qator bilan ajratiladi.

Masalan:

```
data: {"name": "Portal Gun", "price": 999.99}

data: {"name": "Plumbus", "price": 32.99}

```

SSE dan AI chat javoblarini bölib yuborişda, jonli bildirişnomalar, loglar va kuzatuv tizimlarida, umuman server clientga yangilik yuboradigan holatlarda foydalaniladi.

/// tip | Maslahat

Video yoki audio kabi binary ma’lumotni yuboriş uçun [Ma’lumotni oqim tarzida yuboriş](../advanced/stream-data.md) bölimiga qarang.

///

## FastAPI bilan SSE yuboriş { #stream-sse-with-fastapi }

*Path operation function* da `yield` ni işlatib, decorator da `response_class=EventSourceResponse` ni körsating.

`EventSourceResponse` ni `fastapi.sse` dan import qiling:

{* ../../docs_src/server_sent_events/tutorial001.py ln[1:25] hl[4,22] *}

Har bir `yield` orqali berilgan element JSON ga ötkazilib, SSE event ning `data:` maydonida yuboriladi.

Return type `AsyncIterable[Item]` deb körsatilsa, FastAPI Pydantic bilan ma’lumotni **tekşiradi**, **hujjatlaştiradi** va **serialize qiladi**.

{* ../../docs_src/server_sent_events/tutorial001.py ln[1:25] hl[10:12,23] *}

/// tip | Maslahat

Pydantic bu işni **Rust** da bajargani sababli return type berilmagan holatga qaraganda **unumdorlik** ança yuqori böladi.

///

### Oddiy *path operation function* { #non-async-path-operation-functions }

`async` siz oddiy `def` funksiyada ham `yield` ni xuddi şunday işlatavering.

FastAPI uni event loop ni band qilib qöymaydigan tarzda bajaradi.

Funksiya async bölmagani uçun bu misolda return type `Iterable[Item]` böladi:

{* ../../docs_src/server_sent_events/tutorial001.py ln[28:31] hl[29] *}

### Return type siz { #no-return-type }

Return type ni tuşirib qoldiriş ham mumkin. Şunda FastAPI [`jsonable_encoder`](./encoder.md) orqali ma’lumotni mos körinişga ötkazib yuboradi.

{* ../../docs_src/server_sent_events/tutorial001.py ln[34:37] hl[35] *}

## `ServerSentEvent` { #serversentevent }

`event`, `id`, `retry` yoki `comment` kabi maydonlarni belgilamoqçi bölsangiz, oddiy qiymat örniga `ServerSentEvent` obyektini `yield` qiling.

`ServerSentEvent` ni `fastapi.sse` dan import qiling:

{* ../../docs_src/server_sent_events/tutorial002.py hl[4,26] *}

`data` maydoni har doim JSON ga ötkaziladi. Unga JSON da ifodalana oladigan har qanday qiymatni, jumladan Pydantic modelini ham bera olasiz.

## Tayyor matnni yuboriş { #raw-data }

Ma’lumotni JSON ga **ögirmasdan** yuboriş uçun `data` örniga `raw_data` ni işlating.

Bu oldindan formatlangan matn, log qatori yoki `[DONE]` kabi maxsus <dfn title="alohida holatni bildiradigan qiymat">sentinel</dfn> qiymatlarini yuborişda qöl keladi.

{* ../../docs_src/server_sent_events/tutorial003.py hl[17] *}

/// note | Eslatma

Har bir `ServerSentEvent` obyektida `data` va `raw_data` dan faqat bittasini belgilay olasiz.

///

## `Last-Event-ID` orqali davom ettiriş { #resuming-with-last-event-id }

Aloqa uzilib, brauzer qayta ulanganda u oxirgi olgan `id` ni `Last-Event-ID` header orqali yuboradi.

Uni header parameter sifatida öqib, oqimni client töxtagan joydan davom ettira olasiz:

{* ../../docs_src/server_sent_events/tutorial004.py hl[25,27,31] *}

## POST bilan SSE { #sse-with-post }

SSE faqat `GET` bilan çegaralanmaydi: **istalgan HTTP method** bilan işlaydi.

Bu [MCP](https://modelcontextprotocol.io) kabi `POST` orqali SSE yuboradigan protokollar uçun qulay:

{* ../../docs_src/server_sent_events/tutorial005.py hl[14] *}

## Texnik tafsilotlar { #technical-details }

FastAPI SSE uçun ayrim tavsiya etilgan amallarni avtomatik bajaradi.

* Xabar bölmasa, ba’zi proxy lar ulanişni yopib qöymasligi uçun har 15 soniyada **`ping` keep-alive izohini** yuboradi. Buni [HTML spetsifikatsiyasining Server-Sent Events bölimi](https://html.spec.whatwg.org/multipage/server-sent-events.html#authoring-notes) tavsiya qiladi.
* Oqim **cache da saqlanmasligi** uçun `Cache-Control: no-cache` header qöşadi.
* Nginx kabi ba’zi proxy larda **buffering ni öçiriş** uçun `X-Accel-Buffering: no` header qöşadi.

Bular alohida sozlama talab qilmaydi. 🤓
