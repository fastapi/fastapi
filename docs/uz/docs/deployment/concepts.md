# Deployment tuşunçalari { #deployments-concepts }

**FastAPI** ilovasini yoki istalgan web API ni joylaştirişda bir neçta masalani hisobga oliş kerak. Ularni tuşunsangiz, **ilovangizga mos deployment usulini** tanlay olasiz.

Asosiy masalalar:

* Xavfsizlik — HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* Replication (işlayotgan process lar soni)
* Xotira
* Işga tuşirişdan oldingi qadamlar

Ularning **deployment** ga qanday ta’sir qilişini körib çiqamiz.

Maqsad — **API clientlariga xavfsiz va uzilişlarsiz xizmat körsatiş**, şu bilan birga server va virtual maşina kabi **hisoblaş resurslaridan** unumli foydalaniş. 🚀

Quyidagi **tuşunçalar** turli muhitlarda, hatto **kelajakda** paydo böladigan platformalarda ham API ni qanday joylaştiriş haqida asosli qaror qabul qilişga yordam beradi.

Ularga tayanib, **öz API laringiz** uçun deployment usullarini **baholay va loyihalay olasiz**.

Keyingi boblarda FastAPI ilovalarini joylaştirişning **amaliy misollarini** körib çiqamiz.

Hozir esa istalgan web API uçun tegişli bölgan **asosiy tuşunçalar** bilan tanişaylik. 💡

## Xavfsizlik — HTTPS { #security-https }

[HTTPS haqidagi oldingi bobda](https.md) API bilan aloqani HTTPS qanday şifrlaşini körib çiqdik.

Odatda HTTPS ni ilova serveridan **taşqarida** işlaydigan **TLS Termination Proxy** boşqaradi.

**HTTPS sertifikatlarini yangilaş** ham kerak. Buni öşa proxy yoki alohida dastur bajarişi mumkin.

### HTTPS uçun vositalar { #example-tools-for-https }

TLS Termination Proxy sifatida quyidagilardan foydalaniladi:

* Traefik
    * Sertifikatlarni avtomatik yangilaydi. ✨
* Caddy
    * Sertifikatlarni avtomatik yangilaydi. ✨
* Nginx
    * Sertifikatlarni yangilaş uçun Certbot kabi alohida vosita bilan.
* HAProxy
    * Sertifikatlarni yangilaş uçun Certbot kabi alohida vosita bilan.
* Nginx kabi Ingress Controller bilan Kubernetes
    * Sertifikatlarni yangilaş uçun cert-manager kabi alohida vosita bilan.
* Bu işni öz xizmati doirasida bajaradigan cloud provider (quyida öqing 👇).

**Bulut xizmati** HTTPS ni ham öz zimmasiga olişi mumkin. Xizmatda ayrim çeklovlar yoki qöşimça tölovlar bölişi mumkin, lekin TLS Termination Proxy ni özingiz sozlaşingiz şart bölmaydi.

Keyingi boblarda aniq misollar bilan tanişamiz.

---

Keyingi masalalar esa API ni bevosita işlatadigan dasturga (masalan, Uvicorn ga) tegişli.

## Dastur va process { #program-and-process }

Quyida **process** atamasi köp uçraydi. Avval uning **dastur** sözidan farqini aniqlab olaylik.

### Dastur nima? { #what-is-a-program }

**Dastur** sözi bir neçta ma’noda işlatiladi:

* Siz yozadigan **kod**, masalan, **Python fayllari**.
* Operatsion tizim **işga tuşira oladigan fayl**, masalan, `python`, `python.exe` yoki `uvicorn`.
* Operatsion tizimda **hozir bajarilayotgan**, CPU va xotiradan foydalanayotgan dastur. Bu **process** deb ham ataladi.

### Process nima? { #what-is-a-process }

**Process** aniqroq atama. U odatda röyxatning oxirgi bandidagi kabi operatsion tizimda hozir bajarilayotgan dastur nusxasini anglatadi:

* Muayyan dasturning operatsion tizimda **işlayotgan nusxasi**.
    * Fayl yoki kod diskda saqlanaveradi. **Process** esa operatsion tizim ayni paytda **bajarayotgan va boşqarayotgan** nusxadir.
* Kod biror iş bajarişi uçun uni **işga tuşiriş** kerak. Şunda dastur **process sifatida işlaydi**.
* Siz yoki operatsion tizim process ni **tugatişi** (“kill” qilişi) mumkin. Şundan keyin u **amal bajarmaydi**.
* Kompyuteringizda oçilgan dasturlar va oynalar ortida process lar işlaydi. Odatda kompyuter yoqilganida **bir vaqtning özida** köp process bajariladi.
* **Bitta dasturning** bir neçta **process** i ham bir vaqtda işlaşi mumkin.

