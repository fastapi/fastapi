# HTTP Basic Auth { #http-basic-auth }

Eng sodda holatlarda HTTP Basic Auth dan foydalansa böladi.

Bu usulda ilova foydalanuvçi nomi va parolni HTTP header orqali qabul qiladi.

Ular kelmasa, ilova HTTP 401 “Unauthorized” xatosini qaytaradi.

Javobda `WWW-Authenticate` header qiymati `Basic` böladi. Unda ixtiyoriy `realm` parametri ham bölişi mumkin.

Bu header brauzerga nom va parolni kiritadigan öz oynasini körsatişni bildiradi.

Ma’lumotlarni kiritgaç, brauzer ularni header orqali avtomatik yuboradi.

## Oddiy HTTP Basic Auth { #simple-http-basic-auth }

* `HTTPBasic` va `HTTPBasicCredentials` ni import qiling.
* `HTTPBasic` yordamida `security` scheme yarating.
* *Path operation* da `security` ni dependency sifatida qöşing.
* Natijada `HTTPBasicCredentials` obyekti qaytadi:
    * Uning `username` va `password` atributlarida yuborilgan ma’lumot böladi.

{* ../../docs_src/security/tutorial006.py hl[4,8,12] *}

URL ni birinçi marta oçganingizda yoki hujjatlarda “Execute” tugmasini bosganingizda, brauzer nom va parolni söraydi:

<img src="/img/tutorial/security/image12.png">

## Foydalanuvçi nomini tekşiriş { #check-the-username }

Töliqroq misolni köraylik.

Foydalanuvçi nomi va parol töğriligini dependency orqali tekşiring.

Buning uçun Python ning standart [`secrets`](https://docs.python.org/3/library/secrets.html) modulidan foydalaning.

`secrets.compare_digest()` faqat `bytes` yoki ASCII belgilardan iborat `str` qabul qiladi. Masalan, `Sebastián` nomidagi `á` harfini bu funksiya satr sifatida qabul qilmaydi.

Şuning uçun avval `username` va `password` qiymatlarini UTF-8 yordamida `bytes` ga ötkazamiz.

Keyin `secrets.compare_digest()` yordamida `credentials.username` qiymati `"stanleyjobson"`, `credentials.password` qiymati esa `"swordfish"` ekanini tekşiramiz.

{* ../../docs_src/security/tutorial007.py hl[1,12:24] *}

Mazmunan bu quyidagi tekşiruvga öxşaydi:

```Python
if not (credentials.username == "stanleyjobson") or not (
    credentials.password == "swordfish"
):
    # Return some error
    ...
```

`secrets.compare_digest()` ning afzalligi — timing attack deb ataladigan hujum turiga qarşi himoya.

### Timing attack { #timing-attacks }

Timing attack deganda nima tuşuniladi?

Foydalanuvçi nomi va parolni tekşiradigan funksiyani olaylik.

Masalan, unga `johndoe` va `love123` yuborildi.

Ilovada oddiy soliştiriş taxminan quyidagidek körinadi:

```Python
if "johndoe" == "stanleyjobson" and "love123" == "swordfish":
    ...
```

`johndoe` va `stanleyjobson` ning birinçi belgilariyoq farq qiladi. Oddiy soliştiriş farqni topgaç, qolgan qismini tekşirmasdan `False` qaytarişi mumkin. Ilova “Incorrect username or password” degan xabarni körsatadi.

Endi `stanleyjobsox` va `love123` bilan uçraydigan holatni soliştiring.

Ilova kodi quyidagidek böladi:

```Python
if "stanleyjobsox" == "stanleyjobson" and "love123" == "swordfish":
    ...
```

Ikkala nom `stanleyjobso` bilan boşlanadi. Nomlar farq qilişi keyinroq aniqlanişi va ayni xato xabari bir oz keçroq qaytişi mumkin.

#### Javob vaqti nimani oçib qöyişi mumkin? { #the-time-to-answer-helps-the-attackers }

Javob matni doim bir xil bölsa ham, tekşiruvning qança vaqt olgani maxfiy qiymat haqida ma’lumot berib qöyişi mumkin.

Şuning uçun himoyani faqat xato xabarlarining bir xilligiga boğlab qöymang.

#### Amaliy xavf { #a-professional-attack }

Vaqtdagi farq bitta request da bilinmasligi mumkin, ammo köp marta ölçanganda sezilarli böladi.

Şu sababli nom va parolni tekşiradigan funksiya soliştirilayotgan qiymatga qarab erta töxtab qolmasligi kerak.

#### `secrets.compare_digest()` bilan himoyalaş { #fix-it-with-secrets-compare-digest }

Misolimizda aynan şu sababli `secrets.compare_digest()` işlatilgan.

U `stanleyjobsox` va `johndoe` nomlarini `stanleyjobson` bilan soliştirganda bir xil prefiks uzunligiga tayanib erta töxtamaydi. Parol tekşiruvida ham şu xususiyat muhim.

Ilovada `secrets.compare_digest()` ni işlatib, soliştiriş paytidagi şu turdagi ma’lumot sizib çiqişiga qarşi himoyalanasiz.

### Xatoni qaytariş { #return-the-error }

Ma’lumot xato bölsa, xuddi ma’lumot yuborilmagandagi kabi 401 status code bilan `HTTPException` kötaring. Brauzer kiriş oynasini yana oçişi uçun `WWW-Authenticate` header ni ham qöşing:

{* ../../docs_src/security/tutorial007.py hl[26:30] *}
