# Password va Bearer bilan oddiy OAuth2 { #simple-oauth2-with-password-and-bearer }

Avvalgi bobni davom ettirib, xavfsizlik jarayoni töliq işlaşi uçun yetişmayotgan qismlarni qöşamiz.

## `username` va `password` ni qabul qiliş { #get-the-username-and-password }

`username` va `password` ni oliş uçun **FastAPI** ning xavfsizlik vositalaridan foydalanamiz.

OAuth2 dagi password flow böyiça client yoki foydalanuvçi `username` va `password` maydonlarini form data orqali yuborişi kerak.

Spetsifikatsiyada aynan şu nomlar belgilangan. `user-name` yoki `email` kabi nomlar mos kelmaydi.

Frontend da esa bu maydonlarga foydalanuvçi uçun qulay sarlavha bera olasiz.

Ma’lumotlar bazasi modellarida ham öz nomlaringizni işlatsa böladi.

Kiriş uçun *path operation* da spetsifikatsiyaga mos nomlar kerak. Şunda, masalan, tayyor interaktiv hujjatlar bilan ham işlaş mumkin.

Yana bir talab — `username` va `password` JSON da emas, form data sifatida yuboriladi.

### `scope` { #scope }

Client qöşimça `scope` form maydonini ham yuborişi mumkin.

Maydon nomi birlikda `scope`, lekin qiymati probel bilan ajratilgan bir neçta scope dan iborat uzun satr bölişi mumkin.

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

## `username` va `password` ni oladigan kod { #code-to-get-the-username-and-password }

Endi bu maydonlarni **FastAPI** vositalari bilan qabul qilamiz.

### `OAuth2PasswordRequestForm` { #oauth2passwordrequestform }

Avval `OAuth2PasswordRequestForm` ni import qiling. Uni `/token` *path operation* da `Depends` yordamida dependency sifatida körsating:

{* ../../docs_src/security/tutorial003.py hl[4,78] *}

`OAuth2PasswordRequestForm` — quyidagi maydonlarga ega form body ni e’lon qiladigan class dependency:

* `username`.
* `password`.
* Ixtiyoriy `scope` — probel bilan ajratilgan qiymatlardan iborat satr.
* Ixtiyoriy `grant_type`.

/// tip | Maslahat

Aslida OAuth2 spetsifikatsiyasi `grant_type` maydoni albatta `password` qiymati bilan yuborilişini talab qiladi. `OAuth2PasswordRequestForm` bu talabni majburiy tekşirmaydi.

Buni ham tekşiriş kerak bölsa, `OAuth2PasswordRequestForm` örniga `OAuth2PasswordRequestFormStrict` ni tanlang.

///

* Ixtiyoriy `client_id` (misolimizda kerak emas).
* Ixtiyoriy `client_secret` (misolimizda kerak emas).

/// note | Eslatma

**FastAPI** uçun `OAuth2PasswordRequestForm` va `OAuth2PasswordBearer` ning vazifalari har xil.

`OAuth2PasswordBearer` security scheme ekanini **FastAPI** biladi va uni şu sifatda OpenAPI ga qöşadi.

`OAuth2PasswordRequestForm` esa oddiy class dependency. Uni özingiz ham yoza olardingiz yoki `Form` parametrlarini bevosita e’lon qilişingiz mumkin edi.

Vazifa köp uçragani uçun **FastAPI** uni qulay tayyor vosita sifatida beradi.

///

### Form data bilan işlaş { #use-the-form-data }

/// tip | Maslahat

`OAuth2PasswordRequestForm` obyektida uzun satr tutgan `scope` atributi bölmaydi. Uning `scopes` atributida har bir yuborilgan scope alohida satr bölib, röyxatga ajratilgan.

Bu misolda `scopes` ni işlatmaymiz. Kerak bölganida undan foydalana olasiz.

///

Form maydonidagi `username` orqali foydalanuvçini misoldagi vaqtinçalik ma’lumotlar bazasidan toping.

Bunday foydalanuvçi yöq bölsa, “Incorrect username or password” xatosini qaytaramiz.

Buning uçun `HTTPException` dan foydalanamiz:

{* ../../docs_src/security/tutorial003.py hl[3,79:81] *}

### Parolni tekşiriş { #check-the-password }

Bu bosqiçda foydalanuvçini bazadan topdik, lekin parol hali tekşirilmagan.

Avval ma’lumotni Pydantic `UserInDB` modeliga joylaymiz.

Parolni oçiq matn sifatida saqlaş mumkin emas. Şuning uçun hozirça password hashing ni taqlid qiluvçi funksiya işlatamiz.

Parollar mos kelmasa, ayni xatoni qaytaramiz.

#### Password hashing { #password-hashing }

Hashing — ma’lumotni (bu yerda parolni) öqiganda ma’nosiz körinadigan baytlar ketma-ketligiga, ya’ni hash qiymatiga aylantiriş.

Bir xil kiriş ma’lumotlari bilan ayni hash hisoblansa, natija ham bir xil çiqadi.

Ammo hash dan asl parolni teskari ögiriş orqali tiklab bölmaydi.

##### Parol nega hash sifatida saqlanadi? { #why-use-password-hashing }

Ma’lumotlar bazasi öğirlansa, unda foydalanuvçilarning oçiq parollari örniga hash lar böladi.

Köplar bir parolni turli xizmatlarda işlatadi. Hash ning özini asl parol örnida boşqa tizimga kiritib bölmasligi şuning uçun muhim.

