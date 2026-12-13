# JSON Lines orqali oqim yuboriş { #stream-json-lines }

Ketma-ket ma’lumotlarni clientga **oqim** tarzida yuboriş uçun **JSON Lines** formatidan foydalaniş mumkin.

/// note | Eslatma

FastAPI 0.134.0 da qöşilgan.

///

## Oqim nima? { #what-is-a-stream }

**Streaming** deganda ilovaning butun ma’lumot tayyor bölişini kutmasdan, tayyor elementlarni clientga yubora boşlaşi tuşuniladi.

Masalan, ilova birinçi elementni yuboradi. Client uni qabul qilib işlay boşlaganda ilova keyingi elementni hali tayyorlayotgan bölişi mumkin.

```mermaid
sequenceDiagram
    participant App
    participant Client

    App->>App: Produce Item 1
    App->>Client: Send Item 1
    App->>App: Produce Item 2
    Client->>Client: Process Item 1
    App->>Client: Send Item 2
    App->>App: Produce Item 3
    Client->>Client: Process Item 2
    App->>Client: Send Item 3
    Client->>Client: Process Item 3
    Note over App: Keeps producing...
    Note over Client: Keeps consuming...
```

Hatto tugamaydigan oqim ham bölişi mumkin: ilova ma’lumot yuborişda davom etaveradi.

## JSON Lines { #json-lines }

Bunday holatlarda **JSON Lines** köp qöllanadi. Bu formatda har bir qatorda bitta JSON obyekt yuboriladi.

Javob content type sifatida `application/json` örniga `application/jsonl` ni oladi. Body taxminan şunday körinadi:

```json
{"name": "Plumbus", "description": "A multi-purpose household device."}
{"name": "Portal Gun", "description": "A portal opening device."}
{"name": "Meeseeks Box", "description": "A box that summons a Meeseeks."}
```

Bu JSON array ga (Python da röyxatga) öxşaydi. Faqat elementlar `[]` orasiga olinmaydi va ular orasida `,` bölmaydi. Har bir JSON obyekt **alohida qatorda** turadi, obyektlarni yangi qator belgisi ajratadi.

/// note | Eslatma

Muhimi, client oldingi qatorlarni qayta işlayotgan paytda ilova keyingi qatorni tayyorlay oladi.

///

/// note | Texnik tafsilotlar

Obyektlarning özi yangi qator bilan ajratilgani uçun obyekt matni içida bevosita yangi qator belgisi kelmasligi kerak. JSON standarti uni escape ketma-ketligi (`\n`) sifatida berişga ruxsat beradi.

Odatda buni qölda bajarmaysiz, hammasi avtomatik. Qanday işlaşini quyida körib çiqamiz. 🤓

///

## Qayerda işlatiladi? { #use-cases }

Bu usul **AI LLM** xizmatidan javob, **log** yoki **telemetriya** yuborişda, şuningdek **JSON** elementlariga ajratiladigan boşqa ma’lumotlar uçun qöl keladi.

/// tip | Maslahat

Video yoki audio kabi binary ma’lumot yubormoqçi bölsangiz, [Ma’lumotni oqim tarzida yuboriş](../advanced/stream-data.md) bölimiga qarang.

///

## FastAPI bilan JSON Lines yuboriş { #stream-json-lines-with-fastapi }

*Path operation function* da hamma natijani `return` bilan qaytariş örniga har bir elementni `yield` orqali navbat bilan bering.

{* ../../docs_src/stream_json_lines/tutorial001.py ln[1:24] hl[24] *}

Masalan, async funksiya qaytaradigan har bir JSON element `Item` Pydantic modeli bölsa, return type ni `AsyncIterable[Item]` deb belgilang:

{* ../../docs_src/stream_json_lines/tutorial001.py ln[1:24] hl[9:11,22] *}

Şunda FastAPI Pydantic yordamida ma’lumotni **tekşiradi**, OpenAPI da **tavsiflaydi**, **filtrlaydi** va **serialize qiladi**.

/// tip | Maslahat

Pydantic serialization ni **Rust** da bajargani uçun return type körsatilmagan holatga qaraganda **unumdorlik** ança yuqori böladi.

///

### Oddiy *path operation function* { #non-async-path-operation-functions }

`async` siz oddiy `def` funksiya yozib, unda ham `yield` ni öşa tarzda işlatişingiz mumkin.

FastAPI funksiyani event loop ni band qilib qöymaydigan tarzda işga tuşiradi.

Funksiya async bölmagani uçun bu yerda return type `Iterable[Item]` böladi:

{* ../../docs_src/stream_json_lines/tutorial001.py ln[27:30] hl[28] *}

### Return type siz { #no-return-type }

Return type ni tuşirib qoldirişingiz ham mumkin. Bunda FastAPI [`jsonable_encoder`](./encoder.md) yordamida ma’lumotni JSON ga ötkaziş mumkin bölgan körinişga keltiradi va JSON Lines sifatida yuboradi.

{* ../../docs_src/stream_json_lines/tutorial001.py ln[33:36] hl[34] *}

## Server-Sent Events (SSE) { #server-sent-events-sse }

FastAPI Server-Sent Events (SSE) ni ham bevosita qöllaydi. U JSON Lines ga öxşaydi, lekin ayrim qöşimça xususiyatlari bor. Ular haqida keyingi [Server-Sent Events (SSE)](server-sent-events.md) bobida öqing. 🤓
