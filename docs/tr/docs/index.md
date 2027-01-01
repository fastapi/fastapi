---
include_yaml:
  sponsors: data/sponsors.yml
---

# FastAPI { #fastapi }

<style>
.md-content .md-typeset h1 { display: none; }
</style>

<p align="center">
  <a href="https://fastapi.tiangolo.com/tr"><img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" alt="FastAPI"></a>
</p>
<p align="center">
    <em>FastAPI: yüksek performanslı, öğrenmesi kolay, kod yazması hızlı, production'a hazır bir framework</em>
</p>
<p align="center">
<a href="https://github.com/fastapi/fastapi/actions?query=workflow%3ATest+event%3Apush+branch%3Amaster">
    <img src="https://github.com/fastapi/fastapi/actions/workflows/test.yml/badge.svg?event=push&branch=master" alt="Test">
</a>
<a href="https://artifact-viewer.fastapicloud.dev/latest/fastapi/fastapi/test.yml/coverage-html/">
    <img src="https://img.shields.io/badge/dynamic/json?url=https://artifact-viewer.fastapicloud.dev/latest/fastapi/fastapi/test.yml/coverage-summary/summary.json&amp;query=$.coverage&amp;label=coverage&amp;suffix=%25&amp;color=%2334D058" alt="Test kapsamı">
</a>
<a href="https://pypi.org/project/fastapi">
    <img src="https://img.shields.io/pypi/v/fastapi?color=%2334D058&label=pypi%20package" alt="Paket sürümü">
</a>
<a href="https://pypi.org/project/fastapi">
    <img src="https://img.shields.io/pypi/pyversions/fastapi.svg?color=%2334D058" alt="Desteklenen Python sürümleri">
</a>
</p>

---

