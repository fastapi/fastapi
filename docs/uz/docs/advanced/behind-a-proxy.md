# Proxy ortida işlaş { #behind-a-proxy }

Köpinça FastAPI ilovasi oldida Traefik yoki Nginx kabi **proxy** turadi.

U HTTPS sertifikatlari va boşqa vazifalarni boşqarişi mumkin.

## Proxy uzatadigan header lar { #proxy-forwarded-headers }

**Proxy** request ni **serverga** uzatişdan oldin unga header lar qöşadi. Bu orqali server request **proxy orqali kelganini**, dastlabki ommaviy URL va domenni, client HTTPS işlatganini va boşqa tafsilotlarni biladi.

`fastapi run` işga tuşirgan **server** şu header larni öqib, ma’lumotni ilovaga uzata oladi.

Server özidan oldinda işonçli proxy borligini öz-özidan bila olmaydi. Şuning uçun xavfsizlik nuqtayi nazaridan u har qanday manbadan kelgan bu header larni qabul qilavermaydi.

/// note | Texnik tafsilotlar

Bunday header lar:

* [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For)
* [X-Forwarded-Proto](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Proto)
* [X-Forwarded-Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Host)

///

### Proxy forwarded header larini yoqiş { #enable-proxy-forwarded-headers }

FastAPI CLI ni `--forwarded-allow-ips` opsiyasi bilan işga tuşiring va forwarded header lari işonçli sanaladigan IP manzillarni bering.

`--forwarded-allow-ips="*"` qilinsa, barça kiruvçi IP manzillarga işoniladi.

**Server** işonçli **proxy** ortida bölsa va unga faqat şu proxy ulana olsa, bu sozlama proxy qaysi IP dan murojaat qilişidan qat’i nazar uning header larini qabul qiliş imkonini beradi.

<div class="termy">

```console
$ uv run fastapi run --forwarded-allow-ips="*"
```

</div>

### HTTPS bilan redirect { #redirects-with-https }

Masalan, `/items/` *path operation* e’lon qildingiz:

{* ../../docs_src/behind_a_proxy/tutorial001_01.py hl[6] *}

Client `/items` manzilini oçsa, odatda `/items/` ga yönaltiriladi.

`--forwarded-allow-ips` sozlanmagan bölsa, redirect `http://localhost:8000/items/` ga ketişi mumkin.

Ilovangiz `https://mysuperapp.com` da joylaşgan bölsa, kerakli manzil `https://mysuperapp.com/items/` böladi.

`--proxy-headers` ni yoqib, işonçli proxy ni körsatgandan keyin FastAPI töğri manzilga yönaltira oladi. 😎

```
https://mysuperapp.com/items/
```

/// tip | Maslahat

Batafsil ma’lumot uçun [HTTPS haqida](../deployment/https.md) qöllanmasini öqing.

///

### Proxy forwarded header lari qanday işlaydi? { #how-proxy-forwarded-headers-work }

Quyidagi çizmada **proxy** client va **ilova serveri** orasida forwarded header larni qanday qöşişi körsatilgan:

```mermaid
sequenceDiagram
    participant Client
    participant Proxy as Proxy/Load Balancer
    participant Server as FastAPI Server

    Client->>Proxy: HTTPS Request<br/>Host: mysuperapp.com<br/>Path: /items

    Note over Proxy: Proxy adds forwarded headers

    Proxy->>Server: HTTP Request<br/>X-Forwarded-For: [client IP]<br/>X-Forwarded-Proto: https<br/>X-Forwarded-Host: mysuperapp.com<br/>Path: /items

    Note over Server: Server interprets headers<br/>(if --forwarded-allow-ips is set)

    Server->>Proxy: HTTP Response<br/>with correct HTTPS URLs

    Proxy->>Client: HTTPS Response
```

**Proxy** clientning dastlabki request ini qabul qiladi, unga *forwarded* header larni (`X-Forwarded-*`) qöşadi va **ilova serveriga** uzatadi.

Şu header lar dastlabki request ga oid aks holda yöqoladigan ma’lumotni saqlaydi:

* **X-Forwarded-For** — dastlabki client ning IP manzili.
* **X-Forwarded-Proto** — dastlabki protokol (`https`).
* **X-Forwarded-Host** — dastlabki host (`mysuperapp.com`).

