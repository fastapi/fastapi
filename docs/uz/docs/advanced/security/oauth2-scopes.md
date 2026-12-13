# OAuth2 scopes { #oauth2-scopes }

OAuth2 scope larini **FastAPI** da bevosita işlatiş mumkin. Ularni qöllaş framework ga kiritilgan.

Bu OpenAPI tavsifi va API hujjatlariga ulangan, OAuth2 standartiga mos tizimda har bir amal uçun ruxsatlarni alohida belgilaş imkonini beradi.

Facebook, Google, GitHub, Microsoft va X (Twitter) kabi yirik authentication provider lar foydalanuvçi va ilovalarga muayyan ruxsatlarni beriş uçun OAuth2 scope laridan foydalanadi.

Biror ilovaga Facebook, Google, GitHub, Microsoft yoki X (Twitter) orqali kirganingizda, öşa ilova OAuth2 bilan birga scope larni işlatadi.

Quyida **FastAPI** ilovasida OAuth2 scope lari orqali authentication (kimligini tekşiriş) va authorization (nimaga ruxsati borligini tekşiriş) ni körib çiqamiz.

/// warning | Ogohlantiriş

Bu çuqurlaştirilgan mavzu. Endi örganayotgan bölsangiz, uni keyinga qoldira olasiz.

OAuth2 scope larini qöllaş majburiy emas. Authentication va authorization ni loyihangizga mos usulda amalga oşirişingiz mumkin.

OAuth2 scope lari OpenAPI orqali API tavsifi va interaktiv hujjatlarga qulay ulanadi.

Scope larni va boşqa xavfsizlik talablarini amalda tekşiriş esa öz kodingiz zimmasida.

Köp hollarda OAuth2 scope lari loyiha uçun ortiqça murakkablik keltiradi.

Sizga ular kerak bölsa yoki qanday işlaşi qiziq bölsa, davom eting.

///

## OAuth2 scopes va OpenAPI { #oauth2-scopes-and-openapi }

OAuth2 spetsifikatsiyasida scope lar böş joy bilan ajratilgan satrlar röyxati sifatida ifodalanadi.

Har bir scope matni turli formatda bölişi mumkin, ammo öz içida böş joy saqlamasligi kerak.

Har bir scope muayyan **ruxsatni** bildiradi.

OpenAPI da (jumladan, API hujjatlarida) security scheme larni ta’riflaş mumkin.

Security scheme OAuth2 dan foydalansa, unda scope larni e’lon qiliş va işlatiş ham mumkin.

Har bir scope — probelsiz satr.

Odatda u muayyan ruxsatni bildiradi. Masalan:

* Keng tarqalgan misollar: `users:read` yoki `users:write`.
* Facebook / Instagram da `instagram_basic` işlatiladi.
* Google da `https://www.googleapis.com/auth/drive` işlatiladi.

/// note | Eslatma

OAuth2 da scope — muayyan talab qilinadigan ruxsatni bildiruvçi satr.

Unda `:` kabi belgi qatnaşişi yoki hatto töliq URL bölişi mumkin.

Bunday tafsilotlarni har bir tizim özi belgilaydi.

OAuth2 uçun bularning hammasi oddiy satr.

///

## Umumiy köriniş { #global-view }

Avval asosiy qöllanmadagi [OAuth2, password hashing va JWT bilan Bearer token](../../tutorial/security/oauth2-jwt.md) misolidan qaysi qismlar özgarganini körib çiqaylik. Bu safar OAuth2 scope laridan foydalanamiz:

{* ../../docs_src/security/tutorial005.py hl[5,9,13,47,65,106,108:116,122:126,130:136,141,157] *}

Endi har bir özgarişni alohida tahlil qilamiz.

## OAuth2 security scheme { #oauth2-security-scheme }

Birinçi özgariş — OAuth2 security scheme da ikkita mavjud scope ni e’lon qilamiz: `me` va `items`.

`scopes` parametri `dict` qabul qiladi. Har bir kalit — scope nomi, qiymat esa uning tavsifi:

