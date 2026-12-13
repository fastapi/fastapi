# OpenTelemetry { #opentelemetry }

API işlab turganda qança request kelayotgani, qaysilari sekin bajarilayotgani va xatolar qaçon yuz berayotganini bilişni istaysiz.

**Telemetry** — ilovangizning işlaşi haqida şu savollarga javob beradigan ma’lumot. Uning keng tarqalgan turlari:

- **Metrics** — vaqt böyiça umumlaştiriş mumkin bölgan ölçovlar. Masalan, response vaqti va ayni paytda qayta işlanayotgan request lar soni.
- **Traces** — har bir request va uni qayta işlaşda bajarilgan amallar yozuvi. Boşlaniş va tugaş vaqti qayd etilgan har bir amal **span** deyiladi.
- **Logs** — vaqt belgisi bilan yozilgan hodisalar. Masalan, ilovaning işga tuşişi yoki amalning xato bilan yakunlanişi.

[**OpenTelemetry**](https://opentelemetry.io/) — telemetry ma’lumotlarini yiğib, monitoring xizmatiga yuboriş uçun standart va vositalar töplami. U yerda natijalarni dashboard orqali körib çiqişingiz mumkin.

**FastAPI OpenTelemetry ni standart holatda qöllab-quvvatlaydi**: HTTP request lar uçun trace, metric va log, WebSocket ulanişlari uçun esa trace va log olişingiz mumkin. Ma’lumotlarni köriş uçun ularni qabul qiladigan monitoring xizmatini sozlang.

## FastAPI ni örnatiş { #install-fastapi }

FastAPI ni `standard` qöşimça paketlari bilan örnating. Ular orasida telemetry yuboradigan paketlar ham bor:

<div class="termy">

```console
$ uv add "fastapi[standard]"
---> 100%
```

</div>

## Ilovani yaratiş { #create-the-app }

`main.py` faylini yarating:

{* ../../docs_src/opentelemetry/tutorial001.py *}

Telemetry yiğiş uçun alohida kod yoziş şart emas.

## FastAPI Cloud { #fastapi-cloud }

Ilovani `fastapi[standard]` bilan [FastAPI Cloud](https://fastapicloud.com) platformasiga joylaştirsangiz, metric lar avtomatik işlaydi. Boşqa sozlama kerak emas.

Pro tarifida request lar soni, xatolar uluşi va response vaqtlarini [Metrics dashboard](https://fastapicloud.com/docs/monitoring-and-performance/metrics/) da köriş mumkin.

<img src="/img/tutorial/opentelemetry/image01.png" alt="FastAPI Cloud Pro ning Metrics panelida namunaviy körsatkiçlar">

## Boşqa monitoring xizmatlari { #other-monitoring-services }

Telemetry ni boşqa monitoring xizmatiga yuboriş uçun OpenTelemetry ning **OTLP** protokolini qabul qiladigan endpoint ni sozlang. Xizmat taqdim etgan HTTP/protobuf asosiy endpoint manzilidan foydalaning.

Quyidagi environment variable larni belgilang. Namunadagi URL örniga öz endpoint manzilingizni yozing:

```bash
export FASTAPI_OTEL_AUTO_CONFIGURE=true
export OTEL_SERVICE_NAME=my-api
export OTEL_EXPORTER_OTLP_ENDPOINT=https://collector.example.com
```

`FASTAPI_OTEL_AUTO_CONFIGURE=true` FastAPI da exporter larni avtomatik sozlaşni yoqadi. `OTEL_SERVICE_NAME` orqali monitoring xizmatida ilovangizni taniysiz. Endpoint — ma’lumot qabul qiladigan asosiy URL. Trace lar şu URL ostidagi `/v1/traces` ga, metric lar `/v1/metrics` ga, log lar esa `/v1/logs` ga yuboriladi.

Xizmat authentication talab qilsa, `OTEL_EXPORTER_OTLP_HEADERS` ga u talab qilgan header larni bering, masalan, `api-key=YOUR_API_KEY`.

## Ilovani işga tuşiriş { #run-the-app }

Öşa terminalda ilovani işga tuşiring:

<div class="termy">

```console
$ uv run fastapi run
```

</div>

Boşqa terminaldan request yuboring:

```console
$ curl http://127.0.0.1:8000/items/1
{"item_id":1}
```

Monitoring xizmatini oçib, `my-api` ni toping. Keyingi eksportdan söng `GET /items/{item_id}` span i bor trace ni, request soni, response davomiyligi va faol request lar metric larini körasiz.

## Telemetry ni moslaştiriş { #customize-telemetry }

### Provider va exporter larni sozlaş { #configure-providers-and-exporters }

**Provider** trace, metric yoki log yozadigan obyektlarni taqdim etadi. Bu ma’lumot qanday qayta işlanişi va eksport qilinişi provider sozlamalariga boğliq.

Telemetry kutubxonalari OpenTelemetry ning global provider larini sozlay oladi. Kutubxonani ilova boşlanişidan oldin sozlasangiz, FastAPI şu provider larni özi işlatadi.

Standart holatda FastAPI sozlangan provider larni oladi, ularga exporter qöşmaydi. Avtomatik sozlaş yoqilgan va muhitda OTLP endpoint berilgan bölsa, FastAPI har bir faol provider ga aynan öşa manzil uçun exporter qöşadi. Oldindan bor exporter lar öz manzillariga yuborişda davom etadi.

Boşqa kutubxona ayni manzilga eksportni allaqaçon sozlagan bölsa, ma’lumot ikki marta ketmasligi uçun `FASTAPI_OTEL_AUTO_CONFIGURE` ni belgilanmagan holda qoldiring yoki `false` deb yozing.

Provider ni `telemetry` luğati orqali bevosita beriş ham mumkin. Misoldagi provider request span larini terminalga çiqariş uçun OpenTelemetry ning console exporter idan foydalanadi:

{* ../../docs_src/opentelemetry/tutorial002.py hl[2:8] *}

**Exporter** span larni belgilangan manzilga yetkazadi. `BatchSpanProcessor` ularni guruhlab, orqa fonda yuboradi. Monitoring xizmatiga yuboriş uçun console exporter örniga öşa kutubxona taqdim etgan exporter ni qöying. Boşqa sozlamalar [OpenTelemetry ning Python instrumentation qöllanmasida](https://opentelemetry.io/docs/languages/python/instrumentation/) keltirilgan.

Metric yoki log provider ini beriş uçun öşa luğatda `meter_provider` yoki `logger_provider` ni körsating. Provider ni yaratgan ilova yoki kutubxona uni yakunlaşni ham boşqaradi. FastAPI özi qöşgan eksport komponentlarini boşqaradi.

/// warning | Ogohlantiriş

OpenTelemetry odatda global provider lardan foydalanadi. [Mount qilingan quyi ilovalar](sub-applications.md) uçun telemetry sozlamalari bir-biridan mustaqil bölişi kafolatlanmaydi.

///

### Request amallarini trace orqali kuzatiş { #trace-request-operations }

Odatda request trace içida har bir amal alohida span bilan belgilanadi. Bunga dependency qiymatlarini oliş, path operation function ni bajariş, response ni serialization qiliş va FastAPI ning `BackgroundTasks` töplamidagi har bir vazifani bajariş kiradi. Ular ayni provider va exporter lardan foydalanadi.

Background task span lari öşa request trace tarkibida qoladi. Ular HTTP response span i tugagandan keyin bajariladi, şuning uçun ölçangan response vaqtini uzaytirmaydi.

Faqat HTTP request span ini yozib oliş uçun `operation_spans` ni `False` qilib belgilang:

{* ../../docs_src/opentelemetry/tutorial003.py hl[3] *}


### WebSocket ulanişlarini kuzatiş { #trace-websocket-connections }

Har bir WebSocket ulanişiga `WS /ws/{room}` kabi span mos keladi. U handler ning bajarilişi va dependency resurslarini böşatişni qamrab oladi. Ayni provider va sozlamalar, jumladan, dependency larni aniqlaş va endpoint ni bajariş uçun `operation_spans` qöllanadi.

HTTP request metric lari faqat HTTP request larni ölçaydi. WebSocket ulanişi `1000` yoki `1001` kodi bilan odatdagidek yopilsa, error log yozilmaydi.

### Xatolarni örganiş { #inspect-errors }

FastAPI tutib olinmagan exception larni request yoki ulaniş trace iga boğlangan OpenTelemetry log lari sifatida yozadi. Trace sampling ga tuşmaganida ham error log yoziladi.

Exception log içida exception tipi, xabari va stack trace bor. Xabar va stack trace da maxfiy ma’lumot uçraşi mumkin. Ularni saralaş yoki maxfiy qismlarini berkitiş uçun provider ning log processor laridan foydalaning. Bu log larni öçiriş uçun `logs` ni `False` qiling.

FastAPI request validation xatolarini ham route va xatolar soni bilan warning log ga yozadi. Yaroqsiz kiriş qiymati log ga kiritilmaydi.

## Nimalarni qayd etişni tanlaş { #choose-what-to-record }

`telemetry` luğati quyidagi sozlamalarni ham qabul qiladi:

| Sozlama | Vazifasi | Standart qiymati |
| --- | --- | --- |
| `tracing` | HTTP request va WebSocket ulanişlarining span larini qayd etadi | `True` |
| `metrics` | HTTP request metric larini qayd etadi | `True` |
| `logs` | Validation xatolari va tutib olinmagan exception larni qayd etadi | `True` |
| `operation_spans` | Request amallariga span qöşadi | `True` |
| `exclude` | ASGI scope ni oladigan funksiya `True` qaytarsa, request ni kuzatişdan çiqaradi | `None` |
| `auto_configure` | Environment variable larda berilgan endpoint lar uçun exporter qöşadi | `FASTAPI_OTEL_AUTO_CONFIGURE=true` bölsa `True`, aks holda `False` |

Masalan, health check request larini hisobga olmasdan metric yiğiş uçun:

```python
from fastapi import FastAPI

app = FastAPI(
    telemetry={
        "tracing": False,
        "exclude": lambda scope: scope["path"] == "/health",
    }
)
```

`telemetry` luğatida aniq berilgan `auto_configure` qiymati `FASTAPI_OTEL_AUTO_CONFIGURE` dan ustun turadi. Avtomatik sozlaşni kodda yoqiş uçun `telemetry={"auto_configure": True}` ni bering. Environment variable uni yoqib turganda ham alohida ilova uçun öçirişga `telemetry={"auto_configure": False}` xizmat qiladi.
