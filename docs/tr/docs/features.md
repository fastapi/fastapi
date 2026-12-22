# Özellikler { #features }

## FastAPI Özellikleri { #fastapi-features }

**FastAPI** size şunları sağlar:

### Açık Standartlara Dayalı { #based-on-open-standards }

* [**OpenAPI**](https://github.com/OAI/OpenAPI-Specification) ile API oluşturma; buna <dfn title="şöyle de bilinir: endpoint'ler, route'lar">path</dfn> <dfn title="HTTP metodları olarak da bilinir; POST, GET, PUT, DELETE gibi">operasyonları</dfn>, parametreler, request body'leri, güvenlik vb. deklarasyonları dahildir.
* [**JSON Schema**](https://json-schema.org/) ile otomatik veri modeli dokümantasyonu (OpenAPI zaten JSON Schema'ya dayanır).
* Bu standartlar etrafında, titiz bir çalışmanın ardından tasarlandı; sonradan eklenmiş bir katman değil.
* Bu sayede birçok dilde otomatik **client code generation** da kullanılabilir.

### Otomatik Dokümantasyon { #automatic-docs }

Etkileşimli API dokümantasyonu ve keşif için web arayüzleri. Framework OpenAPI'ye dayandığından, birden fazla seçenek vardır; varsayılan olarak 2'si dahildir.

* [**Swagger UI**](https://github.com/swagger-api/swagger-ui) ile etkileşimli keşif; API'nizi tarayıcıdan doğrudan çağırıp test edin.

![Swagger UI ile etkileşim](https://fastapi.tiangolo.com/img/index/index-03-swagger-02.png)

* [**ReDoc**](https://github.com/Redocly/redoc) ile alternatif API dokümantasyonu.

![ReDoc](https://fastapi.tiangolo.com/img/index/index-06-redoc-02.png)

### Sadece Modern Python { #just-modern-python }

Her şey standart **Python type** deklarasyonlarına dayanır (Pydantic sayesinde). Öğrenilecek yeni bir söz dizimi yok. Sadece standart, modern Python.

Python type'larını nasıl kullanacağınıza dair 2 dakikalık bir hatırlatmaya ihtiyacınız varsa (FastAPI kullanmasanız bile) kısa eğitime göz atın: [Python Tipleri](python-types.md).

Türleriyle standart Python yazarsınız:

```Python
from datetime import date

from pydantic import BaseModel


# Bir değişkeni str olarak belirt
# ve fonksiyon içinde editör desteği al
def main(user_id: str):
    return user_id


# Bir Pydantic modeli
class User(BaseModel):
    id: int
    name: str
    joined: date
```

Sonra şöyle kullanabilirsiniz:

```Python
my_user: User = User(id=3, name="John Doe", joined="2018-07-19")

second_user_data = {
    "id": 4,
    "name": "Mary",
    "joined": "2018-11-30",
}

my_second_user: User = User(**second_user_data)
```

/// note | Not

`**second_user_data` şu anlama gelir:

`second_user_data` dict'indeki anahtar ve değerleri doğrudan anahtar-değer argümanları olarak geç; şu ifadeye eşdeğerdir: `User(id=4, name="Mary", joined="2018-11-30")`

///

### Editör Desteği { #editor-support }

Tüm framework, kullanımı kolay ve sezgisel olacak şekilde tasarlandı; en iyi geliştirme deneyimini sağlamak için geliştirmeye başlamadan önce bile alınan kararlar birden çok editörde test edildi.

Python geliştirici anketlerinde açıkça görülüyor ki [en çok kullanılan özelliklerden biri "otomatik tamamlama"](https://www.jetbrains.com/research/python-developers-survey-2017/#tools-and-features).

Tüm **FastAPI** bunun tatmin edilmesi üzerine kuruldu. Otomatik tamamlama her yerde çalışır.

Dokümana geri dönmeniz nadiren gerekecek.

Editörünüz şöyle yardımcı olabilir:

* [Visual Studio Code](https://code.visualstudio.com/) ile:

![Editör desteği](https://fastapi.tiangolo.com/img/vscode-completion.png)

* [PyCharm](https://www.jetbrains.com/pycharm/) ile:

![Editör desteği](https://fastapi.tiangolo.com/img/pycharm-completion.png)

Daha önce imkânsız olduğunu düşünebileceğiniz yerlerde bile tamamlama alırsınız. Örneğin, bir request'ten gelen (iç içe de olabilir) JSON body içindeki `price` anahtarı için.

Artık anahtar adlarını yanlış yazmak, dokümana gidip gelmek ya da sonunda `username` mi `user_name` mi kullandığınızı bulmak için sayfayı yukarı aşağı kaydırmak yok.

### Kısa { #short }

Her şey için mantıklı **varsayılanlar** ve her yerde isteğe bağlı yapılandırmalar vardır. Tüm parametreler, ihtiyacınızı karşılayacak şekilde ince ayar yapılarak tanımlamak istediğiniz API'yi oluşturabilir.

Ancak varsayılan hâliyle hepsi **"hemen çalışır"**.

### Doğrulama { #validation }

* Çoğu (veya hepsi?) Python **veri tipi** için doğrulama, şunlar dâhil:
    * JSON nesneleri (`dict`).
    * Eleman tipleri tanımlanan JSON dizileri (`list`).
    * Minimum ve maksimum uzunlukları tanımlanan String (`str`) alanları.
    * Min ve max değerleri olan sayılar (`int`, `float`) vb.

* Daha "egzotik" tipler için doğrulama:
    * URL.
    * Email.
    * UUID.
    * ...ve diğerleri.

Tüm doğrulama köklü ve sağlam **Pydantic** tarafından yapılır.

### Güvenlik ve Kimlik Doğrulama { #security-and-authentication }

Güvenlik ve kimlik doğrulama entegredir. Veritabanları veya veri modelleriyle ilgili hiçbir taviz yoktur.

OpenAPI'de tanımlanan tüm güvenlik şemaları, şunlar dâhil:

* HTTP Basic.
* **OAuth2** (ayrıca **JWT token**'larla). Şu eğitime göz atın: [JWT ile OAuth2](tutorial/security/oauth2-jwt.md).
* API anahtarları:
    * Header'larda.
    * Query parametrelerinde.
    * Cookie'lerde vb.

Buna ek olarak Starlette'in tüm güvenlik özellikleri (**session cookies** dâhil).

Tümü, sistemleriniz, veri depolarınız, ilişkisel ve NoSQL veritabanlarınız vb. ile kolayca entegre edilebilen, yeniden kullanılabilir araçlar ve bileşenler olarak inşa edilmiştir.

### Dependency Injection { #dependency-injection }

FastAPI, son derece kolay kullanımlı ama son derece güçlü bir <dfn title='şöyle de bilinir: "bileşenler", "kaynaklar", "servisler", "sağlayıcılar"'><strong>Dependency Injection</strong></dfn> sistemine sahiptir.

* Bağımlılıkların da kendi bağımlılıkları olabilir; böylece bir hiyerarşi veya **bağımlılıklar "grafı"** oluşur.
* Tüm süreç framework tarafından **otomatik olarak yönetilir**.
* Request bağımlılıkları, request'lerden veri talep edebilir ve **path operation kısıtlarını ve otomatik dokümantasyonu zenginleştirebilir**.
* [Lifespan bağımlılıkları](advanced/lifespan.md) ile kaynakları request'ler arasında paylaşın.
* Bağımlılıklarda tanımlanan *path operation* parametreleri için bile **otomatik doğrulama**.
* Karmaşık kullanıcı kimlik doğrulama sistemleri, **veritabanı bağlantıları** vb. için destek.
* Veritabanları, frontend'ler vb. ile **taviz yok**; ancak hepsiyle kolay entegrasyon.

### Sınırsız "Plug-in" { #unlimited-plug-ins }

Başka bir deyişle, onlara gerek yok; ihtiyaç duyduğunuz kodu import edin ve kullanın.

Her entegrasyon (bağımlılıklar ile) o kadar basit olacak şekilde tasarlanmıştır ki, uygulamanız için, *path operations* ile kullandığınız aynı yapı ve söz dizimiyle sadece 2 satırda bir "plug-in" yazabilirsiniz.

### Test Edildi { #tested }

* %100 <dfn title="Otomatik olarak test edilen kod miktarı">test kapsayıcılığı</dfn>.
* %100 <dfn title="Python tip anotasyonları; bununla editörünüz ve harici araçlar size daha iyi destek verebilir">tip anotasyonlu</dfn> kod tabanı.
* Üretimde kullanılan uygulamalarda kullanılıyor.

## Starlette Özellikleri { #starlette-features }

**FastAPI**, [**Starlette**](https://starlette.dev/) ile tamamen uyumludur (ve onun üzerine kuruludur). Dolayısıyla elinizdeki ek Starlette kodları da çalışır.

`FastAPI` aslında `Starlette`'in bir alt sınıfıdır. Starlette'i zaten biliyor veya kullanıyorsanız, işlevlerin çoğu aynı şekilde çalışır.

**FastAPI** ile **Starlette**'in tüm özelliklerini elde edersiniz (FastAPI, steroid basılmış Starlette gibidir):

* Cidden etkileyici performans. [Mevcut en hızlı Python framework'lerinden biridir; **NodeJS** ve **Go** ile aynı seviyededir](https://github.com/encode/starlette#performance).
* **WebSocket** desteği.
* Süreç içi arka plan görevleri.
* Uygulamanın başlatılması ve kapatılması.
* HTTPX üzerine kurulu test istemcisi.
* **CORS**, GZip, Static Files, Streaming response'lar.
* **Session ve Cookie** desteği.
* %100 test kapsayıcılığı.
* %100 tip anotasyonlu kod tabanı.

## Pydantic Özellikleri { #pydantic-features }

**FastAPI**, [**Pydantic**](https://pydantic.dev/docs/) ile tamamen uyumludur (ve onun üzerine kuruludur). Dolayısıyla elinizdeki ek Pydantic kodları da çalışır.

Pydantic'e dayanan harici kütüphaneler de dâhildir; veritabanları için <abbr title="Object-Relational Mapper - Nesne-İlişkisel Eşleyici">ORM</abbr>'ler, <abbr title="Object-Document Mapper - Nesne-Belge Eşleyici">ODM</abbr>'ler gibi.

Bu aynı zamanda, birçok durumda request'ten aldığınız nesneyi **doğrudan veritabanına** iletebileceğiniz anlamına gelir; zira her şey otomatik olarak doğrulanır.

Tersi yönde de geçerlidir; birçok durumda veritabanından aldığınız nesneyi **doğrudan client**'a gönderebilirsiniz.

**FastAPI** ile **Pydantic**'in tüm özelliklerini elde edersiniz (FastAPI, tüm veri işlemede Pydantic'e dayanır):

* **Kafa karıştırmaz**:
    * Öğrenmeniz gereken yeni bir şema tanımlama mikro-dili yok.
    * Python type'larını biliyorsanız Pydantic'i nasıl kullanacağınızı da biliyorsunuz.
* **<abbr title="Integrated Development Environment - Tümleşik Geliştirme Ortamı: bir kod editörüne benzer">IDE</abbr>/<dfn title="koddaki hataları denetleyen bir program">linter</dfn>/beyninizle** iyi anlaşır:
    * Pydantic veri yapıları, sizin tanımladığınız sınıfların örnekleridir; bu nedenle doğrulanmış verilerinizle otomatik tamamlama, linting ve mypy sorunsuz çalışır, sezgileriniz de yol gösterir.
* **Karmaşık yapıları** doğrulayın:
    * Hiyerarşik Pydantic modelleri, Python `typing`'in `List` ve `Dict`'i vb. kullanımı.
    * Doğrulayıcılar (validators), karmaşık veri şemalarının net ve kolay şekilde tanımlanmasını, kontrol edilmesini ve JSON Schema olarak dokümante edilmesini sağlar.
    * Derinlemesine iç içe **JSON** nesnelerine sahip olabilir, hepsinin doğrulanmasını ve anotasyonlanmasını sağlayabilirsiniz.
* **Genişletilebilir**:
    * Pydantic, özel veri tiplerinin tanımlanmasına izin verir; veya validator decorator'ıyla işaretlenmiş model metodlarıyla doğrulamayı genişletebilirsiniz.
* %100 test kapsayıcılığı.