**FastAPI CLI** da `--forwarded-allow-ips` sozlanganda, server tegişli manbadan kelgan bu header larga işonadi. Masalan, redirect uçun töğri URL ni tuzişda ulardan foydalanadi.

## Path prefiksini olib taşlaydigan proxy { #proxy-with-a-stripped-path-prefix }

Proxy ilovangizni qöşimça path prefiksi ostida taqdim etişi mumkin.

Bunday holatda serverni `fastapi run --root-path` bilan sozlang.

`root_path` — FastAPI Starlette orqali tayanadigan ASGI spetsifikatsiyasida belgilangan mexanizm.

U xuddi şu kabi holatlarni boşqarişga xizmat qiladi.

Quyi ilovani mount qilganda ham içkarida `root_path` işlatiladi.

Masalan, kodingizda `/app` path e’lon qilasiz, lekin oldinda turgan proxy **FastAPI** ilovasini `/api/v1` kabi prefiks ostida taqdim etadi.

Şunda dastlabki `/app` ni taşqaridan `/api/v1/app` orqali oça olasiz.

Kod esa faqat `/app` bor deb yozilgan.

{* ../../docs_src/behind_a_proxy/tutorial001.py hl[6] *}

Proxy request ni serverga yetkazişdan oldin **path prefiksini olib taşlaydi**. Ilova hanuz `/app` manzilini köradi. Barça kodga `/api/v1` ni qöşib çiqişga hojat qolmaydi.

Şu yergaça hammasi odatdagidek işlaydi.

Lekin interaktiv hujjatlar interfeysi (frontend) OpenAPI schema ni `/api/v1/openapi.json` örniga `/openapi.json` dan olişga urinişi mumkin.

Brauzerdagi frontend `/openapi.json` ga murojaat qilsa, kerakli OpenAPI schema ni topa olmaydi.

Ilovaga `/api/v1` prefiksi bilan proxy orqali kirilgani uçun frontend schema ni `/api/v1/openapi.json` dan olişi kerak.

```mermaid
graph LR

browser("Browser")
proxy["Proxy on http://0.0.0.0:9999/api/v1/app"]
server["Server on http://127.0.0.1:8000/app"]

browser --> proxy
proxy --> server
```

/// tip | Maslahat

`0.0.0.0` odatda dastur maşinada (serverda) mavjud barça IP manzillarni tinglaşini anglatadi.

///

Hujjatlar interfeysi request larni proxy orqali yubora olişi uçun OpenAPI schema da API `server` manzili `/api/v1` deb körsatilişi ham kerak. Masalan:

```JSON hl_lines="4-8"
{
    "openapi": "3.1.0",
    // More stuff here
    "servers": [
        {
            "url": "/api/v1"
        }
    ],
    "paths": {
            // More stuff here
    }
}
```

Bu misoldagi proxy vazifasini **Traefik** bajarişi mumkin. `fastapi run` esa FastAPI ilovasini bajaradigan serverni işga tuşiradi.

### `root_path` ni beriş { #providing-the-root-path }

Buning uçun `--root-path` buyruq qatori opsiyasini körsating:

<div class="termy">

```console
$ uv run fastapi run main.py --forwarded-allow-ips="*" --root-path /api/v1
```

</div>

/// note | Texnik tafsilotlar

ASGI spetsifikatsiyasi şu holat uçun `root_path` ni belgilaydi.

`--root-path` opsiyasi aynan şu `root_path` qiymatini beradi.

///

### Joriy `root_path` ni tekşiriş { #checking-the-current-root-path }

Har bir request uçun ilova işlatayotgan `root_path` ni öqiş mumkin. U ASGI spetsifikatsiyasidagi `scope` luğatida turadi.

Qiymat körinib turişi uçun misolda uni xabarga qöşdik.

{* ../../docs_src/behind_a_proxy/tutorial001.py hl[8] *}

Serverni quyidagiça işga tuşiring:

<div class="termy">

```console
$ uv run fastapi run main.py --forwarded-allow-ips="*" --root-path /api/v1
```

</div>

Taxminan şunday javob olasiz:

```JSON
{
    "message": "Hello World",
    "root_path": "/api/v1"
}
```

/// warning | Eskirgan `root_path` parametri