{* ../../docs_src/security/tutorial005.py hl[63:66] *}

E’lon qilingan scope lar hujjatlarda tizimga kiriş yoki ilovaga ruxsat beriş paytida körinadi.

Siz `me` va `items` orasidan qaysi ruxsatlarni berişni tanlaysiz.

Facebook, Google yoki GitHub orqali kirganda ilovaga ruxsat beriş ham şu mexanizm asosida işlaydi:

<img src="/img/tutorial/security/image11.png">

## Scope lar bilan JWT { #jwt-token-with-scopes }

Token beradigan *path operation* ni söralgan scope larni qaytaradigan qilib özgartiring.

Öşa `OAuth2PasswordRequestForm` dan foydalanamiz. Undagi `scopes` xususiyati request da kelgan scope larning har birini `str` sifatida saqlaydigan `list` dir.

Scope larni JWT tarkibida qaytaramiz.

/// danger | Diqqat

Misol sodda bölişi uçun söralgan scope larni bevosita tokenga qöşyapmiz.

Haqiqiy ilovada faqat foydalanuvçiga beriş mumkin bölgan yoki oldindan ruxsat etilgan scope larni qöşing.

///

{* ../../docs_src/security/tutorial005.py hl[157] *}

## *Path operation* va dependency larda scope e’lon qiliş { #declare-scopes-in-path-operations-and-dependencies }

`/users/me/items/` manzilidagi *path operation* `items` scope ni talab qilişini belgilaymiz.

Buning uçun `fastapi` dan `Security` ni import qilib, uni işlatamiz.

`Depends` kabi, `Security` ham dependency e’lon qiladi. Uning qöşimça `scopes` parametri scope nomlari (satrlar) röyxatini qabul qiladi.

Bu yerda `Security` ga `get_current_active_user` funksiyasini dependency sifatida beramiz, xuddi `Depends` ga berganimiz kabi.

Şuningdek, scope larni `list` sifatida beramiz. Bu safar faqat `items` bor. Bir neçtasini ham körsatiş mumkin.

`get_current_active_user` özining sub-dependency sini `Depends` yoki `Security` bilan e’lon qila oladi. Bu yerda `get_current_user` ni e’lon qilib, unga qöşimça scope talabi qöyamiz.

Bu misolda `me` talab qilinadi. Bir neçta scope talab qiliş ham mumkin.

/// note | Eslatma

Turli scope larni albatta turli joyda belgilaş şart emas.

Misolda **FastAPI** turli darajalarda e’lon qilingan scope lar bilan qanday işlaşini körsatiş uçun şunday qildik.

///

{* ../../docs_src/security/tutorial005.py hl[5,141,172] *}

/// note | Texnik tafsilotlar

`Security` aslida `Depends` ning subclass i. Unda bitta qöşimça parametr bor, quyida körib çiqamiz.

`Security` işlatilsa, **FastAPI** talab qilingan scope larni biladi, ularni içki jarayonda işlatadi va OpenAPI hujjatlarida körsatadi.

`fastapi` dan import qilinadigan `Query`, `Path`, `Depends`, `Security` va boşqalar esa amalda maxsus class obyektlarini qaytaradigan funksiyalardir.

///

## `SecurityScopes` dan foydalaniş { #use-securityscopes }

Endi `get_current_user` dependency sini yangilang.

Yuqoridagi dependency lar şu funksiyaga tayanadi.

Avval yaratgan OAuth2 scheme ni şu yerda `oauth2_scheme` nomli dependency sifatida e’lon qilamiz.

Bu funksiyaning özi scope talab qilmaydi. Şuning uçun `oauth2_scheme` bilan birga `Depends` ni işlatiş yetarli. Scope körsatilmasa, `Security` şart emas.

`fastapi.security` dan import qilingan `SecurityScopes` tipidagi maxsus parametrni ham e’lon qilamiz.

`SecurityScopes` bu jihatdan `Request` ga öxşaydi. `Request` tipi orqali request obyektining özini olgan edik.

