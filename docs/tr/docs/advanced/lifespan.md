# Lifespan Bağımlılıkları { #lifespan-dependencies }

Başlangıçta bir kaynağı bir kez oluşturup request'ler arasında paylaşmak için `Depends(your_dependency, scope="lifespan")` kullanın. Buna **lifespan bağımlılığı** denir. Bağımlılığın değeri, başlangıçtan kapanışa kadar uygulamanın tüm **lifespan**'ı (yaşam döngüsü) boyunca kullanılabilir.

Bağımlılığı `def` veya `async def` ile yazabilirsiniz. Kaynak için temizlik gerekmiyorsa `return` ile döndürün. Aksi halde `yield` kullanın ve temizlik kodunu `yield`'dan sonra yazın. FastAPI bu temizlik kodunu kapanışta çalıştırır.

Bazı kullanım örnekleri:

* Veritabanı bağlantı havuzları.
* HTTP istemcileri.
* Makine öğrenmesi modelleri.

## Bir HTTP İstemcisini Request'ler Arasında Paylaşın { #share-an-http-client-across-requests }

Bir güncelleme denetleyicisinin en son FastAPI sürümünü öğrenmesini ve kullanıcıların nelerin değiştiğini okuyabilmesini istediğinizi varsayalım. Sürümü `/version` üzerinden JSON olarak, sürüm notlarını ise `/release-notes` üzerinden metin olarak sunabilirsiniz. Her ikisi de GitHub'daki en son sürüm bilgisine ihtiyaç duyar. Tek bir HTTP istemcisini paylaşmak, GitHub'a açılmış bağlantıları yeniden kullanmalarını sağlar.

HTTP istemcisini `uv add httpx2` ile yükleyin. Bu örneği `main.py` olarak kaydedin ve `uv run fastapi dev` komutunu çalıştırın.

{* ../../docs_src/events/github/main.py hl[17:18,21,24,30,34,39] *}

