# Lifespan Bağımlılıklarını Test Etme { #testing-lifespan-dependencies }

Lifespan bağımlılığı kullanan bir *path operation*'ı test etmek için request'i `with TestClient(app) as client` bloğu içinde gönderin. Bloğa girildiğinde başlangıç işlemleri, bloktan çıkıldığında ise temizlik işlemleri çalışır.

Örneğin, [Lifespan Bağımlılıkları](lifespan.md#share-an-http-client-across-requests) bölümündeki `/version` ve `/release-notes` route'larının ikisi de GitHub'ı kullanır. Her iki route'u da içeriği bilinen bir sürümle çevrimdışı test etmek için paylaşılan HTTP istemcisini tek seferde geçersiz kılın.

## Sabit Bir GitHub Response'u ile Test Etme { #test-with-a-fixed-github-response }

Uygulamanın HTTP istemcisine, gönderilen her request için `github_response()` fonksiyonunu çağıran bir `MockTransport` verin. Bu fonksiyon, sürüm numarası ve sürüm notları önceden bilinen bir sürüm döndürür.

Testin uygulamayı `.main` üzerinden içe aktarabilmesi için `main.py` dosyasının yanına boş bir `__init__.py` dosyası ve aşağıdaki `test_main.py` dosyasını koyun.

{* ../../docs_src/events/github/test_main.py hl[7:9,14,20,22:25,27:29,31] *}

`uv run pytest` komutunu çalıştırın. FastAPI, lifespan bağımlılıklarını başlangıçta arar. Bu nedenle test, `app.dependency_overrides[github_client]` değerini `with TestClient(app)` bloğuna **girmeden önce** ayarlar. Blok içindeki iki request, test sürümünün numarasını ve notlarını okur. Bloktan çıkıldığında paylaşılan HTTP istemcisi kapatılır. `finally` içinde [bağımlılık geçersiz kılma ayarının](testing-dependencies.md) kaldırılması, sonraki testler için asıl bağımlılığı geri yükler.

`FastAPI(lifespan=...)` ile bir lifespan işleyicisi alan uygulamalar da aynı `with TestClient(app)` yapısını kullanır.