{* ../../docs_src/security/tutorial005.py hl[9,106] *}

## `scopes` qiymatidan foydalaniş { #use-the-scopes }

`security_scopes` parametri `SecurityScopes` tipida böladi.

Uning `scopes` xususiyatida şu dependency ning özi va uni sub-dependency sifatida işlatadigan yuqoridagi barça dependency lar talab qilgan scope lar jamlanadi. Quyida daraxt misolida buni yana körib çiqamiz.

`SecurityScopes` class iga mansub `security_scopes` obyektida `scope_str` ham bor. Unda scope lar böş joy bilan ajratilgan bitta satrga yiğilgan. Bizga şu satr kerak böladi.

Keyin bir neçta joyda `raise` orqali kötariş uçun oldindan `HTTPException` yaratamiz.

Exception tarkibiga talab qilingan scope larni (agar bor bölsa) `scope_str` orqali böş joy bilan ajratilgan satr körinişida kiritamiz. Uni spetsifikatsiya talabiga köra `WWW-Authenticate` header ida beramiz.

{* ../../docs_src/security/tutorial005.py hl[106,108:116] *}

## `username` va ma’lumot tuzilişini tekşiriş { #verify-the-username-and-data-shape }

`username` kelganini tekşirib, scope larni ajratib olamiz.

Keyin ma’lumotni Pydantic modeli bilan tekşirib, `ValidationError` ni tutamiz. JWT öqilmasa yoki Pydantic tekşiruvi muvaffaqiyatsiz tugasa, oldin yaratgan `HTTPException` ni kötaramiz.

Buning uçun `TokenData` Pydantic modeliga `scopes` xususiyatini qöşamiz.

Pydantic orqali scope lar aynan `str` qiymatlaridan iborat `list`, `username` esa `str` ekanini tekşira olamiz.

Masalan, röyxat örniga `dict` yoki boşqa tip kelib qolsa, ilova keyinroq xato berib, xavfsizlik muammosi yuzaga kelişi mumkin.

Şu username li foydalanuvçi mavjudligini ham tekşiramiz. Topilmasa, öşa exception ni kötaramiz.

{* ../../docs_src/security/tutorial005.py hl[47,117:129] *}

## `scopes` ni tekşiriş { #verify-the-scopes }

Olingan tokenda dependency ning özi hamda unga tayanadigan barça qismlar (jumladan *path operation* lar) söragan scope lar borligini tekşiramiz. Birortasi yetişmasa, `HTTPException` kötaramiz.

Buning uçun `security_scopes.scopes` ni öqiymiz. U barça kerakli scope larni `str` sifatida saqlaydigan `list`.

{* ../../docs_src/security/tutorial005.py hl[130:136] *}

## Dependency daraxti va scope lar { #dependency-tree-and-scopes }

Dependency daraxti va scope lar örtasidagi boğlanişni yana bir marta körib çiqaylik.

`get_current_active_user` ning sub-dependency si — `get_current_user`. Demak, `get_current_active_user` da e’lon qilingan `"me"` scope `get_current_user` ga beriladigan `security_scopes.scopes` röyxatiga tuşadi.

*Path operation* ning özi ham `"items"` ni talab qiladi. Demak, `get_current_user` ga berilgan `security_scopes.scopes` röyxatida u ham böladi.

Dependency va scope lar daraxti şunday tuzilgan:

