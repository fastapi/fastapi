# FastAPI ni Docker container ida işga tuşiriş { #fastapi-in-containers-docker }

FastAPI ilovasini joylaştirişning keng tarqalgan usullaridan biri — **Linux container image** yaratiş. Odatda bu [**Docker**](https://www.docker.com/) yordamida bajariladi. Tayyor image ni bir neçta usulda joylaştira olasiz.

Linux container larining afzalliklari orasida **xavfsizlik**, **bir xil muhitni qayta yaratiş imkoniyati** va **soddalik** bor.

/// tip | Maslahat

Bu mavzu sizga tanişmi yoki vaqtingiz kammi? Quyidagi [`Dockerfile` misoliga öting 👇](#build-a-docker-image-for-fastapi).

///

<details>
<summary>Dockerfile qanday körinadi? 👀</summary>

```Dockerfile
FROM python:3.14

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY ./app /code/app

CMD ["fastapi", "run", "app/main.py", "--port", "80"]

# If running behind a proxy like Nginx or Traefik add --proxy-headers
# CMD ["fastapi", "run", "app/main.py", "--port", "80", "--proxy-headers"]
```

</details>

## Container nima? { #what-is-a-container }

**Container** (asosan Linux container) ilovani barça dependency va fayllari bilan yiğib, öşa tizimdagi boşqa ilova va qismlardan ajratib işlatadigan **yengil** muhitdir.

Linux container host ning (kompyuter, virtual maşina yoki bulut serverining) Linux kernel idan foydalanadi. Butun operatsion tizimni alohida işlatadigan virtual maşinaga nisbatan u ança yengil.

Şu bois container **kam resurs sarflaydi**. Sarfi process ni bevosita işga tuşirişga yaqin, virtual maşina esa köproq resurs talab qiladi.

Container ning **ajratilgan** process lari (odatda bitta), fayl tizimi va tarmoği bor. Bu deployment, xavfsizlik va ilova yozişni soddalaştiradi.

## Container image nima? { #what-is-a-container-image }

**Container** **container image** asosida işga tuşiriladi.

Container image — fayllar, environment variable lar, standart buyruq yoki dastur jamlangan **statik** töplam. **Statik** degani image ning özi bajarilmaydi. Unda paketlangan fayllar va metadata saqlanadi.

**Container image** şu saqlangan tarkibni, **container** esa odatda uning **işlayotgan nusxasini** bildiradi.

**Image** dan yaratilgan **container** işlayotganda fayllar yoki muhit özgaruvçilarini yaratişi va özgartirişi mumkin. Bu özgarişlar faqat öşa container ga tegişli. Ular dastlabki image ga qayta yozilmaydi.

Container image ni **dastur fayllari**, masalan, `python` va `main.py` bilan qiyoslaş mumkin.

**Container** esa işlayotgan nusxa bölib, **process** ga öxşaydi. Unda **process bajarilib turganda** container işlaydi. Odatda u bitta böladi. Asosiy process tugasa, container ham töxtaydi.

## Tayyor container image lar { #container-images }

Docker — **container image** va **container** larni yaratiş va boşqarişning asosiy vositalaridan biri.

Ommaga oçiq [Docker Hub](https://hub.docker.com/) da köplab vosita, muhit, ma’lumotlar bazasi va ilovalarning **rasmiy image** lari bor.

Masalan, [rasmiy Python image](https://hub.docker.com/_/python) mavjud.

Ma’lumotlar bazalari uçun ham tayyor image lar bor, masalan:

* [PostgreSQL](https://hub.docker.com/_/postgres)
* [MySQL](https://hub.docker.com/_/mysql)
* [MongoDB](https://hub.docker.com/_/mongo)
* [Redis](https://hub.docker.com/_/redis) va boşqalar.

Tayyor image lar turli vositalarni oson **birlaştirişga** yordam beradi. Masalan, yangi ma’lumotlar bazasini sinab köriş uçun **rasmiy image** ni olib, environment variable lar orqali sozlaş yetarli bölişi mumkin.

Container va Docker bilan işlaşni bir marta örgansangiz, şu bilimni boşqa vosita va komponentlarga ham qöllaysiz.

Masalan, ma’lumotlar bazasi, Python ilovasi va React frontend ga xizmat qiladigan web serverni **alohida container larda** işga tuşirib, ularni içki tarmoq orqali ulaysiz.

Docker va Kubernetes kabi container tizimlarida bunday tarmoq imkoniyatlari mavjud.

## Container va process { #containers-and-processes }

**Container image** metadata sida odatda **container** boşlanganda bajariladigan buyruq yoki dastur va uning argumentlari böladi. Ular terminalda beriladigan buyruq va argumentlarga öxşaydi.

**Container** işga tuşganda şu buyruq bajariladi. Istasangiz, öşa safar uçun boşqa buyruqni körsata olasiz.

Container ning **asosiy process** i (buyruq yoki dastur) işlab turgunça container ham işlaydi.

Odatda container da **bitta process** bor. Asosiy process yana subprocess larni yaratsa, bitta container da **bir neçta process** bajariladi.

Işlayotgan container da **kamida bitta process** bölişi şart. Asosiy process töxtasa, container töxtaydi.

## FastAPI uçun Docker image yaratiş { #build-a-docker-image-for-fastapi }

Endi amaliyotga ötamiz! 🚀

**Rasmiy Python image** asosida FastAPI uçun öz **Docker image** imizni **boşidan yiğamiz**.

**Köp holatlarda** aynan şu usul qöl keladi. Masalan:

* **Kubernetes** yoki şunga öxşaş vositadan foydalanganda.
* Ilovani **Raspberry Pi** da işlatganda.
* Image ni siz uçun işga tuşiradigan bulut xizmatidan foydalanganda.

### Loyihaga kerakli paketlar { #package-requirements }

Loyiha `uv` bilan boşqarilsa, bevosita dependency lar `pyproject.toml` içida, aniqlangan paket versiyalari esa `uv.lock` faylida saqlanadi.

Kerakli paketlarni quyidagiça qöşing:

<div class="termy">

```console
$ uv add "fastapi[standard]" pydantic
---> 100%
```

</div>

/// note | Eslatma

Quyidagi Dockerfile container içida `pip` işlatadi. `uv` belgilab qöygan dependency larni `pip` kutadigan `requirements.txt` formatiga çiqaring:

<div class="termy">

```console
$ uv export --format requirements-txt --no-dev --no-emit-project --output-file requirements.txt
```

</div>

Yaratilgan `requirements.txt` container image ni yiğiş uçun nusxadir. Paketlarni `uv add` bilan boşqarişda davom eting va `uv.lock` özgarganda nusxani qayta yarating.

///

### **FastAPI** kodini yoziş { #create-the-fastapi-code }

* `app` katalogini yarating va unga kiring.
* `__init__.py` nomli böş fayl yarating.
* `main.py` faylini yaratib, quyidagi kodni yozing:

```Python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

### Dockerfile { #dockerfile }

Endi loyiha katalogida `Dockerfile` nomli fayl yarating:

```{ .dockerfile .annotate }
# (1)!
FROM python:3.14

# (2)!
WORKDIR /code

# (3)!
COPY ./requirements.txt /code/requirements.txt

# (4)!
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# (5)!
COPY ./app /code/app

# (6)!
CMD ["fastapi", "run", "app/main.py", "--port", "80"]
```

1. Rasmiy Python base image dan boşlang.

2. Joriy iş katalogini `/code` qilib belgilang.

    `requirements.txt` fayli va `app` katalogini şu yerga joylaştiramiz.

3. Paketlar röyxati yozilgan faylni `/code` katalogiga köçiring.

    Hozirça **faqat** talablar faylini köçiring. Qolgan kod keyin köçiriladi.

    Bu fayl **kam özgaradi**. Docker şu qadam uçun **cache** dan foydalana olsa, keyingi qadam ham cache dan foydalanişi mumkin.

4. Röyxatda körsatilgan paketlarni örnating.

    `--no-cache-dir` opsiyasi `pip` ga yuklangan paketlarning mahalliy nusxasini saqlamaslikni bildiradi. Bu nusxa `pip` öşa paketlarni yana örnatganda kerak bölar edi, lekin bizning container da bunga ehtiyoj yöq.

    /// note | Eslatma

    `--no-cache-dir` faqat `pip` ga tegişli. U Docker cache ini boşqarmaydi.

    ///

    `--upgrade` opsiyasi `pip` ga oldin örnatilgan paketlarni ham yangilaşni bildiradi.

    Avvalgi fayl köçiriş qadami **Docker cache** ida bölsa, mavjud holatda bu örnatiş qadami ham **Docker cache** dan olinadi.

    Dastur yozişda image ni har safar qayta yiqqanda **barça paketlarni yuklab örnatiş** örniga cache dan foydalaniş ança **vaqt tejaydi**.

5. `./app` katalogini `/code` içiga köçiring.

    Bu katalogda **eng köp özgaradigan** qism — ilova kodi joylaşgan. Şu qadam va **undan keyingi** qadamlar uçun cache ni qayta işlatiş imkoniyati kamroq.

    Image ni tez yiğiş uçun bu qadamni `Dockerfile` ning **oxirroğiga** qöying.

6. **Buyruq** sifatida Uvicorn dan foydalanadigan `fastapi run` ni belgilang.

    `CMD` satrlar röyxatini oladi. Terminalda böş joy bilan ajratadigan har bir argumentni bu yerda alohida satr qilib yozasiz.

    Buyruq yuqorida `WORKDIR /code` bilan belgilangan **joriy katalog**, ya’ni `/code` içidan bajariladi.

/// tip | Maslahat

Har bir qatorning izohini öqiş uçun koddagi raqamli belgini bosing. 👆

///

/// warning | Ogohlantiriş

`CMD` körsatmasini **har doim exec form** da yozing. Sababi quyida tuşuntirilgan.

///

#### `CMD` uçun exec form { #use-cmd-exec-form }

Docker ning [`CMD`](https://docs.docker.com/reference/dockerfile/#cmd) körsatmasini ikki xil yoziş mumkin:

✅ **Exec form**:

```Dockerfile
# ✅ Do this
CMD ["fastapi", "run", "app/main.py", "--port", "80"]
```

⛔️ **Shell form**:

```Dockerfile
# ⛔️ Don't do this
CMD fastapi run app/main.py --port 80
```

FastAPI töğri yakunlanişi va [lifespan hodisalari](../advanced/lifespan.md) bajarilişi uçun **exec form** ni işlating.

Tafsilotlar [Docker ning shell form va exec form haqidagi hujjatlarida](https://docs.docker.com/reference/dockerfile/#shell-and-exec-form) berilgan.

Farq ayniqsa `docker compose` bilan seziladi. Texnik izoh uçun Docker Compose FAQ dagi [Nega xizmatlarimni qayta yaratiş yoki töxtatiş 10 soniya oladi?](https://docs.docker.com/compose/faq/#why-do-my-services-take-10-seconds-to-recreate-or-stop) savoliga qarang.

#### Katalog tuzilişi { #directory-structure }

Endi loyiha taxminan quyidagi körinişda bölişi kerak:

```
.
├── app
│   ├── __init__.py
│   └── main.py
├── Dockerfile
└── requirements.txt
```

#### TLS Termination Proxy ortida { #behind-a-tls-termination-proxy }

Container Nginx yoki Traefik kabi TLS Termination Proxy (load balancer) ortida işlayotgan bölsa, `--proxy-headers` ni qöşing. Bu FastAPI CLI orqali Uvicorn ga proxy yuboradigan header lardan, masalan, client HTTPS orqali ulanganini biliş uçun, foydalanişni bildiradi.

```Dockerfile
CMD ["fastapi", "run", "app/main.py", "--proxy-headers", "--port", "80"]
```

#### Docker cache { #docker-cache }

`Dockerfile` da avval **faqat dependency lar röyxatini** köçirdik. Buning sababi bor.

```Dockerfile
COPY ./requirements.txt /code/requirements.txt
```

Docker va öxşaş vositalar image ni **qatlamma-qatlam yiğadi**. `Dockerfile` yuqoridan pastga öqiladi. Har bir körsatma yaratgan fayllar avvalgi qatlam ustiga qöşiladi.

Yiğişda **içki cache** ham işlatiladi. Fayl avvalgi yiğişdan beri özgarmagan bölsa, Docker uni yana köçirib yangi qatlam yaratiş örniga **oldingi qatlamni qayta işlatadi**.

Fayl köçirişning özida yutuq katta bölmasligi mumkin. Ammo şu qadam cache dan olinsa, **keyingi qadam** ham cache dan olinişi mumkin. Masalan, dependency larni örnatadigan şu buyruq:

```Dockerfile
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt
```

Paketlar röyxati **tez-tez özgarmaydi**. Faqat şu faylni köçiriş Docker ga bu qadamda **cache dan foydalaniş** imkonini beradi.

Keyin paketlarni yuklab örnatadigan qadam ham **cache dan olinadi**. Asosiy **vaqt aynan şu yerda tejaladi**. ✨ Kutib zerikmaysiz. 😪😆

Dependency larni yuklab örnatiş **daqiqalar** olişi mumkin, **cache** dagi qatlamni oliş esa köpi bilan **soniyalar** oladi.

Ilovaga kiritgan özgarişlaringizni sinaş uçun image ni köp marta yiğasiz. Tejalgan vaqt yiğilib boradi.

Barça kodni `Dockerfile` ning oxirroğida köçiramiz. **Eng köp kod özgaradi** va bu qadamdan keyingi qadamlar deyarli har gal yangidan bajariladi.

```Dockerfile
COPY ./app /code/app
```

### Docker image ni yiğiş { #build-the-docker-image }

Fayllar tayyor. Endi image ni yiğamiz.

* `Dockerfile` va `app` katalogi turgan loyiha katalogiga kiring.
* FastAPI image ni yiğing:

<div class="termy">

```console
$ docker build -t myimage .

---> 100%
```

</div>

/// tip | Maslahat

Oxiridagi `.` belgisiga e’tibor bering. U `./` bilan teng va image yiğişda Docker qaysi katalogni kontekst sifatida olişini bildiradi.

Bizning misolda bu — joriy katalog (`.`).

///

### Docker container ni işga tuşiriş { #start-the-docker-container }

* Öz image ingizdan container işga tuşiring:

<div class="termy">

```console
$ docker run -d --name mycontainer -p 80:80 myimage
```

</div>

## Natijani tekşiriş { #check-it }

Docker host manzilini brauzerda oçing, masalan, [http://192.168.99.100/items/5?q=somequery](http://192.168.99.100/items/5?q=somequery) yoki [http://127.0.0.1/items/5?q=somequery](http://127.0.0.1/items/5?q=somequery). Host IP manzilingiz boşqa bölsa, öşani işlating.

Taxminan şu natijani körasiz:

```JSON
{"item_id": 5, "q": "somequery"}
```

## Interaktiv API hujjatlari { #interactive-api-docs }

[http://192.168.99.100/docs](http://192.168.99.100/docs) yoki [http://127.0.0.1/docs](http://127.0.0.1/docs) manzilini oçing. Kerak bölsa Docker host manzilini qöying.

[Swagger UI](https://github.com/swagger-api/swagger-ui) avtomatik yaratilgan interaktiv API hujjatlarini körsatadi:

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png)

## Hujjatlarning boşqa körinişi { #alternative-api-docs }

[http://192.168.99.100/redoc](http://192.168.99.100/redoc) yoki [http://127.0.0.1/redoc](http://127.0.0.1/redoc) sahifasini ham oçişingiz mumkin. Bunda ham öz Docker host manzilingizdan foydalaning.

Bu yerda avtomatik hujjatlar [ReDoc](https://github.com/Redocly/redoc) yordamida körsatiladi:

![ReDoc](https://fastapi.tiangolo.com/img/index/index-02-redoc-simple.png)

## Bir faylli FastAPI ilovasi uçun Docker image yaratiş { #build-a-docker-image-with-a-single-file-fastapi }

FastAPI ilovasi faqat `main.py` dan iborat bölsa va `./app` katalogi bölmasa, loyiha quyidagiça körinadi:

```
.
├── Dockerfile
├── main.py
└── requirements.txt
```

Bunda `Dockerfile` da faylni köçiriş yölini moslang:

```{ .dockerfile .annotate hl_lines="10  13" }
FROM python:3.14

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# (1)!
COPY ./main.py /code/

# (2)!
CMD ["fastapi", "run", "main.py", "--port", "80"]
```

1. `main.py` ni bevosita `/code` içiga köçiring (`./app` katalogisiz).

2. Bitta `main.py` faylidagi ilovaga xizmat körsatiş uçun `fastapi run` ni işga tuşiring.

`fastapi run` fayl paketning qismi emasligini özi aniqlaydi. Uni kerakli tarzda import qilib, FastAPI ilovasini işga tuşiradi. 😎

## Deployment tuşunçalari { #deployment-concepts }

[Deployment tuşunçalarini](concepts.md) endi container nuqtayi nazaridan körib çiqaylik.

Container lar — ilovani **yiğiş va joylaştirişni** soddalaştiradigan vosita. Ular bu masalalarni hal qiliş uçun muayyan usulni majburlamaydi. **Deployment** ning bir neçta yölini tanlaş mumkin.

**Yaxşi xabar** — har bir usul bilan bu masalalarning barçasini qamrab oliş mumkin. 🎉

Container işlatganda quyidagi **deployment tuşunçalari** qanday qöllanişini eslaylik:

* HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* Replication (işlayotgan process lar soni)
* Xotira
* Işga tuşirişdan oldingi qadamlar

## HTTPS { #https }

FastAPI ilovasining **container image** i va undan yaratilgan **container** bilan işlaganda HTTPS ni odatda **taşqi vosita** boşqaradi.

Masalan, alohida container içida [Traefik](https://traefik.io/) **HTTPS** ni boşqarib, **sertifikatlarni avtomatik olişi** mumkin.

/// tip | Maslahat

Traefik Docker, Kubernetes va boşqa tizimlar bilan integratsiyaga ega. Container lar uçun HTTPS ni u orqali sozlaş qulay.

///

Ilova container içida işlayotganda HTTPS ni bulut provayderining xizmati orqali ham ta’minlaş mumkin.

## Tizim bilan birga va nosozlikdan keyin işga tuşiriş { #running-on-startup-and-restarts }

Odatda container ni **işga tuşiriş va uning işlaşini boşqariş** alohida vosita zimmasida.

Bu **Docker**, **Docker Compose**, **Kubernetes** yoki **bulut xizmati** bölişi mumkin.

Bunday vositalarda tizim yoqilganda container ni işga tuşiradigan va nosozlikdan keyin qayta işga tuşiradigan sodda sozlama bor. Masalan, Docker da `--restart` opsiyasi.

Containersiz ilova uçun avtomatik boşlaş va qayta işga tuşirişni sozlaş murakkab bölişi mumkin. **Container vositalari** da odatda bu imkoniyat tayyor. ✨

## Replication va process lar soni { #replication-number-of-processes }

Bir neçta maşinadan iborat <dfn title="Bir-biriga ulangan va birgalikda işlaş uçun sozlangan maşinalar guruhi">cluster</dfn> ni **Kubernetes**, Docker Swarm Mode, Nomad yoki boşqa taqsimlangan tizim boşqarsa, odatda **replication ni cluster darajasida** boşqargan ma’qul. Har bir container içida alohida **process manager** (masalan, köp worker li Uvicorn) kerak bölmaydi.

Kubernetes kabi tizimlar **container nusxalarini** yaratadi va kiruvçi request lar uçun **load balancing** ni ta’minlaydi. Bular **cluster darajasida** bajariladi.

Bunda [yuqorida körsatilgandek](#dockerfile) **Docker image ni boşidan yiğing**, dependency larni örnating va har bir container da **bitta Uvicorn process** ni işga tuşiring.

### Load balancer { #load-balancer }

Odatda **asosiy portni bitta vosita tinglaydi**. Bu HTTPS bilan işlaydigan **TLS Termination Proxy** container i yoki öxşaş vosita bölişi mumkin.

U kiruvçi request lar **yukini** worker larga imkon qadar **teng taqsimlaydi**. Şu sababli uni **load balancer** deyişadi.

/// tip | Maslahat

HTTPS uçun işlatilgan **TLS Termination Proxy** ayni paytda **load balancer** vazifasini ham bajarişi mumkin.

///

Container larni yaratuvçi va boşqaruvçi tizimda odatda **tarmoq trafigini** (masalan, HTTP request) **load balancer** dan ilova container lariga yetkazadigan vositalar ham bor. Şu load balancer **TLS Termination Proxy** ham bölişi mumkin.

### Bitta load balancer va bir neçta worker container { #one-load-balancer-multiple-worker-containers }

**Kubernetes** yoki şunga öxşaş tizimning içki tarmoği asosiy **portni** tinglayotgan **bitta load balancer** dan request larni ilovani işlatadigan **bir neçta container** ga yetkazadi.

Har bir container da odatda **bitta process**, masalan, FastAPI ni bajarayotgan Uvicorn işlaydi. **Container lar bir xil** ilovani bajaradi, lekin har birining öz process i va xotirasi bor. Şu tariqa **turli CPU yadrolarida**, hatto **turli maşinalarda parallel** işlaş mumkin.

**Load balancer** request larni **navbat bilan taqsimlaydi**. Har bir request ni ilova **nusxalaridan biri** qayta işlaydi.

Öşa load balancer cluster dagi boşqa ilovalar uçun kelgan request larni ham, masalan, domen yoki URL path prefiksiga qarab, tegişli ilovaning container lariga yönaltira oladi.

### Har bir container da bitta process { #one-process-per-container }

Replication cluster darajasida bajarilsa, odatda **har bir container da bitta Uvicorn process** yetarli.

Bunda container içida `--workers` bilan bir neçta worker işga tuşirmaysiz. Har bir container da **bitta Uvicorn process** böladi, container lar soni esa bir neçta bölişi mumkin.

Container içida yana process manager qöşiş, cluster allaqaçon bajarayotgan işni takrorlab, tizimni **ortiqça murakkablaştiradi**.

### Bitta container da bir neçta process kerak böladigan holatlar { #containers-with-multiple-processes-and-special-cases }

Ayrim **alohida holatlarda** bir **container** içida bir neçta **Uvicorn worker process** işlatiş qulay.

Kerakli worker sonini `--workers` opsiyasi orqali belgilang:

```{ .dockerfile .annotate }
FROM python:3.14

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY ./app /code/app

# (1)!
CMD ["fastapi", "run", "app/main.py", "--port", "80", "--workers", "4"]
```

1. Bu misolda `--workers` orqali worker lar sonini 4 ta qilib belgiladik.

Quyidagi vaziyatlarda bu usul mos kelişi mumkin:

#### Sodda ilova { #a-simple-app }

Ilova **bitta serverda** işlaydigan darajada **sodda** bölsa va cluster kerak bölmasa, container içida process manager işlatişingiz mumkin.

#### Docker Compose { #docker-compose }

**Docker Compose** orqali **bitta serverga** joylaştirganda umumiy tarmoq va **load balancing** ni saqlagan holda container nusxalarini boşqariş unçalik oson bölmasligi mumkin.

Bunda **bitta container** işga tuşirib, içidagi **process manager** ga **bir neçta worker process** ni işga tuşirişni topşirişingiz mumkin.

---

Bu usullar **qat’iy qoida emas**. **Öz vazifangizni baholab**, quyidagi masalalarni tizimingizda qanday hal qilişingizga qarab tanlang:

* Xavfsizlik — HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* Replication (işlayotgan process lar soni)
* Xotira
* Işga tuşirişdan oldingi qadamlar

## Xotira { #memory }

**Har bir container da bitta process** işlaganda har bir nusxaning xotira sarfi odatda aniqroq, barqarorroq va çegaralangan böladi.

**Kubernetes** kabi tizim sozlamalarida kerakli xotira va limitlarni körsatişingiz mumkin. Şunda tizim har bir container ehtiyojini va cluster maşinalaridagi mavjud RAM ni hisobga olib, **nusxalarni mos maşinalarga** joylaştiradi.

**Sodda** ilovada bu odatda **muammo tuğdirmaydi**, qat’iy limit ham şart bölmasligi mumkin. **Machine learning** modellari kabi **köp xotira** kerak bölsa, haqiqiy sarfni ölçang. Har bir maşinada **container sonini** moslang va zarur bölsa cluster ga maşina qöşing.

Bitta container da **bir neçta process** işlasangiz, ularning umumiy sarfi **mavjud xotiradan oşmasligini** tekşiring.

## Container ni işga tuşirişdan oldingi qadamlar { #previous-steps-before-starting-and-containers }

Docker yoki Kubernetes kabi container vositalarida ikki asosiy yondaşuv bor.

### Bir neçta container { #multiple-containers }

Har biri **bir process** bajaradigan **bir neçta container** bölsa (masalan, Kubernetes cluster ida), **tayyorlov işlarini** worker nusxalaridan **oldin**, yagona process li **alohida container da** bajariş mumkin.

/// note | Eslatma

Kubernetes da bu odatda [Init Container](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/) böladi.

///

Tayyorlov amali **bir neçta nusxada parallel** bajarilsa ham muammo bölmasa, uni har container da asosiy process dan oldin bajarsa ham böladi. Masalan, baza tayyormi deb tekşiriş mumkin. Database migration esa boşqa holat.

### Bitta container { #single-container }

**Bitta container** bir yoki bir neçta **worker process** ni işga tuşirsa, tayyorlov qadamlarini öşa container içida ilova process ini işga tuşirişdan oldin bir marta bajarsa böladi.

### Docker base image { #base-docker-image }

Ilgari FastAPI ning [tiangolo/uvicorn-gunicorn-fastapi](https://github.com/tiangolo/uvicorn-gunicorn-fastapi-docker) nomli rasmiy Docker image i bor edi. Hozir u eskirgan deb belgilangan. ⛔️

Odatda şu base image dan yoki şunga öxşaş image lardan foydalaniş **tavsiya etilmaydi**.

**Kubernetes** kabi tizimda **replication** bir neçta **container** orqali cluster darajasida bajarilsa, [FastAPI uçun Docker image yaratiş](#build-a-docker-image-for-fastapi) bölimidagidek **öz image ingizni yiğganingiz** ma’qul.

Bir neçta worker kerak bölsa, `--workers` opsiyasining özi yetarli.

/// note | Texnik tafsilotlar

Öşa Docker image yaratilgan vaqtda Uvicorn worker larni boşqariş va töxtaganlarini qayta işga tuşirişni bilmas edi. Buning uçun Gunicorn ni ham qöşiş kerak bölar, tizim ança murakkablaşar edi.

Hozir Uvicorn va `fastapi` buyruği `--workers` ni qöllaydi. Öz image ingizni yiğiş deyarli öşança kod talab qiladi, şuning uçun eski base image ga ehtiyoj qolmagan. 😅

///

## Container image ni joylaştiriş { #deploy-the-container-image }

Tayyor Docker image ni turli usulda joylaştira olasiz.

Masalan:

* Bitta serverda **Docker Compose** bilan
* **Kubernetes** cluster ida
* Docker Swarm Mode cluster ida
* Nomad kabi boşqa vosita bilan
* Image ingizni qabul qilib, uni joylaştiradigan bulut xizmatida

## `uv` bilan Docker image yaratiş { #docker-image-with-uv }

Loyihani örnatiş va boşqarişda [uv](https://github.com/astral-sh/uv) işlatsangiz, uning [Docker bilan işlaş qöllanmasidan](https://docs.astral.sh/uv/guides/integration/docker/) foydalana olasiz.

## Xulosa { #recap }

**Docker** va **Kubernetes** kabi container tizimlari **deployment masalalarini** hal qilişni soddalaştiradi:

* HTTPS
* Tizim yoqilganda işga tuşiriş
* Qayta işga tuşiriş
* Replication (işlayotgan process lar soni)
* Xotira
* Işga tuşirişdan oldingi qadamlar

Odatda maxsus FastAPI base image kerak emas. Rasmiy Python Docker image asosida **öz container image ingizni yiğing**.

`Dockerfile` dagi qadamlar **tartibini** va **Docker cache** ni hisobga olsangiz, **yiğiş vaqtini qisqartirasiz**. Bu dastur yozişda kutib ötiradigan vaqtingizni kamaytiradi. 😎