{* ../../docs_src/security/tutorial003.py hl[82:85] *}

#### `**user_dict` haqida { #about-user-dict }

`UserInDB(**user_dict)` quyidagi ma’noni anglatadi:

*`user_dict` dagi kalit va qiymatlarni nomlangan argumentlar sifatida bevosita uzating. Bu quyidagi yozuv bilan teng:*

```Python
UserInDB(
    username=user_dict["username"],
    email=user_dict["email"],
    full_name=user_dict["full_name"],
    disabled=user_dict["disabled"],
    hashed_password=user_dict["hashed_password"],
)
```

/// note | Eslatma

`**user_dict` haqida batafsilroq [qöşimça modellar bölimida](../extra-models.md#about-user-in-model-dump) öqing.

///

## Tokenni qaytariş { #return-the-token }

`token` endpoint JSON obyekti qaytarişi kerak.

Unda `token_type` maydoni böladi. Biz Bearer token işlatayotganimiz uçun qiymati `bearer`.

`access_token` maydonida esa access token ning özi satr sifatida saqlanadi.

Bu soddalaştirilgan misolda token örniga `username` ning özini qaytaramiz. Bu usul xavfsiz emas.

/// tip | Maslahat

Keyingi bobda password hashing va <abbr title="JSON Web Tokens">JWT</abbr> bilan haqiqiy xavfsiz yeçimni körib çiqamiz.

Hozir esa jarayonning asosiy qismlariga e’tibor qaratamiz.

///

{* ../../docs_src/security/tutorial003.py hl[87] *}

/// tip | Maslahat

Spetsifikatsiyaga köra, misoldagidek `access_token` va `token_type` maydonlariga ega JSON qaytariş kerak.

Bu javobni kodingizda özingiz yaratasiz. JSON kalitlari aynan şunday yozilsin.

Spetsifikatsiyaga mos keliş uçun özingiz yodda tutişingiz kerak bölgan talablardan asosiysi şu.

Qolgan qismlarni **FastAPI** bajaradi.

///

## Dependency larni yangilaş { #update-the-dependencies }

Endi dependency larimizni yangilaymiz.

`current_user` ni *faqat* faolligi tasdiqlangan foydalanuvçi uçun olişni istaymiz.

Şuning uçun `get_current_user` ga boğliq yangi `get_current_active_user` dependency sini yaratamiz.

Foydalanuvçi topilmasa yoki faol bölmasa, tegişli dependency HTTP xato qaytaradi.

Natijada endpoint ga faqat mavjud, authentication dan ötgan va faol foydalanuvçi yetib keladi:

{* ../../docs_src/security/tutorial003.py hl[58:66,69:74,94] *}

/// note | Eslatma

Javobga qöşayotgan `Bearer` qiymatli `WWW-Authenticate` header ham standartning bir qismi.

HTTP 401 “UNAUTHORIZED” xatosi javobida `WWW-Authenticate` header ham bölişi kerak.

Bizdagidek bearer token uçun uning qiymati `Bearer`.

Bu qöşimça header siz ham misol işlayveradi.

Bu yerda uni spetsifikatsiya talabiga mos keliş uçun berdik.

Siz yoki foydalanuvçilaringiz işlatadigan ayrim vositalar hozir yoxud kelajakda şu header ga tayanişi mumkin.

Standartning afzalligi ham şunda.

///

## Amalda sinab köriş { #see-it-in-action }

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilidagi interaktiv hujjatlarni oçing.

### Tizimga kiriş { #authenticate }

“Authorize” tugmasini bosing.

Quyidagi qiymatlarni kiriting:

Foydalanuvçi: `johndoe`

Parol: `secret`

<img src="/img/tutorial/security/image04.png">

Tizimga kirganingizdan keyin quyidagi köriniş çiqadi:

<img src="/img/tutorial/security/image05.png">

### Öz foydalanuvçi ma’lumotingizni oliş { #get-your-own-user-data }

Endi `/users/me` manzilidagi `GET` operation ni bajaring.

Öz foydalanuvçingiz ma’lumotlarini olasiz:

```JSON
{
  "username": "johndoe",
  "email": "johndoe@example.com",
  "full_name": "John Doe",
  "disabled": false,
  "hashed_password": "fakehashedsecret"
}
```

<img src="/img/tutorial/security/image06.png">

Qulf belgisini bosib tizimdan çiqing va öşa operation ni yana bajaring. HTTP 401 xatosi qaytadi:

```JSON
{
  "detail": "Not authenticated"
}
```

### Faol bölmagan foydalanuvçi { #inactive-user }

Endi faol bölmagan foydalanuvçi sifatida kirişni sinang:

Foydalanuvçi: `alice`

Parol: `secret2`

`/users/me` manzilidagi `GET` operation ni bajaring.

“Inactive user” xatosini olasiz:

```JSON
{
  "detail": "Inactive user"
}
```

## Xulosa { #recap }

Endi API uçun `username` va `password` ga asoslangan töliq xavfsizlik jarayonini yaratiş vositalari sizda bor.

Ular xavfsizlik tizimini istalgan ma’lumotlar bazasi, foydalanuvçi modeli yoki ma’lumot modeli bilan boğlaş imkonini beradi.

Qolgan muhim vazifa — misolni haqiqatan ham xavfsiz qiliş.

Keyingi bobda xavfsiz password hashing kutubxonasi va <abbr title="JSON Web Tokens">JWT</abbr> token lari bilan işlaşni körib çiqamiz.
