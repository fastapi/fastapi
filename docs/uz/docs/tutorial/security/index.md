# Xavfsizlik { #security }

Xavfsizlik, authentication (şaxsni tekşiriş) va authorization (ruxsatni tekşiriş) ni ta’minlaşning turli usullari bor.

Bu odatda murakkab mavzu.

Köp framework va tizimlarda birgina xavfsizlik va authentication uçun ança mehnat va kod talab qilinadi. Ba’zi holatlarda u jami kodning 50% yoki undan ham köproğini taşkil etadi.

**FastAPI** da **xavfsizlikni** standartlarga mos ravişda tez va oson sozlaş uçun bir qança vosita bor. Ularni işlatiş uçun barça xavfsizlik spetsifikatsiyalarini töliq örganiş şart emas.

Avval ayrim asosiy tuşunçalar bilan tanişaylik.

## Vaqtingiz kammi? { #in-a-hurry }

Agar hozir faqat foydalanuvçi nomi va parol orqali authentication qöşmoqçi bölsangiz, atamalarni keyinroq örganib, darhol keyingi boblarga ötişingiz mumkin.

## OAuth2 { #oauth2 }

OAuth2 — authentication va authorization ni amalga oşirişning bir neçta usulini belgilaydigan spetsifikatsiya.

U ança keng va bir qança murakkab vaziyatlarni qamrab oladi.

Jumladan, uçinçi tomon orqali authentication dan ötiş usullari ham bor.

“Facebook, Google, X (Twitter) yoki GitHub orqali kiriş” kabi tizimlar asosan şu mexanizmga tayanadi.

### OAuth 1 { #oauth-1 }

Avval OAuth 1 ham bor edi. U aloqa qanday şifrlanişini bevosita belgilagani uçun OAuth2 dan sezilarli farq qiladi va murakkabroq.

Hozir u kam qöllanadi.

OAuth2 aloqani qanday şifrlaşni belgilamaydi. U ilova HTTPS orqali taqdim etilişini nazarda tutadi.

/// tip | Maslahat

**Deployment** bölimida Traefik va Let's Encrypt yordamida HTTPS ni bepul sozlaşni körib çiqasiz.

///

## OpenID Connect { #openid-connect }

OpenID Connect — **OAuth2** ga asoslangan yana bir spetsifikatsiya.

U OAuth2 da noaniq qolgan ayrim masalalarga aniqlik kiritadi. Maqsad — turli tizimlar örtasidagi moslikni yaxşilaş.

Masalan, Google orqali kiriş OpenID Connect ga asoslangan. Uning negizida esa OAuth2 yotadi.

Bu qöllanmada keltirilgan Facebook orqali kiriş misolida OpenID Connect örniga Facebook ning OAuth2 varianti qöllanadi.

### OpenID va OpenID Connect farqi { #openid-not-openid-connect }

Ilgari “OpenID” spetsifikatsiyasi ham bölgan. U **OpenID Connect** bilan bir xil muammoni hal qilişni közlagan, ammo OAuth2 ga asoslanmagan.

U butunlay alohida tizim edi.

Hozir u kam qöllanadi.

## OpenAPI { #openapi }

OpenAPI (avvalgi nomi Swagger) — API yaratiş uçun oçiq spetsifikatsiya. Hozir u Linux Foundation tarkibiga kiradi.

**FastAPI** **OpenAPI** ga asoslangan.

Şu sababli bir neçta interaktiv hujjat interfeysi, avtomatik kod yaratiş va boşqa imkoniyatlar mavjud.

OpenAPI bir neçta turdagi security scheme ni e’lon qiliş imkonini beradi.

Ulardan foydalansangiz, standartga mos vositalar, jumladan, interaktiv hujjatlar bilan işlay olasiz.

OpenAPI da quyidagi security scheme lar bor:

* `apiKey` — ilovaga xos kalit. Uni quyidagilardan biri orqali uzatiş mumkin:
    * Query parameter.
    * Header.
    * Cookie.
* `http` — standart HTTP authentication usullari. Jumladan:
    * `bearer` — `Authorization` header qiymati `Bearer ` bilan boşlanadi va undan keyin token keladi. Bu usul OAuth2 dan olingan.
    * HTTP Basic authentication.
    * HTTP Digest va boşqalar.
* `oauth2` — OAuth2 da xavfsizlikni ta’minlaydigan jarayonlar (*flow*).
    * Ayrim flow lar Google, Facebook, X (Twitter) yoki GitHub kabi OAuth 2.0 authentication provider yaratişga mos:
        * `implicit`
        * `clientCredentials`
        * `authorizationCode`
    * Yana bitta flow orqali authentication ni ilovaning özida bevosita amalga oşiriş mumkin:
        * `password` — keyingi boblarda undan foydalaniş misollarini körib çiqamiz.
* `openIdConnect` — OAuth2 authentication ma’lumotlarini avtomatik topiş usulini ta’riflaydi.
    * Bunday avtomatik topiş tartibi OpenID Connect spetsifikatsiyasida belgilangan.


/// tip | Maslahat

Google, Facebook, X (Twitter), GitHub kabi taşqi authentication yoki authorization provider bilan integratsiya qiliş ham mumkin va nisbatan oson.

Ana şunday provider ning özini yaratiş murakkabroq. **FastAPI** işning katta qismini bajarib, sizga kerakli vositalarni taqdim etadi.

///

## **FastAPI** vositalari { #fastapi-utilities }

FastAPI ning `fastapi.security` modulida har bir security scheme bilan işlaşni soddalaştiradigan vositalar bor.

Keyingi boblarda **FastAPI** vositalari yordamida API ga himoya qöşişni örganasiz.

Ularning interaktiv hujjatlar bilan qanday avtomatik boğlanişini ham körasiz.