**Dokümantasyon**: [https://fastapi.tiangolo.com/tr](https://fastapi.tiangolo.com/tr)

**Kaynak Kodu**: [https://github.com/fastapi/fastapi](https://github.com/fastapi/fastapi)

---

FastAPI, standart Python tip ipuçlarına dayanan, Python ile API geliştirmek için kullanılan modern ve hızlı (yüksek performanslı) bir web framework'üdür.

<!-- agent-banner -->

Öne çıkan özellikleri:

* **Hızlı**: **NodeJS** ve **Go** ile aynı seviyede, çok yüksek performans (Starlette ve Pydantic sayesinde). [Mevcut en hızlı Python framework'lerinden biri](#performance).
* **Hızlı geliştirme**: Özellik geliştirme hızını yaklaşık %200 ile %300 arasında artırır. *
* **Daha az hata**: İnsan (geliştirici) kaynaklı hataları yaklaşık %40 azaltır. *
* **Sezgisel**: Harika editör desteği. Her yerde <dfn title="otomatik tamamlama, autocompletion, IntelliSense olarak da bilinir">kod tamamlama</dfn>. Hata ayıklamaya daha az zaman ayırın.
* **Kolay**: Kullanımı ve öğrenmesi kolay olacak şekilde tasarlanmıştır. Dokümantasyon okumaya daha az zaman ayırın.
* **Kısa**: Kod tekrarını en aza indirir. Her parametre tanımıyla birden fazla özellik elde edin. Daha az hata yapın.
* **Sağlam**: Otomatik, etkileşimli dokümantasyonla birlikte production'a hazır kod elde edin.
* **Standartlara dayalı**: API'ler için açık standartlar olan [OpenAPI](https://github.com/OAI/OpenAPI-Specification) (eski adıyla Swagger) ve [JSON Schema](https://json-schema.org/) üzerine kuruludur ve bunlarla tamamen uyumludur.

<small>* Production uygulamaları geliştiren bir kurum içi geliştirme ekibinin yaptığı testlere dayalı tahminlerdir.</small>

## Sponsorlar { #sponsors }

<!-- sponsors -->

### Ana Sponsor { #keystone-sponsor }

<div class="fastapi-sponsors fastapi-sponsors--keystone">
{% for sponsor in sponsors.keystone -%}
<a class="fastapi-sponsors__card fastapi-sponsors__card--keystone" href="{{ sponsor.url }}" title="{{ sponsor.title }}"><img class="fastapi-sponsors__banner" src="{{ sponsor.img }}" alt="{{ sponsor.title }}"></a>
{% endfor -%}
</div>

### Altın Sponsorlar { #gold-sponsors }

<div class="fastapi-sponsors fastapi-sponsors--gold">
{% for sponsor in sponsors.gold -%}
<a class="fastapi-sponsors__card fastapi-sponsors__card--gold" href="{{ sponsor.url }}" rel="sponsored" title="{{ sponsor.title }}"><img class="fastapi-sponsors__banner" src="{{ sponsor.img }}" alt="{{ sponsor.title }}" loading="lazy"></a>
{% endfor -%}
</div>

### Gümüş Sponsorlar { #silver-sponsors }

<div class="fastapi-sponsors fastapi-sponsors--silver">
{% for sponsor in sponsors.silver -%}
<a class="fastapi-sponsors__card fastapi-sponsors__card--silver" href="{{ sponsor.url }}" rel="sponsored" title="{{ sponsor.title }}"><img class="fastapi-sponsors__banner" src="{{ sponsor.img }}" alt="{{ sponsor.title }}" loading="lazy"></a>
{% endfor %}
</div>

<!-- /sponsors -->

[Diğer sponsorlar](https://fastapi.tiangolo.com/tr/fastapi-people/#sponsors)

## Görüşler { #opinions }

<!-- only-mkdocs -->
<div class="fastapi-opinions" data-fastapi-opinions>
  <div class="fastapi-opinions__tabs" role="tablist" aria-label="FastAPI kullanan şirketler">
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-microsoft" aria-controls="fo-panel-microsoft" aria-selected="true" tabindex="0">
      <span class="fastapi-opinions__mark"><img src="/img/logos/microsoft.svg" alt="Microsoft" loading="lazy"></span>
    </button>
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-uber" aria-controls="fo-panel-uber" aria-selected="false" tabindex="-1">
      <span class="fastapi-opinions__mark"><img src="/img/logos/uber.svg" alt="Uber" loading="lazy"></span>
    </button>
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-netflix" aria-controls="fo-panel-netflix" aria-selected="false" tabindex="-1">
      <span class="fastapi-opinions__mark"><img src="/img/logos/netflix.svg" alt="Netflix" loading="lazy"></span>
    </button>
    <button class="fastapi-opinions__tab" role="tab" type="button" id="fo-tab-cisco" aria-controls="fo-panel-cisco" aria-selected="false" tabindex="-1">
      <span class="fastapi-opinions__mark"><img src="/img/logos/cisco.svg" alt="Cisco" loading="lazy"></span>
    </button>
  </div>

  <div class="fastapi-opinions__panel" id="fo-panel-microsoft" role="tabpanel" aria-labelledby="fo-tab-microsoft" tabindex="0">
    <blockquote class="fastapi-opinions__quote">"Bu aralar <strong>FastAPI</strong>'ı çok kullanıyorum. Hatta <strong>Microsoft'taki</strong> ekibimin tüm <strong>ML servislerinde</strong> kullanmayı planlıyorum. Bunların bazıları ana <strong>Windows</strong> ürününe ve bazı <strong>Office</strong> ürünlerine entegre ediliyor."</blockquote>
    <div class="fastapi-opinions__attr">— Kabir Khan, <strong>Microsoft</strong> <a href="https://github.com/fastapi/fastapi/pull/26">(kaynak)</a></div>
  </div>
  <div class="fastapi-opinions__panel" id="fo-panel-uber" role="tabpanel" aria-labelledby="fo-tab-uber" tabindex="0" hidden>
    <blockquote class="fastapi-opinions__quote">"<strong>Tahminler</strong> elde etmek için sorgulanabilen bir <strong>REST</strong> sunucusu oluşturmak üzere <strong>FastAPI</strong> kütüphanesini kullanmaya başladık." <em>[Ludwig için]</em></blockquote>
    <div class="fastapi-opinions__attr">— Piero Molino, Yaroslav Dudin, Sai Sumanth Miryala, <strong>Uber</strong> <a href="https://www.uber.com/us/en/blog/ludwig-v0-2/">(kaynak)</a></div>
  </div>
  <div class="fastapi-opinions__panel" id="fo-panel-netflix" role="tabpanel" aria-labelledby="fo-tab-netflix" tabindex="0" hidden>
    <blockquote class="fastapi-opinions__quote">"<strong>Netflix</strong> olarak, <strong>kriz yönetimi</strong> orkestrasyon framework'ümüz <strong>Dispatch</strong>'i açık kaynak olarak yayınladığımızı duyurmaktan mutluluk duyuyoruz!" <em>[FastAPI ile geliştirildi]</em></blockquote>
    <div class="fastapi-opinions__attr">— Kevin Glisson, Marc Vilanova, Forest Monsen, <strong>Netflix</strong> <a href="https://netflixtechblog.com/introducing-dispatch-da4b8a2a8072">(kaynak)</a></div>
  </div>
  <div class="fastapi-opinions__panel" id="fo-panel-cisco" role="tabpanel" aria-labelledby="fo-tab-cisco" tabindex="0" hidden>
    <blockquote class="fastapi-opinions__quote">"Production'da kullanılacak bir Python API'si geliştirmek isteyen herkese <strong>FastAPI</strong>'ı kesinlikle öneririm. <strong>Çok iyi tasarlanmış</strong>, <strong>kullanımı kolay</strong> ve <strong>yüksek düzeyde ölçeklenebilir</strong> — API öncelikli geliştirme stratejimizin <strong>temel bir bileşeni</strong> haline geldi."</blockquote>
    <div class="fastapi-opinions__attr">— Deon Pillsbury, <strong>Cisco</strong> <a href="https://www.linkedin.com/posts/deonpillsbury_cisco-cx-python-activity-6963242628536487936-trAp/">(kaynak)</a></div>
  </div>
</div>
<!-- /only-mkdocs -->

<div class="only-github" markdown="1">

"_[...] Bu aralar **FastAPI**'ı çok kullanıyorum. [...] Hatta **Microsoft'taki** ekibimin tüm **ML servislerinde** kullanmayı planlıyorum. Bunların bazıları ana **Windows** ürününe ve bazı **Office** ürünlerine entegre ediliyor._"

<div style="text-align: right; margin-right: 10%;">Kabir Khan - <strong>Microsoft</strong> <a href="https://github.com/fastapi/fastapi/pull/26"><small>(kaynak)</small></a></div>

---

"_**Tahminler** elde etmek için sorgulanabilen bir **REST** sunucusu oluşturmak üzere **FastAPI** kütüphanesini kullanmaya başladık. [Ludwig için]_"

<div style="text-align: right; margin-right: 10%;">Piero Molino, Yaroslav Dudin ve Sai Sumanth Miryala - <strong>Uber</strong> <a href="https://www.uber.com/us/en/blog/ludwig-v0-2/"><small>(kaynak)</small></a></div>

---

"_**Netflix** olarak, **kriz yönetimi** orkestrasyon framework'ümüz **Dispatch**'i açık kaynak olarak yayınladığımızı duyurmaktan mutluluk duyuyoruz! [**FastAPI** ile geliştirildi]_"

<div style="text-align: right; margin-right: 10%;">Kevin Glisson, Marc Vilanova, Forest Monsen - <strong>Netflix</strong> <a href="https://netflixtechblog.com/introducing-dispatch-da4b8a2a8072"><small>(kaynak)</small></a></div>

---

"_Production'da kullanılacak bir Python API'si geliştirmek isteyen herkese **FastAPI**'ı kesinlikle öneririm. **Çok iyi tasarlanmış**, **kullanımı kolay** ve **yüksek düzeyde ölçeklenebilir**. API öncelikli geliştirme stratejimizin **temel bir bileşeni** haline geldi ve Virtual TAC Engineer gibi pek çok otomasyon ve servisimizin temelini oluşturuyor._"

<div style="text-align: right; margin-right: 10%;">Deon Pillsbury - <strong>Cisco</strong> <a href="https://www.linkedin.com/posts/deonpillsbury_cisco-cx-python-activity-6963242628536487936-trAp/"><small>(kaynak)</small></a></div>

---

</div>

## FastAPI mini belgeseli { #fastapi-mini-documentary }

2025'in sonunda yayınlanan [FastAPI mini belgeselini](https://www.youtube.com/watch?v=mpR8ngthqiE) çevrimiçi izleyebilirsiniz:

<a class="fastapi-feature-banner" href="https://www.youtube.com/watch?v=mpR8ngthqiE"><img src="https://fastapi.tiangolo.com/img/fastapi-documentary.jpg" alt="FastAPI Mini Belgeseli"></a>

## **Typer**, CLI'ların FastAPI'ı { #typer-the-fastapi-of-clis }

<a href="https://typer.tiangolo.com"><img src="https://typer.tiangolo.com/img/logo-margin/logo-margin-vector.svg" style="width: 20%;"></a>

Bir web API'si yerine terminalde kullanılacak bir <abbr title="Command Line Interface - Komut Satırı Arayüzü">CLI</abbr> uygulaması geliştiriyorsanız [**Typer**](https://typer.tiangolo.com/)'a göz atın.

**Typer**, FastAPI'ın küçük kardeşidir. **CLI'ların FastAPI'ı** olmayı hedefler. ⌨️ 🚀

## Gereksinimler { #requirements }

FastAPI, devlerin omuzlarında yükselir:

* Web tarafı için [Starlette](https://starlette.dev/).
* Veri tarafı için [Pydantic](https://pydantic.dev/docs/).

## Kurulum { #installation }

Önce [`uv`'yi yükleyin](https://docs.astral.sh/uv/getting-started/installation/), ardından projenize FastAPI'ı ekleyin:

<div class="termy">

```console
$ uv add "fastapi[standard]"

---> 100%
```

</div>

**Not**: Tüm terminallerde çalışması için `"fastapi[standard]"` ifadesini tırnak içine aldığınızdan emin olun.

`pip` kullanmayı tercih ediyorsanız `fastapi[standard]` paketini bir sanal ortam içinde yükleyin. Alternatif adımlar için [kurulum rehberine](tutorial/#install-fastapi) bakın.

## Örnek { #example }

### Oluşturalım { #create-it }

Aşağıdaki içeriğe sahip bir `main.py` dosyası oluşturun:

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

<details markdown="1">
<summary>Ya da <code>async def</code> kullanın...</summary>

Kodunuzda `async` / `await` kullanıyorsanız `async def` kullanın:

```Python hl_lines="7  12"
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

**Not**:

Bunlara aşina değilseniz [dokümantasyondaki `async` ve `await` sayfasının](https://fastapi.tiangolo.com/tr/async/#in-a-hurry) _"Aceleniz mi var?"_ bölümüne göz atın.

</details>

### Çalıştıralım { #run-it }

Sunucuyu şu komutla çalıştırın:

<div class="termy">

```console
$ uv run fastapi dev

 ╭────────── FastAPI CLI - Development mode ───────────╮
 │                                                     │
 │  Serving at: http://127.0.0.1:8000                  │
 │                                                     │
 │  API docs: http://127.0.0.1:8000/docs               │
 │                                                     │
 │  Running in development mode, for production use:   │
 │                                                     │
 │  fastapi run                                        │
 │                                                     │
 ╰─────────────────────────────────────────────────────╯

INFO:     Will watch for changes in these directories: ['/home/user/code/awesomeapp']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [2248755] using WatchFiles
INFO:     Started server process [2248757]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

</div>

<details markdown="1">
<summary><code>fastapi dev</code> komutu hakkında...</summary>

`fastapi dev` komutu, `main.py` dosyanızı otomatik olarak okur, içindeki **FastAPI** uygulamasını algılar ve [Uvicorn](https://uvicorn.dev) kullanarak bir sunucu başlatır.

Varsayılan olarak `fastapi dev`, yerel geliştirme için otomatik yeniden yükleme etkin olacak şekilde başlar.

Daha fazla bilgi için [FastAPI CLI dokümantasyonuna](https://fastapi.tiangolo.com/tr/fastapi-cli/) bakabilirsiniz.

</details>

### Kontrol edelim { #check-it }

Tarayıcınızda [http://127.0.0.1:8000/items/5?q=somequery](http://127.0.0.1:8000/items/5?q=somequery) adresini açın.

Şu JSON response'unu göreceksiniz:

```JSON
{"item_id": 5, "q": "somequery"}
```

Şimdiden şu özelliklere sahip bir API oluşturdunuz:

* `/` ve `/items/{item_id}` _path'lerinde_ HTTP request'leri alır.
* Her iki _path_ de `GET` <em>işlemlerini</em> (HTTP _metotları_ olarak da bilinir) kabul eder.
* `/items/{item_id}` _path'inde_, `int` tipinde olması gereken `item_id` adlı bir _path parametresi_ bulunur.
* `/items/{item_id}` _path'inde_, `str` tipinde, isteğe bağlı bir `q` _query parametresi_ bulunur.

### Etkileşimli API dokümantasyonu { #interactive-api-docs }

Şimdi [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) adresine gidin.

Otomatik oluşturulan etkileşimli API dokümantasyonunu göreceksiniz ([Swagger UI](https://github.com/swagger-api/swagger-ui) tarafından sağlanır):

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png)

### Alternatif API dokümantasyonu { #alternative-api-docs }

Şimdi de [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) adresine gidin.

Otomatik oluşturulan alternatif dokümantasyonu göreceksiniz ([ReDoc](https://github.com/Redocly/redoc) tarafından sağlanır):

![ReDoc](https://fastapi.tiangolo.com/img/index/index-02-redoc-simple.png)

## Örneği geliştirelim { #example-upgrade }

Şimdi `main.py` dosyasını, bir `PUT` request'inden body alacak şekilde değiştirelim.

Pydantic sayesinde body'yi standart Python tipleriyle tanımlayın.

```Python hl_lines="2  7-10 23-25"
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}
```

`fastapi dev` sunucusu otomatik olarak yeniden yüklenmelidir.

### Etkileşimli API dokümantasyonundaki güncellemeler { #interactive-api-docs-upgrade }

Şimdi [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) adresine gidin.

* Etkileşimli API dokümantasyonu, yeni body'yi de içerecek şekilde otomatik olarak güncellenecektir:

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-03-swagger-02.png)

* "Try it out" düğmesine tıklayın. Bu düğme, parametreleri doldurup API ile doğrudan etkileşim kurmanızı sağlar:

![Swagger UI ile etkileşim](https://fastapi.tiangolo.com/img/index/index-04-swagger-03.png)

* Ardından "Execute" düğmesine tıklayın. Kullanıcı arayüzü API'nizle iletişim kuracak, parametreleri gönderecek, sonuçları alıp ekranda gösterecektir:

![Swagger UI ile etkileşim](https://fastapi.tiangolo.com/img/index/index-05-swagger-04.png)

### Alternatif API dokümantasyonundaki güncellemeler { #alternative-api-docs-upgrade }

Şimdi de [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) adresine gidin.

* Alternatif dokümantasyon da yeni query parametresini ve body'yi gösterecektir:

![ReDoc](https://fastapi.tiangolo.com/img/index/index-06-redoc-02.png)

### Özet { #recap }

Kısacası, parametrelerin, body'nin vb. tiplerini fonksiyon parametreleri olarak **bir kez** tanımlarsınız.

Bunu standart, modern Python tipleriyle yaparsınız.

Yeni bir sözdizimi, belirli bir kütüphanenin metotları veya sınıfları gibi şeyler öğrenmeniz gerekmez.

Sadece standart **Python**.

Örneğin, bir `int` için:

```Python
item_id: int
```

Ya da daha karmaşık bir `Item` modeli için:

```Python
item: Item
```

...bu tek tanımla şunları elde edersiniz:

* Editör desteği:
    * Kod tamamlama.
    * Tip denetimleri.
* Veri doğrulama:
    * Geçersiz veriler için otomatik ve anlaşılır hata mesajları.
    * Çok katmanlı, iç içe JSON nesneleri için bile doğrulama.
* Girdi verilerinin <dfn title="serileştirme, ayrıştırma, marshalling olarak da bilinir">dönüştürülmesi</dfn>: Ağdan gelen verilerin Python verilerine ve tiplerine dönüştürülmesi. Veriler şu kaynaklardan okunabilir:
    * JSON.
    * Path parametreleri.
    * Query parametreleri.
    * Cookie'ler.
    * Header'lar.
    * Formlar.
    * Dosyalar.
* Çıktı verilerinin <dfn title="serileştirme, ayrıştırma, marshalling olarak da bilinir">dönüştürülmesi</dfn>: Python verilerinin ve tiplerinin ağ üzerinden gönderilecek verilere (JSON olarak) dönüştürülmesi:
    * Python tipleri (`str`, `int`, `float`, `bool`, `list` vb.).
    * `datetime` nesneleri.
    * `UUID` nesneleri.
    * Veritabanı modelleri.
    * ...ve çok daha fazlası.
* İki alternatif kullanıcı arayüzüyle otomatik, etkileşimli API dokümantasyonu:
    * Swagger UI.
    * ReDoc.

---

Önceki kod örneğine dönersek, **FastAPI** şunları yapar:

* `GET` ve `PUT` request'leri için path'te bir `item_id` bulunduğunu doğrular.
* `GET` ve `PUT` request'leri için `item_id` değerinin `int` tipinde olduğunu doğrular.
    * Değilse istemci, faydalı ve anlaşılır bir hata mesajı görür.
* `GET` request'lerinde, `q` adlı isteğe bağlı bir query parametresi olup olmadığını kontrol eder (`http://127.0.0.1:8000/items/foo?q=somequery` örneğindeki gibi).
    * `q` parametresi `= None` ile tanımlandığından isteğe bağlıdır.
    * `None` olmasaydı zorunlu olurdu (`PUT` durumundaki body gibi).
* `/items/{item_id}` adresine gelen `PUT` request'lerinde body'yi JSON olarak okur:
    * `str` tipinde olması gereken zorunlu `name` alanının bulunduğunu kontrol eder.
    * `float` tipinde olması gereken zorunlu `price` alanının bulunduğunu kontrol eder.
    * İsteğe bağlı `is_offer` alanı varsa `bool` tipinde olduğunu kontrol eder.
    * Tüm bunlar, çok katmanlı, iç içe JSON nesneleri için de çalışır.
* JSON'a ve JSON'dan otomatik dönüşüm yapar.
* Her şeyi OpenAPI ile belgeler. Bu belgeler şunlar tarafından kullanılabilir:
    * Etkileşimli dokümantasyon sistemleri.
    * Birçok dil için otomatik istemci kodu üretme sistemleri.
* Doğrudan iki etkileşimli dokümantasyon web arayüzü sunar.

---

Henüz yalnızca yüzeysel bir bakış attık ama artık sistemin nasıl çalıştığına dair bir fikriniz var.

Şu satırı değiştirmeyi deneyin:

```Python
    return {"item_name": item.name, "item_id": item_id}
```

...şu kısmı:

```Python
        ... "item_name": item.name ...
```

...şöyle değiştirin:

```Python
        ... "item_price": item.price ...
```

...ve editörünüzün alanları nasıl otomatik tamamladığını ve tiplerini nasıl bildiğini görün:

![editör desteği](https://fastapi.tiangolo.com/img/vscode-completion.png)

Daha fazla özellik içeren kapsamlı bir örnek için <a href="https://fastapi.tiangolo.com/tr/tutorial/">Öğretici - Kullanıcı Rehberi</a> bölümüne bakın.

**Spoiler uyarısı**: Öğretici - kullanıcı rehberinde şunlar yer alır:

* **Header'lar**, **cookie'ler**, **form alanları** ve **dosyalar** gibi farklı kaynaklardan gelen **parametrelerin** tanımlanması.
* `maximum_length` veya `regex` gibi **doğrulama kısıtlarının** nasıl ayarlanacağı.
* Çok güçlü ve kullanımı kolay bir **<dfn title="bileşenler, kaynaklar, sağlayıcılar, servisler, enjekte edilebilir öğeler olarak da bilinir">Dependency Injection</dfn>** (bağımlılık enjeksiyonu) sistemi.
* **JWT token'ları ile OAuth2** desteği ve **HTTP Basic** kimlik doğrulaması dahil olmak üzere güvenlik ve kimlik doğrulama.
* **Çok katmanlı, iç içe JSON modelleri** tanımlamak için daha gelişmiş (ama aynı derecede kolay) teknikler (Pydantic sayesinde).
* [Strawberry](https://strawberry.rocks) ve diğer kütüphanelerle **GraphQL** entegrasyonu.
* Starlette sayesinde pek çok ek özellik:
    * **WebSockets**
    * HTTPX ve `pytest` tabanlı, son derece kolay testler
    * **CORS**
    * **Cookie Oturumları**
    * ...ve daha fazlası.

### Uygulamanızı yayına alın (isteğe bağlı) { #deploy-your-app-optional }

İsterseniz FastAPI uygulamanızı tek bir komutla [FastAPI Cloud](https://fastapicloud.com) üzerinde yayına alabilirsiniz. 🚀

<div class="termy">

```console
$ uv run fastapi deploy

Deploying to FastAPI Cloud...

✅ Deployment successful!

🐔 Ready the chicken! Your app is ready at https://myapp.fastapicloud.dev
```

</div>

CLI, FastAPI uygulamanızı otomatik olarak algılar ve bulutta yayına alır. Oturum açmadıysanız kimlik doğrulama işlemini tamamlamanız için tarayıcınız açılır.

Hepsi bu kadar! Artık uygulamanıza bu URL'den erişebilirsiniz. ✨

#### FastAPI Cloud hakkında { #about-fastapi-cloud }

**[FastAPI Cloud](https://fastapicloud.com)**, **FastAPI**'ı geliştiren kişi ve ekip tarafından oluşturulmuştur.

Bir API'yi **geliştirme**, **yayına alma** ve ona **erişme** süreçlerini en az çabayla tamamlamanızı sağlar.

FastAPI ile uygulama geliştirirken yaşadığınız **geliştirici deneyimini**, uygulamalarınızı bulutta **yayına alma** sürecine de taşır. 🎉

FastAPI Cloud, *FastAPI ve arkadaşları* açık kaynak projelerinin ana sponsoru ve finansman kaynağıdır. ✨

#### Diğer bulut sağlayıcılarında yayına alma { #deploy-to-other-cloud-providers }

FastAPI açık kaynaklıdır ve standartlara dayanır. FastAPI uygulamalarını istediğiniz bulut sağlayıcısında yayına alabilirsiniz.

FastAPI uygulamalarını yayına almak için bulut sağlayıcınızın rehberlerini takip edin. 🤓

## Performans { #performance }

Bağımsız TechEmpower performans testleri, Uvicorn üzerinde çalışan **FastAPI** uygulamalarının [mevcut en hızlı Python framework'leri arasında](https://www.techempower.com/benchmarks/#section=test&runid=7464e520-0dc2-473d-bd34-dbdfd7e85911&hw=ph&test=query&l=zijzen-7) olduğunu gösteriyor. Yalnızca FastAPI'ın kendi içinde kullandığı Starlette ve Uvicorn'un gerisinde kalıyor. (*)

Daha fazla bilgi için [Performans Testleri](https://fastapi.tiangolo.com/tr/benchmarks/) bölümüne bakın.

## Bağımlılıklar { #dependencies }

FastAPI, Pydantic ve Starlette'e bağımlıdır.

### `standard` Bağımlılıkları { #standard-dependencies }

FastAPI'ı `uv add "fastapi[standard]"` ile yüklediğinizde, `standard` grubundaki isteğe bağlı bağımlılıklar da yüklenir:

Pydantic tarafından kullanılanlar:

* [`email-validator`](https://github.com/JoshData/python-email-validator) - E-posta doğrulaması için.

Starlette tarafından kullanılanlar:

* [`httpx2`](https://pydantic.dev/docs/httpx2/) (veya `httpx`) - `TestClient` tarafından kullanılır.
* [`jinja2`](https://jinja.palletsprojects.com) - Varsayılan şablon yapılandırmasını kullanmak istiyorsanız gereklidir.
* [`python-multipart`](https://github.com/Kludex/python-multipart) - `request.form()` ile form <dfn title="bir HTTP request'inden gelen metni Python verisine dönüştürme">"ayrıştırma"</dfn> desteği istiyorsanız gereklidir.

FastAPI tarafından kullanılanlar:

* [`uvicorn`](https://uvicorn.dev) - Uygulamanızı yükleyip sunan sunucu için. Yüksek performanslı sunum için gereken bazı bağımlılıkları (ör. `uvloop`) içeren `uvicorn[standard]` paketini de kapsar.
* `fastapi-cli[standard]` - `fastapi` komutunu sağlar.
    * FastAPI uygulamanızı [FastAPI Cloud](https://fastapicloud.com) üzerinde yayına almanızı sağlayan `fastapi-cloud-cli` paketini de içerir.

### `standard` Bağımlılıkları Olmadan { #without-standard-dependencies }

İsteğe bağlı `standard` bağımlılıklarını dahil etmek istemiyorsanız `uv add "fastapi[standard]"` yerine `uv add fastapi` ile yükleyebilirsiniz.

### `fastapi-cloud-cli` Olmadan { #without-fastapi-cloud-cli }

FastAPI'ı standart bağımlılıklarla ancak `fastapi-cloud-cli` olmadan yüklemek istiyorsanız `uv add "fastapi[standard-no-fastapi-cloud-cli]"` komutunu kullanabilirsiniz.

### Ek İsteğe Bağlı Bağımlılıklar { #additional-optional-dependencies }

Yüklemek isteyebileceğiniz bazı ek bağımlılıklar da vardır.

Pydantic için ek isteğe bağlı bağımlılıklar:

* [`pydantic-settings`](https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/) - Ayar yönetimi için.
* [`pydantic-extra-types`](https://github.com/pydantic/pydantic-extra-types) - Pydantic ile kullanılabilecek ek tipler için.

FastAPI için ek isteğe bağlı bağımlılıklar:

* [`orjson`](https://github.com/ijl/orjson) - `ORJSONResponse` kullanmak istiyorsanız gereklidir.
* [`ujson`](https://github.com/ultrajson/ultrajson) - `UJSONResponse` kullanmak istiyorsanız gereklidir.

## Lisans { #license }

Bu proje, MIT lisansı koşulları altında lisanslanmıştır.
