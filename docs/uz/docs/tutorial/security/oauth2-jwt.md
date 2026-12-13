# OAuth2 da parol va hashing, JWT bilan Bearer token { #oauth2-with-password-and-hashing-bearer-with-jwt-tokens }

Endi authentication jarayoni tayyor. Ilovani <abbr title="JSON Web Tokens">JWT</abbr> va xavfsiz password hashing yordamida himoyalaymiz.

Bu kodni öz ilovangizda ham işlatib, parollarning hash qiymatlarini ma’lumotlar bazasida saqlaşingiz mumkin.

Oldingi bobdagi misolni davom ettiramiz.

## JWT haqida { #about-jwt }

JWT — “JSON Web Tokens” iborasining qisqartmasi.

Bu standart JSON obyektini böş joylarsiz uzun, ixçam satrga kodlaş usulini belgilaydi. Natija quyidagiça körinadi:

```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
```

Bunday token şifrlanmagan, uni olgan odam tarkibidagi ma’lumotni öqiy oladi.

Token imzolangan. Özingiz bergan token qaytib kelganda, imzoni tekşirib, uni siz berganingizni tasdiqlay olasiz.

Masalan, amal qiliş muddati bir hafta bölgan token yarating. Foydalanuvçi ertasi kuni şu token bilan qaytsa, u tizimga allaqaçon kirganini bilasiz.

Bir haftadan keyin tokenning amal qiliş muddati tugaydi. Yangi token oliş uçun foydalanuvçi qayta kirişi kerak. Kimdir token içidagi muddatni özgartirsa, imzo mos kelmay qoladi va tekşiruv buni aniqlaydi.