Operatsion tizimingizdagi “task manager”, “system monitor” yoki şunga öxşaş vositani oçsangiz, işlayotgan process larni körasiz.

Masalan, Firefox, Chrome yoki Edge kabi bitta brauzer bir neçta process da işlaydi. Odatda tab lar alohida process larda oçiladi va yana qöşimça process lar bölişi mumkin.

<img class="shadow" src="/img/deployment/concepts/image01.png">

---

**Dastur** va **process** farqini bilgan holda deployment masalalariga qaytamiz.

## Tizim yoqilganda işga tuşiriş { #running-on-startup }

Web API odatda clientlar istalgan vaqtda murojaat qila olişi uçun **doim işlab turişi** kerak. Ayrim ilovalar faqat muayyan şartlarda işlaydi, lekin aksariyat API lar uzluksiz **foydalanişga tayyor** bölişi kutiladi.

### Masofadagi serverda { #in-a-remote-server }

Masofadagi server, bulut serveri yoki virtual maşinani sozlaganingizda, eng oddiy usul — mahalliy kompyuterdagi kabi Uvicorn ni çaqiradigan `fastapi run` yoki şunga öxşaş buyruqni qölda bajariş.

Bu usul **işlab çiqiş vaqtida** qulay va işlaydi.

Lekin serverga ulaniş uzilsa, **işlayotgan process** ham töxtab qolişi mumkin.

Server qayta yoqilsa (masalan, yangilanişdan söng yoki provayder uni boşqa maşinaga köçirganda), buni **sezmay qolişingiz** mumkin. Process ni qölda qayta işga tuşiriş kerakligini bilmasangiz, API işlamay qoladi. 😱

### Avtomatik işga tuşiriş { #run-automatically-on-startup }

Odatda server kompyuteri yoqilganda server dasturi (masalan, Uvicorn) ham **inson aralaşuvisiz** avtomatik işga tuşişini xohlaysiz. Şunda FastAPI ilovangizni işlatadigan process doim mavjud böladi.

### Alohida dastur { #separate-program }

Odatda **alohida dastur** tizim yoqilganida ilovangizni işga tuşiradi. U ma’lumotlar bazasi kabi boşqa zarur xizmatlarni ham işga tuşira oladi.

### Tizim bilan birga işga tuşiradigan vositalar { #example-tools-to-run-at-startup }

Bu vazifani quyidagilar bajara oladi:

* Docker
* Kubernetes
* Docker Compose
* Swarm Mode da Docker
* Systemd
* Supervisor
* Bu işni öz xizmati doirasida bajaradigan cloud provider
* Boşqa vositalar

Keyingi boblarda amaliy misollar beriladi.

## Qayta işga tuşiriş { #restarts }

Ilovani tizim yoqilganda işga tuşirişdan taşqari, nosozlikdan keyin uni **qayta işga tuşirişni** ham rejalaştiring.

### Xatolar uçraydi { #we-make-mistakes }

Biz **xato** qilamiz. Deyarli har qanday dasturda hali aniqlanmagan **nuqsonlar** bölişi mumkin. 🐛

Ularni topganimizda tuzatamiz, imkoniyatlar qöşamiz va ba’zan yangi xatolarga ham yöl qöyamiz. 😅

### Ayrim xatolar bitta request bilan çeklanadi { #small-errors-automatically-handled }

FastAPI bilan web API yozganda, koddagi xatoning ta’siri odatda aynan öşa xatoni yuzaga keltirgan request bilan çeklanadi. 🛡

Client öşa request uçun **500 Internal Server Error** oladi. Ilova esa qolgan request larga xizmat körsatişda davom etadi.

### Butun ilovani töxtatadigan xatolar { #bigger-errors-crashes }

Ba’zan kod **butun ilovani töxtatib**, hatto Uvicorn va Python process ining ham tugaşiga olib kelişi mumkin. 💥

Bitta joydagi xato qolgan ilovani butunlay işdan çiqarmasligi kerak. Heç bölmasa soğlom *path operation* lar **işlaşda davom etişini** xohlaysiz.

### Process töxtab qolganda qayta işga tuşiriş { #restart-after-crash }

Jiddiy xato **process** ni butunlay tugatsa, uni heç bölmaganda bir neça marta **qayta işga tuşiriş** uçun taşqi vosita kerak böladi.

/// tip | Maslahat

Ilova har gal **darhol töxtab qolsa**, uni çeksiz qayta işga tuşirişdan naf yöq. Bunday xato odatda dastur yozişda yoki joylaştirilgan zahoti bilinadi.

Bu yerda **keyinçalik** muayyan holatdagina yuz beradigan va qayta işga tuşiriş yordam beradigan xatolar haqida gap ketyapti.

///

Qayta işga tuşirişni **taşqi vositaga** topşiring. Python va Uvicorn process i tugab bölgandan keyin ilovaning öz kodi uni tiklay olmaydi.