En son sürümü görmek için [`/version`](http://127.0.0.1:8000/version) adresini, ardından bu sürümle ilgili notları okumak için [`/release-notes`](http://127.0.0.1:8000/release-notes) adresini açın.

### Başlangıçta Nelerin Çalışacağını Seçin { #choose-what-runs-at-startup }

`Depends(github_client, scope="lifespan")`, FastAPI'ye başlangıçta `github_client()` fonksiyonunu bir kez çağırmasını söyler. `async with` bloğu istemciyi açar, `yield` ise istemciyi request'lerin kullanımına sunar. Kapanışta bloktan çıkılır ve istemci kapatılır. [Birden fazla worker süreci](../deployment/server-workers.md) çalıştırıyorsanız her worker'ın kendi istemcisi olur.

Bir lifespan bağımlılığı, başka lifespan bağımlılıklarına da bağlı olabilir. Burada `github_client()`, GitHub API URL'sine ihtiyaç duyduğu için `github_api_url` bağımlılığını da `scope="lifespan"` ile tanımlar. FastAPI önce URL'yi alır ve `github_client()` fonksiyonuna iletir.

Her iki *path işlemi* de `ReleaseDep` aracılığıyla `get_latest_release()` bağımlılığını tanımlar. Bu normal bağımlılık, her request'te sürüm bilgisini almak için paylaşılan istemciyi kullanır. Böylece yeni yayımlanan bir sürüm, uygulamayı yeniden başlatmadan görünür hale gelir.

Her iki route'u da bilinen bir sürümle test etmek için [Lifespan Bağımlılıklarını Test Etme](testing-lifespan.md) bölümüne bakın.

### Bir Bağımlılığı Uygulamanın Tamamı İçin Çalıştırın { #run-a-dependency-for-the-whole-application }

Bazen hiçbir endpoint'in dönüş değerine ihtiyacı olmasa da başlangıçta bir görev çalıştırmak istersiniz. Örneğin [SQL öğreticisi](../tutorial/sql-databases.md#create-database-tables-on-startup), tabloları oluşturan fonksiyonu bir uygulama bağımlılığı olarak kaydeder.

```Python
app = FastAPI(dependencies=[Depends(create_db_and_tables, scope="lifespan")])
```

FastAPI, request'leri işlemeye başlamadan önce tabloları oluşturur. Görev için temizlik de gerekiyorsa `github_client()` ile aynı şekilde `yield` kullanılabilir.

Veritabanı erişimi için bir engine'i veya bağlantı havuzunu request'ler arasında paylaşabilirsiniz. Her request'e kendi [veritabanı oturumunu](../tutorial/sql-databases.md#create-a-session-dependency) verin; böylece her biri kendi transaction'ını commit veya rollback edebilir.

## Dahil Edilen Router'lar ve Mount Edilen Uygulamalar { #included-routers-and-mounted-applications }

`app.include_router()` ile eklediğiniz route'lar ana uygulamaya aittir. Bu route'lardan yalnızca biri bile bir lifespan bağımlılığı kullanıyorsa FastAPI, uygulama başladığında bu bağımlılığı başlatır.

[Mount edilen bir alt uygulamanın](sub-applications.md) kendi lifespan'ı vardır. Ana uygulamayı başlatmak yalnızca ana uygulamanın lifespan'ını çalıştırır.

## Bir Lifespan Context Manager Kullanın { #use-a-lifespan-context-manager }

FastAPI'de başlangıç ve kapanış işlemleri için yukarıda açıklanan [lifespan bağımlılıklarını](#share-an-http-client-across-requests) kullanmanız önerilir. Bunlar, *path işlemlerinizin* ve diğer bağımlılıkların başlangıçta oluşturduğunuz kaynakları `Depends()` aracılığıyla kullanmasını sağlar.

FastAPI, Starlette'in daha düşük seviyeli lifespan arayüzünü de destekler. Zaten bir lifespan handler'ınız varsa veya bir kütüphane bunu sağlıyorsa bu fonksiyonu doğrudan `FastAPI(lifespan=...)` ile iletebilirsiniz. Aşağıdaki örnekte `@asynccontextmanager`, handler'ı `yield` kullanan bir async fonksiyon olarak yazmanızı sağlar.

{* ../../docs_src/events/tutorial003.py hl[13:19,22] *}

Bu örnekte `yield`'dan önceki kod, modeli `/predict` için kullanılabilir hale getirir. `yield`'dan sonraki kod ise uygulama kapandığında modelleri temizler.

Bu örneği bir lifespan bağımlılığına dönüştürmek için `@asynccontextmanager` dekoratörünü ve kullanılmayan `app` parametresini kaldırın. Ardından fonksiyonu bir [uygulama bağımlılığı](#run-a-dependency-for-the-whole-application) olarak kaydedin.

## Alternatif Olaylar (Kullanımdan Kaldırıldı) { #alternative-events-deprecated }

`@app.on_event("startup")` ve `@app.on_event("shutdown")` dekoratörleri kullanımdan kaldırılmıştır. Kurulum ve temizlik işlemlerini iki ayrı olay işleyicisinden tek bir lifespan bağımlılığına taşımak için kurulum kodunu `yield`'dan önce, temizlik kodunu ise sonra yazın. `FastAPI()`'ye bir `lifespan` handler'ı iletirseniz FastAPI, kullanımdan kaldırılmış olay işleyicilerini çalıştırmaz.

## Teknik Detaylar { #technical-details }

Uygulamanın başlatılması ve kapatılması, [ASGI Lifespan Protokolü](https://asgi.readthedocs.io/en/latest/specs/lifespan.html)'nün bir parçasıdır. Ayrıca [Starlette'teki lifespan handler'ları](https://starlette.dev/lifespan/) hakkında daha fazla bilgi edinebilirsiniz.