FastAPI 0.145.0 va undan oldingi versiyalarda `root_path` ni `FastAPI()` da ham belgilaş mumkin edi. U server sozlamasi bilan doim mos işlamagani uçun bu parametr eskirgan deb belgilangan. Endi `fastapi run --root-path /api/v1` dan foydalaning.

///

## Path prefiksini olib taşlaş haqida { #about-proxies-with-a-stripped-path-prefix }

Proxy ni prefiksni olib taşlaydigan qilib sozlaş usullardan biri xolos.

Odatda proxy standart holatda path prefiksini saqlab qoladi.

Masalan, proxy `https://myawesomeapp.com` da tinglaydi, brauzer `https://myawesomeapp.com/api/v1/app` ga ulanadi, server esa `http://127.0.0.1:8000` da işlaydi. Prefiks olib taşlanmasa, proxy serverga öşa path orqali, ya’ni `http://127.0.0.1:8000/api/v1/app` ga murojaat qiladi.

## Traefik bilan mahalliy sinov { #testing-locally-with-traefik }

Prefiksni olib taşlaydigan proxy ni kompyuteringizda [Traefik](https://docs.traefik.io/) bilan sinab köring.

[Traefik ni yuklab oling](https://github.com/traefik/traefik/releases). U bitta bajariladigan fayldan iborat. Arxivni oçib, faylni terminaldan bevosita işga tuşira olasiz.

`traefik.toml` faylini yaratib, unga quyidagilarni yozing:

```TOML hl_lines="3"
[entryPoints]
  [entryPoints.http]
    address = ":9999"

[providers]
  [providers.file]
    filename = "routes.toml"
```

Bu Traefik ga 9999-portni tinglaşni va yana bir fayl — `routes.toml` ni öqişni buyuradi.

/// tip | Maslahat

Standart HTTP porti 80 örniga 9999 dan foydalanamiz. Şunda administrator (`sudo`) huquqi talab qilinmaydi.

///

Endi ikkinçi faylni — `routes.toml` ni yarating:

```TOML hl_lines="5  12  20"
[http]
  [http.middlewares]

    [http.middlewares.api-stripprefix.stripPrefix]
      prefixes = ["/api/v1"]

  [http.routers]

    [http.routers.app-http]
      entryPoints = ["http"]
      service = "app"
      rule = "PathPrefix(`/api/v1`)"
      middlewares = ["api-stripprefix"]

  [http.services]

    [http.services.app]
      [http.services.app.loadBalancer]
        [[http.services.app.loadBalancer.servers]]
          url = "http://127.0.0.1:8000"
```

Bu sozlama Traefik ga `/api/v1` prefiksini beradi.

Traefik request larni `http://127.0.0.1:8000` da işlayotgan serverga uzatadi.

Traefik ni işga tuşiring:

<div class="termy">

```console
$ ./traefik --configFile=traefik.toml

INFO[0000] Configuration loaded from file: /home/user/awesomeapi/traefik.toml
```

</div>

Keyin ilovani `--root-path` bilan işga tuşiring:

<div class="termy">

```console
$ uv run fastapi run main.py --forwarded-allow-ips="*" --root-path /api/v1
```

</div>

### Javoblarni tekşiriş { #check-the-responses }

Server porti bilan [http://127.0.0.1:8000/app](http://127.0.0.1:8000/app) manziliga ötsangiz, odatdagi javobni körasiz:

```JSON
{
    "message": "Hello World",
    "root_path": "/api/v1"
}
```

/// tip | Maslahat

`http://127.0.0.1:8000/app` ga bevosita murojaat qilsangiz ham, javobdagi `root_path` opsiyada berilgan `/api/v1` ga teng. Qiymat `--root-path` dan olinadi.

///

Endi Traefik porti va prefiksini öz içiga olgan [http://127.0.0.1:9999/api/v1/app](http://127.0.0.1:9999/api/v1/app) manzilini oçing.

Javob yana öşa:

```JSON
{
    "message": "Hello World",
    "root_path": "/api/v1"
}
```

Bu safar URL da proxy taqdim etgan `/api/v1` prefiksi bor.

Maqsad — hamma ilovaga proxy orqali kirişi. Şuning uçun `/api/v1` prefiksli manzil — ommaviy manzil.

Prefikssiz manzil (`http://127.0.0.1:8000/app`) esa serverga bevosita ulanadigan _proxy_ (Traefik) uçun möljallangan.

Misol proxy (Traefik) prefiks bilan qanday işlaşini va server `--root-path` orqali berilgan `root_path` ni qanday işlatişini körsatadi.

### Hujjatlar interfeysini tekşiriş { #check-the-docs-ui }

Endi qiziq joyiga keldik. ✨

Ilovaga biz belgilagan prefiksli proxy orqali kiriladi. Şuning uçun serverning özidagi prefikssiz URL orqali hujjatlarni oçsangiz, interfeys töğri işlamaydi: u proxy orqali oçilişga sozlangan.

Buni [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilida tekşiring:

<img src="/img/tutorial/behind-a-proxy/image01.png">

Proxy ning `9999` porti orqali ommaviy `/api/v1/docs` manzilini oçsak, hammasi töğri işlaydi! 🎉

[http://127.0.0.1:9999/api/v1/docs](http://127.0.0.1:9999/api/v1/docs) manzilida sinab köring:

<img src="/img/tutorial/behind-a-proxy/image02.png">

Aynan kutganimizdek. ✔️

Sababi, FastAPI OpenAPI da standart `server` yozuvini yaratganda uning URL manzilini `root_path` dan oladi.

## Qöşimça serverlar { #additional-servers }

/// warning | Ogohlantiriş

Bu maxsus holat uçun kerak. Hozirça keyingi bölimga ötişingiz ham mumkin.

///

Odatda **FastAPI** OpenAPI schema da `root_path` manziliga mos URL bilan `server` yaratadi.

Muqobil `servers` röyxatini ham beriş mumkin. Masalan, *bitta* hujjatlar interfeysidan staging va production muhitlariga murojaat qiliş uçun.

`servers` röyxatini özingiz bergan bölsangiz va API proxy ortida işlagani uçun `root_path` mavjud bölsa, **FastAPI** şu `root_path` li serverni röyxatning boşiga qöşadi.

Masalan, server uçun avvalgidek `fastapi run --root-path /api/v1` ni işlating:

{* ../../docs_src/behind_a_proxy/tutorial003.py hl[4:7] *}

Şunda quyidagiga öxşaş OpenAPI schema yaratiladi:

```JSON hl_lines="5-7"
{
    "openapi": "3.1.0",
    // More stuff here
    "servers": [
        {
            "url": "/api/v1"
        },
        {
            "url": "https://stag.example.com",
            "description": "Staging environment"
        },
        {
            "url": "https://prod.example.com",
            "description": "Production environment"
        }
    ],
    "paths": {
            // More stuff here
    }
}
```

/// tip | Maslahat

Avtomatik yaratilgan serverdagi `url` qiymati `/api/v1` ekaniga e’tibor bering. U `root_path` dan olingan.

///

[http://127.0.0.1:9999/api/v1/docs](http://127.0.0.1:9999/api/v1/docs) dagi hujjatlarda bu quyidagiça körinadi:

<img src="/img/tutorial/behind-a-proxy/image03.png">

/// tip | Maslahat

Hujjatlar interfeysi siz tanlagan serverga murojaat qiladi.

///

/// note | Texnik tafsilotlar

OpenAPI spetsifikatsiyasida `servers` xususiyati ixtiyoriy.

`servers` berilmasa va `root_path` qiymati `/` bölsa, yaratilgan OpenAPI schema odatda `servers` xususiyatini butunlay tuşirib qoldiradi. Bu `url` qiymati `/` bölgan bitta server belgilaş bilan teng.

///

### `root_path` dan avtomatik server yaratişni öçiriş { #disable-automatic-server-from-root-path }

**FastAPI** `root_path` asosida server qöşmasligi uçun `root_path_in_servers=False` parametrini bering:

{* ../../docs_src/behind_a_proxy/tutorial004.py hl[8] *}

Şunda u OpenAPI schema ga kiritilmaydi.

## Quyi ilovani mount qiliş { #mounting-a-sub-application }

[Quyi ilovalarni mount qiliş](sub-applications.md) bölimidagi kabi quyi ilovani ulasangiz, `root_path` bilan proxy dan foydalanganda ham odatdagi tartib amal qiladi.

FastAPI `root_path` ni içkarida hisobga oladi va quyi ilova ham töğri işlaydi. ✨