### Avtomatik qayta işga tuşiradigan vositalar { #example-tools-to-restart-automatically }

Köpinça dasturni **tizim yoqilganda işga tuşiradigan** vosita uning **qayta işga tuşişini** ham boşqaradi.

Masalan:

* Docker
* Kubernetes
* Docker Compose
* Swarm Mode da Docker
* Systemd
* Supervisor
* Bu işni öz xizmati doirasida bajaradigan cloud provider
* Boşqa vositalar

## Replication, process lar va xotira { #replication-processes-and-memory }

`fastapi` buyruği Uvicorn ni **bitta process** da işga tuşirganda ham FastAPI ilovasi bir neçta clientga bir vaqtda xizmat körsata oladi.

Lekin köp holatda bir vaqtda bir neçta worker process işlatgan ma’qul.

### Bir neçta process va worker { #multiple-processes-workers }

Client lar soni bitta process imkoniyatidan oşsa (masalan, virtual maşina unça kuçli bölmasa) va CPU da **bir neçta yadro** bölsa, bitta ilovani **bir neçta process** da işlatib, request larni ular orasida taqsimlaş mumkin.

Bir API dasturining yonma-yon işlaydigan **process lari** odatda **worker** deb ataladi.

### Worker process lar va portlar { #worker-processes-and-ports }

[HTTPS haqidagi bobda](https.md) serverda bitta IP manzil va port juftligini bitta process tinglaşini körgan edik.

Worker lar bilan işlaganda ham şu qoida amal qiladi.

Bir neçta **process** bilan işlaş uçun **portni bitta process tinglaydi**, söng aloqani biror usulda worker process larga uzatadi.

### Har bir process uçun xotira { #memory-per-process }

Dastur, masalan, machine learning modelini yoki katta fayl tarkibini özgaruvçiga yuklasa, serverning **tezkor xotirasidan (RAM)** joy egallaydi.

Bir neçta process odatda **xotirasini bölişmaydi**. Har biri öz özgaruvçilari va xotirasiga ega. Kodingiz katta hajmdagi ma’lumot yuklasa, **har bir process** da taxminan şunça RAM sarflanadi.

### Server xotirasi { #server-memory }

Masalan, **1 GB** hajmli machine learning modelini yuklaydigan API bitta process da kamida 1 GB RAM işlatadi. **4 ta worker** ning har biri 1 GB dan olsa, faqat model nusxalari uçun **4 GB RAM** kerak.

Server yoki virtual maşinada bor-yöği 3 GB RAM bölsa, unga 4 GB dan ortiq ma’lumot yuklaşga uriniş muammoga olib keladi. 🚨

### Bir neçta process ga misol { #multiple-processes-an-example }

Misolda **manager process** ikkita **worker process** ni yaratadi va boşqaradi.

Odatda IP manzildagi **portni** manager process tinglaydi va aloqani worker larga uzatadi.

Ilovangiz worker process larda bajariladi. Ular **request** ni qabul qilib, **response** qaytariş uçun hisob-kitob qiladi, özgaruvçilardagi ma’lumotlarni RAM ga yuklaydi.

<img src="/img/deployment/concepts/process-ram.drawio.svg">

Öşa kompyuterda ilovangizdan taşqari **boşqa process lar** ham işlaşi mumkin.

Har bir process ning **CPU sarfi** vaqt ötişi bilan ança **özgaradi**, **RAM sarfi** esa odatda nisbatan **barqaror** qoladi.

API har bir request uçun taxminan bir xil iş bajarsa va client köp bölsa, **CPU sarfi** ham barqaror körinişi mumkin.

### Replication vositalari va usullari { #examples-of-replication-tools-and-strategies }

Bir neçta yondaşuv bor. Keyingi boblarda, masalan, Docker va container lar haqida gapirganda, ularni amalda körib çiqamiz.

Asosiy şart — **ommaviy IP manzildagi portni bitta vosita** boşqarişi va aloqani tegişli **process yoki worker larga uzata olişi**.

Quyidagi usullarni qöllaş mumkin:

* `--workers` bilan **Uvicorn**
    * Bitta Uvicorn **process manager** serverning **IP manzili va portini** tinglaydi va bir neçta **Uvicorn worker process** ni işga tuşiradi.
* **Kubernetes** va boşqa taqsimlangan **container tizimlari**
    * **Kubernetes** qatlamida bir vosita **IP manzil va portni** tinglaydi. Replication uçun **bir neçta container** yaratiladi, har birida **bitta Uvicorn process** işlaydi.
* Bu işni bajaradigan **bulut xizmatlari**
    * Bulut xizmati odatda **nusxalarni özi boşqaradi**. Siz işga tuşadigan **process** yoki **container image** ni körsatasiz. Odatda bitta Uvicorn process beriladi, nusxalarini esa platforma yaratadi.

