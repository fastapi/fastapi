# HTTPS haqida { #about-https }

Bir qaraganda HTTPS şunçaki yoqiladigan yoki öçiriladigan sozlamadek tuyuladi.

Aslida u bir neçta qismdan iborat.

/// tip | Maslahat

Agar vaqtingiz kam bölsa yoki hozir tafsilotlar kerak bölmasa, keyingi bölimlarga öting. U yerda turli usullar bilan HTTPS ni sozlaş qadamlari berilgan.

///

**HTTPS asoslarini** foydalanuvçi nuqtayi nazaridan örganiş uçun [https://howhttps.works/](https://howhttps.works/) saytiga qarang.

**Dasturçi sifatida** HTTPS bilan işlaşda quyidagilarni yodda tuting:

* HTTPS uçun **serverda** işonçli **uçinçi tomon** bergan **sertifikat** bölişi kerak.
    * Bunday sertifikatni server öziga bermaydi. Uni uçinçi tomondan **oladi**.
* Sertifikatlarning **amal qiliş muddati** bor.
    * Bu muddat **tugaydi**.
    * Sertifikatni **yangilaş**, ya’ni uçinçi tomondan **qayta oliş** kerak.
* Ulaniş TCP orqali şifrlanadi.
    * Bu qatlam **HTTP dan pastda** joylaşgan.
    * **Sertifikat va şifrlaş** bilan boğliq amallar **HTTP dan oldin** bajariladi.
* **TCP domen nomlari haqida bilmaydi**. U IP manzillari bilan işlaydi.
    * Client sörayotgan **domen** haqidagi ma’lumot **HTTP** tarkibida ham beriladi.
* **HTTPS sertifikati** muayyan **domen** uçun beriladi. Lekin şifrlangan aloqa HTTP request dan domenni öqiş **imkoni paydo bölişidan oldin** örnatiladi.
* **Qöşimça mexanizmsiz** har bir **IP manzilga faqat bitta HTTPS sertifikati** töğri kelar edi.
    * Server qançalik kuçli yoki undagi ilovalar qançalik kiçik bölişidan qat’i nazar, şu çeklov saqlanardi.
    * Buning **yeçimi** bor.
* HTTP dan oldin şifrlaşni boşqaradigan **TLS** protokolida **[<abbr title="Server Name Indication">SNI</abbr>](https://en.wikipedia.org/wiki/Server_Name_Indication)** kengaytmasi bor.
    * SNI yordamida **bitta IP manzilli** server bir neçta **HTTPS sertifikati** bilan turli **domen va ilovalarga** xizmat körsata oladi.
    * Buning uçun serverning **ommaviy IP manzilini** tinglaydigan **bitta dastur** tegişli **barça HTTPS sertifikatlaridan** foydalana olişi kerak.
* Himoyalangan ulaniş örnatilganidan **keyin** ham muloqot protokoli **HTTP** bölib qoladi.
    * Xabarlar **HTTP protokoli** böyiça yuboriladi, tarkibi esa **şifrlanadi**.

Amalda server kompyuterida **HTTPS bilan boğliq işlarni bitta dastur** bajaradi. U **şifrlangan HTTPS request** ni qabul qiladi, uni oçib, **HTTP request** sifatida ilovaga (bizning misolda **FastAPI** ga) uzatadi. Ilovadan **HTTP response** kelgaç, uni tegişli sertifikat asosida örnatilgan ulanişda **şifrlab**, clientga **HTTPS** orqali qaytaradi. Bunday dastur **[TLS Termination Proxy](https://en.wikipedia.org/wiki/TLS_termination_proxy)** deb ataladi.

TLS Termination Proxy sifatida quyidagilardan foydalaniş mumkin:

* Traefik (sertifikatlarni ham yangilay oladi)
* Caddy (sertifikatlarni ham yangilay oladi)
* Nginx
* HAProxy

## Let's Encrypt { #lets-encrypt }

Let's Encrypt paydo bölişidan oldin işonçli taşkilotlar **HTTPS sertifikatlarini** sotar edi.

Sertifikat oliş ança murakkab bölib, köp hujjat töldirişni talab qilar, narxi ham qimmat edi.

Keyin **[Let's Encrypt](https://letsencrypt.org/)** yaratildi.

Bu Linux Foundation loyihasi **HTTPS sertifikatlarini bepul** va avtomatik beradi. Ularda standart kriptografik himoya qöllanadi. Amal qiliş muddati qisqa (taxminan uç oy) bölgani uçun bitta sertifikat bilan boğliq xavf ham qisqaroq vaqt saqlanadi.

Domenga egalik xavfsiz usulda tekşiriladi, sertifikat esa avtomatik yaratiladi. Şu tariqa uni yangilaşni ham avtomatlaştiriş mumkin.

Maqsad — sertifikat oliş va yangilaşni avtomatlaştirib, **HTTPS dan doimiy va bepul foydalaniş** imkonini beriş.

## Dasturçi uçun HTTPS { #https-for-developers }

HTTPS orqali API ga murojaat qilinganda nimalar sodir bölişini dasturçi uçun muhim qadamlar asosida körib çiqamiz.

### Domen nomi { #domain-name }

Odatda avval **domen nomini röyxatdan ötkazasiz**, söng uni DNS serverda sozlaysiz. DNS xizmatini cloud provider ingiz ham taqdim etişi mumkin.

Keyin <dfn title="Vaqt ötişi bilan özgarmaydigan, statik">doimiy</dfn> **ommaviy IP manzilga** ega bulut serveri (virtual maşina) yoki şunga öxşaş server olasiz.

DNS da **domeningizni** serverning **ommaviy IP manziliga** yönaltiradigan yozuv (`A record`) yaratasiz.

Odatda bu işni bir marta, dastlabki sozlaş vaqtida bajarasiz.

/// tip | Maslahat

Domenni sozlaş HTTPS ulanişidan ança oldin bajariladi. Keyingi qadamlar domen va IP manziliga tayangani uçun uni ham körib çiqdik.

///

### DNS { #dns }

Endi bevosita HTTPS aloqasini körib çiqamiz.

Avval brauzer **DNS serverlaridan** domenning **IP manzilini** söraydi. Misolimizda domen — `someapp.example.com`.

DNS serverlar brauzerga qaysi **IP manzilga** ulanişni bildiradi. Bu DNS da oldin körsatgan serveringizning ommaviy manzili.

<img src="/img/deployment/https/https01.drawio.svg">

### TLS handshake boşlanişi { #tls-handshake-start }

Brauzer şu IP manzilning **443-portiga** (HTTPS portiga) ulanadi.

Avval client va server aloqa örnatadi, qöllanadigan kriptografik kalitlar va boşqa tafsilotlarni kelişib oladi.

<img src="/img/deployment/https/https02.drawio.svg">

TLS ulanişini örnatuvçi şu muloqot **TLS handshake** deb ataladi.

### SNI kengaytmasi bilan TLS { #tls-with-sni-extension }

Serverda muayyan **IP manzil** va **port** juftligini odatda **bitta process** tinglaydi. Öşa IP manzilning boşqa portlarini boşqa process lar tinglaşi mumkin.

HTTPS odatda `443` portidan foydalanadi. Bizga aynan şu port kerak.

Bu portni tinglaydigan process bizning misolda **TLS Termination Proxy** böladi.

TLS Termination Proxy bir yoki bir neçta **TLS sertifikati** (HTTPS sertifikati) bilan işlay oladi.

Proxy **SNI kengaytmasi** orqali client qaysi domenga ulanayotganini biladi va mavjud TLS (HTTPS) sertifikatlaridan şu domenga mosini tanlaydi.

Misolimizda u `someapp.example.com` sertifikatini tanlaydi.

<img src="/img/deployment/https/https03.drawio.svg">

Client sertifikat bergan taşkilotga (bu misolda Let's Encrypt ga) **işonadi**. Şu asosda sertifikatning haqiqiyligini **tekşira oladi**.

Client va TLS Termination Proxy sertifikat iştirokida TCP orqali keyingi xabarlarni **qanday şifrlaşni kelişib oladi**. Şu bilan **TLS handshake** tugaydi.

Endi ular orasida TLS ta’minlagan **şifrlangan TCP ulanişi** bor. Şu ulaniş orqali **HTTP muloqoti** boşlanadi.

**HTTPS** — oddiy **HTTP** xabarlarini oçiq TCP ulanişi örniga **himoyalangan TLS ulanişi** içida yuboriş usuli.

/// tip | Maslahat

E’tibor bering, şifrlaş HTTP dan pastda, **TCP ulanişi ustida** bajariladi.

///

### HTTPS request { #https-request }

Client va server (aniqroği, brauzer va TLS Termination Proxy) orasida **şifrlangan TCP ulanişi** bor. Ular endi **HTTP orqali** muloqot qila oladi.

Client **HTTPS request** yuboradi, ya’ni HTTP request ni şifrlangan TLS ulanişi orqali uzatadi.

<img src="/img/deployment/https/https04.drawio.svg">

### Request ni şifrdan çiqariş { #decrypt-the-request }

TLS Termination Proxy kelişilgan usul bilan **request ni şifrdan çiqaradi** va **oçiq HTTP request** ni ilova işlayotgan process ga uzatadi. Masalan, bu Uvicorn orqali FastAPI ni işlatayotgan process bölişi mumkin.

<img src="/img/deployment/https/https05.drawio.svg">

### HTTP response { #http-response }

Ilova request ni qayta işlab, TLS Termination Proxy ga **şifrlanmagan HTTP response** yuboradi.

<img src="/img/deployment/https/https06.drawio.svg">

### HTTPS response { #https-response }

TLS Termination Proxy response ni avval `someapp.example.com` sertifikati bilan örnatilgan ulanişdagi kalitlar yordamida **şifrlaydi** va brauzerga yuboradi.

Brauzer response ning butunligini va tegişli kalit bilan şifrlanganini tekşiradi. Söng uni **şifrdan çiqarib**, qayta işlaydi.

<img src="/img/deployment/https/https07.drawio.svg">

Avval **HTTPS sertifikati** orqali kelişilgan kriptografik himoya tufayli client (brauzer) response tegişli serverdan kelganini biladi.

### Bir neçta ilova { #multiple-applications }

Bir serverda yoki bir neçta serverda **bir neçta ilova**, masalan, boşqa API dasturlari yoki ma’lumotlar bazasi ham işlaşi mumkin.

Muayyan IP manzil va portni bizning misolda bitta process — TLS Termination Proxy — egallaydi. Boşqa ilovalar ayni **ommaviy IP va port juftligini** egallamasa, ular ham öşa serverlarda yonma-yon işlay oladi.

<img src="/img/deployment/https/https08.drawio.svg">

TLS Termination Proxy şunday qilib **bir neçta domen** sertifikatlarini va HTTPS ulanişlarini boşqaradi, har bir request ni esa tegişli ilovaga yönaltiradi.

### Sertifikatni yangilaş { #certificate-renewal }

Har bir sertifikatning **muddati tugaydi** (bu misolda olinganidan taxminan uç oy keyin).

Yangilaş dasturi Let's Encrypt ga ulanib, sertifikatlarni yangilaydi. Bu alohida dastur yoki TLS Termination Proxy ning özi bölişi mumkin.

<img src="/img/deployment/https/https.drawio.svg">

**TLS sertifikati domen nomiga** boğlanadi. IP manzil özgarişi mumkin.

Sertifikatni yangilovçi dastur **domenga egalik va uni boşqariş huquqini** sertifikat beruvçi taşkilotga (Let's Encrypt ga) isbotlaşi kerak.

Buning uçun ilova ehtiyojlariga mos bir neçta usul mavjud. Keng tarqalganlari:

* **DNS yozuvlarini özgartiriş**.
    * Dastur DNS provider API sini qöllay olişi kerak. Bu usulni qöllay olişingiz qaysi provider dan foydalanişingizga boğliq.
* Domenga mos ommaviy IP manzilda heç bölmaganda sertifikat oliş paytida **server sifatida işlaş**.
    * Yuqorida körganimizdek, muayyan IP manzil va portni bitta process tinglaydi.
    * TLS Termination Proxy ning özi sertifikatni yangilay olişi aynan şuning uçun qulay.
    * Aks holda proxy ni vaqtinça töxtatib, sertifikat oluvçi dasturni işga tuşiriş, yangi sertifikatlarni proxy ga körsatiş va uni qayta işga tuşiriş kerak bölişi mumkin. Proxy töxtagan vaqtda foydalanuvçilar ilovaga ulana olmaydi.

Ilova xizmat körsatişda davom etayotgan paytda sertifikatlarni yangilaş imkoniyati — ularni bevosita ilova serveriga (masalan, Uvicorn ga) beriş örniga **HTTPS uçun alohida TLS Termination Proxy** işlatişning asosiy sabablaridan biri.

## Proxy uzatadigan header lar { #proxy-forwarded-headers }

HTTPS ni proxy boşqarganda **ilova serveri** (masalan, FastAPI CLI işga tuşirgan Uvicorn) HTTPS ulanişining tafsilotlarini körmaydi. U **TLS Termination Proxy** bilan oddiy HTTP orqali muloqot qiladi.

Request ni **ilova serveriga** uzatişdan oldin **proxy** odatda ayrim HTTP header larni belgilaydi. Bu ilovaga request **proxy orqali kelganini** bildiradi.

/// note | Texnik tafsilotlar

Bunday header lar:

* [X-Forwarded-For](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-For)
* [X-Forwarded-Proto](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Proto)
* [X-Forwarded-Host](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Forwarded-Host)

///

**Ilova serveri** qaysi **proxy** işonçli ekanini öz-özidan bila olmaydi. Şuning uçun odatda bu header larga avtomatik işonmaydi.

**Ilova serverini** işonçli **proxy** yuborgan *forwarded* header larni qabul qiladigan qilib sozlang. FastAPI CLI da qaysi IP manzillarga işonişni `--forwarded-allow-ips` opsiyasi bilan körsatasiz.

Masalan, **ilova serveriga faqat işonçli proxy ulana olsa**, `--forwarded-allow-ips="*"` bilan barça kiruvçi IP manzillarga işoniş mumkin. Bu holatda har bir request baribir öşa **proxy** dan keladi.

Şunda ilova özining ommaviy URL manzilini, domenini va client HTTPS işlatganini aniqlay oladi.

Bu, masalan, redirect manzillarini töğri tuziş uçun kerak.

/// tip | Maslahat

Batafsil ma’lumot uçun [Proxy ortida işlaş — forwarded header larni yoqiş](../advanced/behind-a-proxy.md#enable-proxy-forwarded-headers) bölimini öqing.

///

## Xulosa { #recap }

**HTTPS** aksariyat ilovalar uçun **juda muhim**. Dasturçi sifatida qiladigan işingizning katta qismi — **şu tuşunçalar va ular qanday işlaşini anglaş**.

**HTTPS asoslarini** özlaştirgaç, uni boşqariş uçun mos vositalarni birga işlatib, ularni sodda tarzda sozlay olasiz.

Keyingi boblarda **FastAPI** ilovalari uçun **HTTPS** ni sozlaşga doir amaliy misollarni körib çiqamiz. 🔒
