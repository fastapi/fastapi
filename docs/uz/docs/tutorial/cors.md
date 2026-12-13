# CORS (Cross-Origin Resource Sharing) { #cors-cross-origin-resource-sharing }

[CORS, ya’ni Cross-Origin Resource Sharing](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS), brauzerda işlayotgan frontend JavaScript orqali özidan boşqa *origin* dagi backend bilan boğlanganda qöllanadi.

## Origin { #origin }

Origin protokol (`http`, `https`), domen (`myapp.com`, `localhost`, `localhost.tiangolo.com`) va port (`80`, `443`, `8080`) birikmasidan iborat.

Masalan, bularning har biri alohida origin:

* `http://localhost`
* `https://localhost`
* `http://localhost:8080`

Ularning hammasi `localhost` da, lekin protokol yoki port farq qilgani uçun origin lar ham farq qiladi.

## Jarayon qanday keçadi? { #steps }

Brauzerda frontend `http://localhost:8080` manzilida oçilgan deb olaylik. Undagi JavaScript `http://localhost` dagi backend ga ulanmoqçi. Port körsatilmagani uçun brauzer standart `80` portini tanlaydi.

Brauzer `:80` dagi backend ga HTTP `OPTIONS` request yuboradi. Backend boşqa origin dan (`http://localhost:8080`) murojaat qilişga ruxsat beruvçi header larni qaytarsa, brauzer `:8080` dagi frontend JavaScript kodiga `:80` dagi backend ga request yuborişga ruxsat beradi.

Buning uçun `:80` dagi backend ruxsat etilgan origin lar röyxatiga ega bölişi kerak.

Misolimizda `:8080` dagi frontend işlaşi uçun röyxatga `http://localhost:8080` kiritilişi kerak.

## Wildcard { #wildcards }

Barça origin larga ruxsat beriş uçun `"*"` (wildcard) ham körsatiş mumkin.

Bu faqat ayrim aloqa turlariga ruxsat beradi. Cookie, Bearer token ni olib yuradigan Authorization header kabi credentials qatnaşadigan request lar bunga kirmaydi.

Şuning uçun ruxsat etilgan origin larni alohida sanab ötiş işonçliroq.

## `CORSMiddleware` dan foydalaniş { #use-corsmiddleware }

**FastAPI** ilovasida buni `CORSMiddleware` yordamida sozlang.

* `CORSMiddleware` ni import qiling.
* Ruxsat etilgan origin lardan iborat matnlar röyxatini yarating.
* Uni **FastAPI** ilovasiga middleware sifatida qöşing.

Backend quyidagilarga ruxsat berişini ham belgilay olasiz:

* Credentials (Authorization header, cookie va boşqalar).
* Ayrim HTTP method lar (`POST`, `PUT`) yoki `"*"` wildcard yordamida hammasi.
* Ayrim HTTP header lar yoki `"*"` wildcard yordamida hammasi.

{* ../../docs_src/cors/tutorial001.py hl[2,6:11,13:19] *}


`CORSMiddleware` standart holatda çegaralangan ruxsatlar beradi. Brauzer turli domenlar orasida aloqa qila olişi uçun kerakli origin, method yoki header larni aniq yoqing.

Quyidagi argumentlar mavjud:

* `allow_origins` — cross-origin request yuborişi mumkin bölgan origin lar röyxati, masalan, `['https://example.org', 'https://www.example.org']`. Hammasi uçun `['*']` bering.
* `allow_origin_regex` — ruxsat etiladigan origin lar bilan soliştiriladigan regex matni, masalan, `'https://.*\.example\.org'`.
* `allow_methods` — cross-origin request lar uçun ruxsat etilgan HTTP method lar. Standart qiymat `['GET']`. `['*']` barça standart method larga ruxsat beradi.
* `allow_headers` — cross-origin request da qabul qilinadigan HTTP request header lar. Standart qiymat `[]`. `['*']` hammasiga ruxsat beradi. [Oddiy CORS request larida](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS#simple_requests) `Accept`, `Accept-Language`, `Content-Language` va `Content-Type` ga har doim ruxsat beriladi.
* `allow_credentials` — cross-origin request larda cookie ni qöllab-quvvatlaşni belgilaydi. Standart qiymat `False`.

    `allow_credentials` qiymati `True` bölsa, `allow_origins`, `allow_methods` va `allow_headers` ning heç biriga `['*']` berib bölmaydi. Ularning barçasini [aniq körsatiş kerak](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS#credentialed_requests_and_wildcards).

* `expose_headers` — brauzer öqiy oladigan response header larni belgilaydi. Standart qiymat `[]`.
* `max_age` — brauzer CORS javobini cache da neça soniya saqlaşi mumkinligini belgilaydi. Standart qiymat `600`.

Middleware ikki turdagi HTTP request ga alohida munosabat bildiradi.

### CORS preflight request { #cors-preflight-requests }

Bu — `Origin` va `Access-Control-Request-Method` header lari bilan kelgan `OPTIONS` request.

Middleware uni tutib qoladi va tegişli CORS header lar bilan `200` yoki `400` javob qaytarib, ruxsat holatini bildiradi.

### Oddiy request { #simple-requests }

`Origin` header ga ega request kelganda middleware uni odatdagidek uzatadi va response ga tegişli CORS header larni qöşadi.

## Qöşimça ma’lumot { #more-info }

<abbr title="Cross-Origin Resource Sharing">CORS</abbr> haqida [Mozilla CORS hujjatlarida](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) batafsil öqing.

/// note | Texnik tafsilotlar

`from starlette.middleware.cors import CORSMiddleware` orqali ham import qiliş mumkin.

**FastAPI** qulaylik uçun `fastapi.middleware` orqali bir neçta middleware ni taqdim etadi. Ularning aksariyati bevosita Starlette dan keladi.

///