* `read_own_items` *path operation* quyidagiga tayanadi:
    * Talab qilingan scope — `["items"]`, dependency esa:
    * `get_current_active_user`:
        * `get_current_active_user` funksiyasi öz navbatida quyidagiga tayanadi:
            * Talab qilingan scope — `["me"]`, dependency esa:
            * `get_current_user`:
                * `get_current_user` funksiyasi:
                    * Özidan qöşimça scope talab qilmaydi.
                    * `oauth2_scheme` dependency sidan foydalanadi.
                    * `SecurityScopes` tipidagi `security_scopes` parametrini qabul qiladi:
                        * Parametrning `scopes` xususiyati yuqorida e’lon qilingan scope larni `list` da yiğadi:
                            * `read_own_items` uçun `security_scopes.scopes` qiymati `["me", "items"]` böladi.
                            * `read_users_me` uçun `security_scopes.scopes` qiymati `["me"]` böladi, çunki bu talab `get_current_active_user` da belgilangan.
                            * `read_system_status` uçun `security_scopes.scopes` qiymati `[]`. *Path operation* scope li `Security` e’lon qilmagan, uning `get_current_user` dependency si ham `scopes` talab qilmaydi.

/// tip | Maslahat

Bu usulning muhim tomoni — ayni `get_current_user` har bir *path operation* uçun turli `scopes` röyxatini tekşiradi.

Röyxat aynan şu *path operation* va uning dependency daraxtida körsatilgan `scopes` qiymatlariga boğliq.

///

## `SecurityScopes` haqida batafsil { #more-details-about-securityscopes }

`SecurityScopes` ni daraxtning istalgan joyida, hatto bir neçta joyida işlatişingiz mumkin. Uni faqat eng yuqoridagi dependency ga beriş şart emas.

Unda **aynan şu** *path operation* va **aynan şu** dependency daraxti böyiça joriy `Security` dependency lari hamda ularga tayanadigan qismlar e’lon qilgan scope lar böladi.

Şu tufayli bitta markaziy funksiya tokenning kerakli scope larga egaligini tekşira oladi. Har bir *path operation* esa özi talab qilgan scope larni alohida körsatadi.

Har bir *path operation* uçun tekşiruv mustaqil bajariladi.

## Sinab köriş { #check-it }

API hujjatlarini oçib, tizimga kiring va qaysi scope larga ruxsat bermoqçi ekaningizni tanlang.

<img src="/img/tutorial/security/image11.png">

Birorta scope tanlamasangiz ham authentication dan ötasiz. Lekin `/users/me/` va `/users/me/items/` ga kirganda ruxsat yetarli emasligi haqida xato olasiz. `/status/` dan esa foydalana olasiz.

Faqat `me` ni tanlagan bölsangiz, `/users/me/` oçiladi. `items` tanlanmagani uçun `/users/me/items/` ga ruxsat bölmaydi.

Uçinçi tomon ilovasi ham foydalanuvçi bergan token bilan şu *path operation* larga murojaat qilsa, natija foydalanuvçi bergan ruxsatlarga boğliq böladi.

## Uçinçi tomon ilovalari bilan integratsiya { #about-third-party-integrations }

Misolda OAuth2 “password” flow dan foydalandik.

Bu usul özingiz nazorat qiladigan ilovaga öz frontend ingiz orqali kiriş holatiga mos keladi.

Bu yerda `username` va `password` ni qabul qiladigan frontend öz nazoratingizda.

Boşqa ilovalar ulanadigan OAuth2 xizmati, masalan, Facebook, Google yoki GitHub ga öxşaş authentication provider yaratayotgan bölsangiz, boşqa flow dan foydalaning.

Bunday integratsiyalarda implicit flow keng tarqalgan edi.

Code flow köproq qadam talab qiladi, ammo xavfsizroq. Soddaroq integratsiya uçun köplab provider lar implicit flow ni ham taklif qilgan.

/// note | Eslatma

Har bir authentication provider öz flow larini brendiga mos nom bilan ataşi mumkin.

Asosida esa bitta OAuth2 standarti yotadi.

///

**FastAPI** bu OAuth2 flow lari uçun kerakli vositalarni `fastapi.security.oauth2` da taqdim etadi.

## Decorator ning `dependencies` parametrida `Security` { #security-in-decorator-dependencies }

Decorator ning `dependencies` parametriga `Depends` röyxatini berganingiz kabi ([Path operation decorator laridagi dependency lar](../../tutorial/dependencies/dependencies-in-path-operation-decorators.md)), unga `scopes` bilan `Security` ni ham bera olasiz.