/// tip | Maslahat

**Container**, Docker yoki Kubernetes hozirça sizga taniş bölmasa, xavotir olmang.

[FastAPI va Docker](docker.md) bobida container image, Docker va Kubernetes haqida batafsil gaplaşamiz.

///

## Işga tuşirişdan oldingi qadamlar { #previous-steps-before-starting }

Ba’zan ilovani **işga tuşirişdan oldin** ma’lum amallarni bajariş kerak.

Masalan, **database migration** ni bajariş kerak bölişi mumkin.

Odatda bunday amallar **bir marta** bajarilişi kerak.

Avval **bitta process** şu **tayyorlov amallarini** bajaradi, undan keyin ilovani işga tuşirasiz.

Ilova keyin **bir neçta worker** da işlasa ham, tayyorlov amalini bitta process bajarganiga işonç hosil qiling. Bir neçta process uni **parallel** bajarsa, iş **takrorlanadi**. Database migration kabi nozik amallarda ular bir-biriga xalaqit berişi mumkin.

Ayrim amallarni takroran bajariş xavfsiz. Bunday holatni boşqariş osonroq.

/// tip | Maslahat

Sozlamalaringizga qarab, ilovani işga tuşirişdan oldin **heç qanday qöşimça qadam kerak bölmasligi** ham mumkin.

Unday bölsa, bu masala haqida qayğurişga hojat yöq. 🤷

///

### Tayyorlov qadamlarini bajariş usullari { #examples-of-previous-steps-strategies }

Usul **tizimni qanday joylaştirişingizga** köp jihatdan boğliq. U dasturlarni işga tuşiriş va qayta boşlaş tartibi bilan birga tanlanadi.

Masalan:

* Kubernetes da ilova container idan oldin işlaydigan **Init Container**.
* Tayyorlov amallarini bajarib, söng ilovani işga tuşiradigan bash script.
    * Script ning özini işga tuşiriş, undagi xatolarni aniqlaş va zarur bölganda uni qayta işga tuşiriş uçun ham vosita kerak.

/// tip | Maslahat

Container bilan amaliy misollarni [FastAPI va Docker](docker.md) bobida körasiz.

///

## Resurslardan foydalaniş { #resource-utilization }

Serverlar — dasturlaringizga **CPU vaqti va RAM** beradigan **resurslar**.

Ulardan qançalik köp foydalaniş kerak? Bir qaraşda “kamroq” deyiş mumkin. Amalda maqsad — **tizimni izdan çiqarmasdan mavjud resurslardan imkon qadar unumli foydalaniş**.

Uçta server uçun haq tölab, har birining RAM va CPU sidan juda kam foydalansangiz, **pul** 💸 va **elektr energiyasi** 🌎 behuda sarflanişi mumkin.

Bunday vaziyatda ikkita server olib, ularning CPU, xotira, disk va tarmoq ötkaziş qobiliyatidan samaraliroq foydalaniş ma’qul bölişi mumkin.

Aksinça, ikkita serverda ham **CPU va RAM 100% band** bölsa, yangi xotira söralganda server diskni xotira sifatida işlatişga majbur bölişi (bu minglab marta sekinroq bölişi mumkin) yoki **töxtab qolişi** mumkin. Process hisoblaşni boşlaş uçun CPU böşaşini kutişi ham mumkin.

Şunda **yana bitta server** qöşib, ayrim process larni unga ötkaziş orqali barçasiga **yetarli RAM va CPU vaqti** ajratgan yaxşi.

API yuklamasi kutilmaganda **oşib ketişi** ham mumkin. Masalan, xizmat ommalaşib ketdi yoki undan boşqa xizmatlar va botlar foydalana boşladi. Bunday holatlar uçun biroz zaxira resurs qoldiriş foydali.

Misol uçun resurs sarfini **50% bilan 90% orasida** tutişni közlaşingiz mumkin. Bu ixtiyoriy oraliq. Muhimi, deployment ni sozlaşda aynan qaysi körsatkiçlarni kuzatişingizni biliş.

`htop` kabi sodda vosita server va har bir process ning CPU hamda RAM sarfini körsatadi. Bir neçta serverga tarqalgan murakkabroq monitoring vositalari ham bor.

## Xulosa { #recap }

Ilovani qanday joylaştirişni tanlaşda quyidagi tuşunçalarni hisobga oling:

* Xavfsizlik — HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* Replication (işlayotgan process lar soni)
* Xotira
* Işga tuşirişdan oldingi qadamlar

Bu tuşunçalarni va ularni amalda qöllaşni bilsangiz, deployment ni sozlaş va takomillaştirişda asosli qaror qabul qila olasiz. 🤓

Keyingi bölimlarda siz qöllay oladigan usullarning aniq misollarini körib çiqamiz. 🚀