JWT qanday tuzilganini misolda köriş uçun [https://jwt.io](https://jwt.io/) saytiga qarang.

## `PyJWT` ni örnatiş { #install-pyjwt }

Python da JWT yaratiş va tekşiriş uçun `PyJWT` kerak.

Loyihangizga `pyjwt` ni qöşing:

<div class="termy">

```console
$ uv add pyjwt

---> 100%
```

</div>

/// note | Eslatma

RSA yoki ECDSA kabi raqamli imzo algoritmlaridan foydalansangiz, cryptography kutubxonasini ham örnatadigan `pyjwt[crypto]` variantini tanlang.

Tafsilotlar [PyJWT ni örnatiş qöllanmasida](https://pyjwt.readthedocs.io/en/latest/installation.html) berilgan.

///

## Password hashing { #password-hashing }

Hashing matnni, bu misolda parolni, bir qaraşda ma’nosiz körinadigan baytlar ketma-ketligiga aylantiradi. Uni satr sifatida saqlaş mumkin.

Bir xil kiriş ma’lumotlari bilan ayni hash hisoblansa, natija ham bir xil çiqadi.

Ammo hash dan asl parolni teskari ögiriş orqali tiklab bölmaydi.

### Nega parolning hash qiymati saqlanadi? { #why-use-password-hashing }

Ma’lumotlar bazasi öğirlansa, unda foydalanuvçilarning oçiq parollari örniga hash lar böladi.

Demak, bazani qölga kiritgan odam undagi qiymatni parol sifatida boşqa tizimda sinab köra olmaydi. Köplar bir parolni bir neçta saytda işlatgani uçun bu muhim.

## `pwdlib` ni örnatiş { #install-pwdlib }

pwdlib — Python da parol hash lari bilan işlaş uçun qulay paket.

U bir neçta xavfsiz hashing algoritmini va ular bilan işlaş vositalarini qöllaydi.

Tavsiya etiladigan algoritm — Argon2.

Loyihangizga Argon2 bilan `pwdlib` ni qöşing:

<div class="termy">

```console
$ uv add "pwdlib[argon2]"

---> 100%
```

</div>

/// tip | Maslahat

`pwdlib` ni **Django**, **Flask** xavfsizlik plagini va boşqa tizimlar yaratgan parol hash larini taniydigan qilib ham sozlaşingiz mumkin.

Masalan, Django va FastAPI ilovalari bitta bazadagi ma’lumotdan foydalanişi yoki Django ilovasini bazani almaştirmasdan asta-sekin FastAPI ga köçiriş mumkin.

Bu orada foydalanuvçilar ham Django, ham **FastAPI** ilovasi orqali tizimga kira oladi.

///

## Parolni hash qiliş va tekşiriş { #hash-and-verify-the-passwords }

Kerakli vositalarni `pwdlib` dan import qiling.

Tavsiya etilgan sozlamalar bilan PasswordHash obyektini yarating. Parolni hash qiliş va tekşirişda şu obyektni işlatamiz.

/// tip | Maslahat

pwdlib bcrypt ni ham qöllaydi, lekin eskirgan algoritmlarni öz içiga olmaydi. Eski hash lar bilan işlaş uçun passlib tavsiya etiladi.

Masalan, boşqa tizim (deylik, Django) yaratgan hash orqali parolni tekşirib, yangi parollarni Argon2 yoki Bcrypt bilan hash qilişingiz mumkin.

Şu tariqa bir vaqtda bir neçta format bilan işlay olasiz.

///

Foydalanuvçidan kelgan parolning hash qiymatini hisoblaydigan yordamçi funksiya yozing.

Ikkinçi funksiya kiritilgan parol saqlangan hash ga mos kelişini tekşirsin.

Yana bir funksiya foydalanuvçini tekşirib, uning ma’lumotini qaytarsin.

{* ../../docs_src/security/tutorial004.py hl[8,49,51,58:59,62:63,72:79] *}

`authenticate_user` ga bazada yöq username berilsa ham, `verify_password` ni sinov uçun ajratilgan hash bilan çaqiramiz.

Şunda username mavjud bölsa ham, bölmasa ham, endpoint taxminan bir xil vaqtda javob beradi. Bu vaqt farqiga qarab qaysi username mavjudligini bilişga qaratilgan **timing attack** dan himoya qiladi.

/// note | Eslatma

Sinov bazasi `fake_users_db` da hash qilingan parolni köring: `"$argon2id$v=19$m=65536,t=3,p=4$wagCPXjifgvUFBzq4hqe3w$CYaIb8sB+wtD+Vu/P4uod1+Qof8h+1g7bbDlBID48Rc"`.

///

## JWT bilan işlaş { #handle-jwt-tokens }

Örnatilgan modullarni import qiling.

JWT ni imzalaş uçun tasodifiy maxfiy kalit yarating.

Xavfsiz tasodifiy kalit yaratiş uçun şu buyruqni bajaring:

<div class="termy">

```console
$ openssl rand -hex 32

09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7
```

</div>

Çiqqan qiymatni `SECRET_KEY` özgaruvçisiga köçiring. Misoldagi kalit örniga özingiz yaratgan kalitni işlating.

JWT imzosining algoritmi uçun `ALGORITHM` özgaruvçisini yarating va unga `"HS256"` qiymatini bering.

Tokenning amal qiliş muddati uçun ham özgaruvçi yarating.

Token endpoint qaytaradigan javob uçun Pydantic model yarating.

Yangi access token yaratadigan yordamçi funksiya yozing.

{* ../../docs_src/security/tutorial004.py hl[4,7,13:15,29:31,82:90] *}

## Dependency larni yangilaş { #update-the-dependencies }

`get_current_user` avvalgidek token qabul qilsin. Endi u JWT ni qayta işlaydi.

Kelgan tokenni dekodlab, tekşiring va joriy foydalanuvçini qaytaring.

Token yaroqsiz bölsa, darhol HTTP xatosini qaytaring.

{* ../../docs_src/security/tutorial004.py hl[93:110] *}

## `/token` *path operation* ni yangilaş { #update-the-token-path-operation }

Tokenning amal qiliş muddatini `timedelta` orqali belgilang.

Haqiqiy JWT access token yarating va uni qaytaring.

{* ../../docs_src/security/tutorial004.py hl[121:136] *}

### JWT dagi subject va `sub` haqida { #technical-details-about-the-jwt-subject-sub }

JWT spetsifikatsiyasida `sub` kaliti token kimga yoki nimaga tegişli ekanini (subject) bildiradi.

`sub` ixtiyoriy, lekin foydalanuvçi identifikatori uçun möljallangan joy aynan şu. Misolda undan foydalanamiz.

JWT faqat foydalanuvçini taniş va unga API orqali amal bajariş huquqini beriş bilan çeklanmaydi.

Masalan, subject maşina yoki blog yozuvini anglatişi ham mumkin.

Keyin şu obyektga tegişli ruxsatni qöşiş mumkin: maşina uçun “drive”, blog yozuvi uçun “edit”.

JWT ni foydalanuvçiga yoki botga bersangiz, u API yaratgan token orqali öşa amalni bajara oladi. Hatto alohida hisob oçişi ham şart bölmasligi mumkin.

Şu yöl bilan JWT murakkabroq vazifalarga ham moslaşadi.

Bunda turli obyektlarning ID qiymati bir xil bölişi mumkin. Masalan, foydalanuvçi, maşina va blog yozuvining har biri `foo` deb atalgan.

ID lar çalkaşmasligi uçun foydalanuvçi tokenidagi `sub` qiymatining boşiga `username:` qöşiş mumkin. Misolimizda `sub` qiymati `username:johndoe` bölar edi.

Muhimi, `sub` qiymati satr bölsin va butun ilova doirasida yagona obyektni bildirsin.

## Tekşirib köriş { #check-it }

Serverni işga tuşiring va [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilidagi hujjatlarni oçing.

Interfeys taxminan şunday körinadi:

<img src="/img/tutorial/security/image07.png">

Ilovaga avvalgidek ruxsat bering.

Quyidagi ma’lumotlar bilan kiring:

Username: `johndoe`
Password: `secret`

/// tip | Maslahat

Kodda “`secret`” parolining oçiq matni saqlanmaganiga e’tibor bering. Faqat hash qiymati bor.

///

<img src="/img/tutorial/security/image08.png">

`/users/me/` endpoint ga murojaat qiling. Quyidagi javobni olasiz:

```JSON
{
  "username": "johndoe",
  "email": "johndoe@example.com",
  "full_name": "John Doe",
  "disabled": false
}
```

<img src="/img/tutorial/security/image09.png">

Brauzerning dasturçi vositalarida yuborilayotgan ma’lumotni tekşiring. Parol faqat authentication va access token oliş uçun birinçi request da yuboriladi. Keyingi request larda faqat token ketadi:

<img src="/img/tutorial/security/image10.png">

/// note | Eslatma

`Authorization` header qiymati `Bearer ` bilan boşlanişiga e’tibor bering.

///

## `scopes` orqali ruxsatlarni aniqroq belgilaş { #advanced-usage-with-scopes }

OAuth2 da “scope” tuşunçasi bor.

Scope lar yordamida JWT ga aniq ruxsatlar töplamini boğlay olasiz.

Tokenni foydalanuvçiga yoki uçinçi tomonga bersangiz, API bilan faqat berilgan ruxsatlar doirasida işlaydi.

Ularning qöllanişi va **FastAPI** bilan integratsiyasi **çuqurlaştirilgan qöllanmada** tuşuntirilgan.

## Xulosa { #recap }

Şu paytgaça örganganlaringiz bilan OAuth2 va JWT standartlariga tayangan xavfsiz **FastAPI** ilovasini yarata olasiz.

Deyarli har qanday framework da xavfsizlik bilan işlaş tezda murakkablaşadi.

Jarayonni soddalaştiradigan köplab paketlar ma’lumot modeli, baza yoki imkoniyatlar tanlovini çegaralaydi. Haddan taşqari soddalaştirilgan ayrim paketlarda esa xavfsizlik nuqsonlari ham uçraydi.

---

**FastAPI** sizni muayyan baza, ma’lumot modeli yoki vositaga boğlab qöymaydi.

Loyihangizga eng mos vositalarni özingiz tanlaysiz.

`pwdlib` va `PyJWT` kabi keng tarqalgan, muntazam yangilanadigan paketlardan bevosita foydalana olasiz. **FastAPI** taşqi paketlarni ulaş uçun murakkab mexanizm talab qilmaydi.

U moslaşuvçanlik, işonçlilik va xavfsizlikni saqlagan holda işni soddalaştiradi.

Natijada OAuth2 kabi standart xavfsizlik protokolini nisbatan sodda tarzda qöllaş mumkin.

**Çuqurlaştirilgan qöllanmada** OAuth2 scope orqali ruxsatlarni yanada aniq belgilaşni örganasiz. Facebook, Google, GitHub, Microsoft va X (Twitter) kabi xizmatlar ham uçinçi tomon ilovalariga foydalanuvçi nomidan API ga murojaat qiliş huquqini berişda şu mexanizmdan foydalanadi.
