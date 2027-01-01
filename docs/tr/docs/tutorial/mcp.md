# MCP - Model Context Protocol { #mcp-model-context-protocol }

**FastAPI** uygulamanıza bir **MCP sunucusu** ekleyebilirsiniz.

## MCP Nedir? { #what-is-mcp }

[Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/getting-started/intro), yapay zeka uygulamalarının bir sunucunun sunduğu **araçları** keşfetmesini ve kullanmasını sağlar.

Örneğin, bir çevrimiçi mağazanız varsa stok durumunu kontrol eden bir Python fonksiyonunu araca dönüştürebilirsiniz.

Bir yapay zeka asistanı (Codex/ChatGPT veya Claude gibi), "Stokta plumbus var mı?" gibi bir soruyu yanıtlamak için bu aracı çağırabilir.

## FastAPI'ı MCP Desteğiyle Kurun { #install-fastapi-with-mcp-support }

[FastMCP](https://gofastmcp.com/) de kurulacak şekilde **FastAPI**'ı `mcp` ek paketiyle kurun.

<div class="termy">

```console
$ uv add "fastapi[standard,mcp]"

---> 100%
```

</div>

## Bir MCP Sunucusu Oluşturun { #create-an-mcp-server }

Aşağıdaki kodu içeren bir `main.py` dosyası oluşturun.

{* ../../docs_src/mcp_/tutorial001.py hl[4,9] *}

`app.mcp()`, `/mcp` path'inde bir **FastMCP** sunucusu oluşturur.

`@mcp.tool` decorator'ı, `get_stock` fonksiyonunu araç olarak kullanılabilir hale getirir. FastMCP, aracın ne yaptığını ve hangi argümanları aldığını istemcilere bildirmek için fonksiyonun docstring'ini ve tip belirtimlerini kullanır.

## Deneyin { #try-it-out }

Uygulamanızı her zamanki gibi çalıştırın.

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

Bir MCP istemcisini **Streamable HTTP** kullanarak `http://127.0.0.1:8000/mcp` adresine bağlayın.

Bunu [FastMCP CLI](https://gofastmcp.com/docs/cli/client) ile deneyebilirsiniz. Aynı dizinde başka bir terminal açın ve kullanılabilir araçları listeleyin.

<div class="termy">

```console
$ uv run fastmcp list http://127.0.0.1:8000/mcp

Tools (1)

  get_stock(item: str) -> int
    Get the number of units of an item in stock.
```

</div>

Şimdi `get_stock` aracını `item=plumbus` ile çağırın.

<div class="termy">

```console
$ uv run fastmcp call http://127.0.0.1:8000/mcp get_stock item=plumbus

{
  "result": 5
}
```

</div>

## Aynı Fonksiyonu API'ınızda Kullanın { #use-the-same-function-in-your-api }

Bağımlılık kullanmayan basit fonksiyonları hem MCP aracı hem de *path operation fonksiyonu* olarak kullanabilirsiniz.

Bu örnekte, `get_stock` fonksiyonuna `@app.get()` ekliyoruz ve MCP sunucusunun path'ini `app.mcp("/assistant")` ile değiştiriyoruz.

{* ../../docs_src/mcp_/tutorial002.py hl[4,9:10] *}

Artık tarayıcınızda [http://127.0.0.1:8000/items/plumbus/stock](http://127.0.0.1:8000/items/plumbus/stock) adresini açıp `5` değerini görebilirsiniz.

Aracı MCP istemcinizden çağırmak için yeni URL'yi, `http://127.0.0.1:8000/assistant` adresini kullanın.

*Path operation*, [etkileşimli API dokümantasyonunda](http://127.0.0.1:8000/docs) görünür. MCP istemcileri ise aracı doğrudan MCP sunucusundan keşfeder.

## Bağımlılıklar ve Kimlik Doğrulama { #dependencies-and-authentication }

/// warning | Uyarı

Varsayılan olarak, MCP sunucusuna erişebilen herkes sunucunun araçlarını çağırabilir.

[Global bağımlılıklar](dependencies/global-dependencies.md) dahil olmak üzere FastAPI bağımlılıkları **MCP araçları için geçerli değildir**. Örneğin, bir FastAPI bağımlılığıyla `GET /items/{item}/stock` için kimlik doğrulamayı zorunlu kılsanız bile `get_stock` aracı MCP istemcilerine açık kalır.

Bir parametreyi yalnızca FastAPI'ın `Depends()` fonksiyonuyla tanımlarsanız FastMCP, bu parametreyi MCP istemcisinin sağlayabileceği bir argüman olarak sunabilir. Örneğin, [mevcut kullanıcıyı alan](security/get-current-user.md) bir bağımlılıkta bu durum yaşanabilir.

///

MCP sunucunuzu korumak için sunucuyu `app.mcp(auth=...)` ile oluştururken bir [FastMCP kimlik doğrulama sağlayıcısı](https://gofastmcp.com/docs/servers/auth/authentication) geçirin.

### Aynı Bağımlılık Fonksiyonunu Kullanın { #use-the-same-dependency-function }

[FastMCP'nin kendi `Depends()` fonksiyonu vardır](https://gofastmcp.com/docs/servers/dependency-injection). Bu fonksiyonu `MCPDepends` adıyla içe aktarabilir ve aynı `Annotated` tipi içinde FastAPI'ın `Depends()` fonksiyonuyla birlikte kullanabilirsiniz.

Örneğin, mağazanızın stok bilgilerini `get_inventory()` adlı bir bağımlılıktan alabilirsiniz.

{* ../../docs_src/mcp_/tutorial003.py hl[3:4,14:18,23] *}

*Path operation*'ı çağırdığınızda FastAPI, `Depends(get_inventory)` kullanır. Aracı çağırdığınızda ise FastMCP, `MCPDepends(get_inventory)` kullanır.

Her iki durumda da istemci yalnızca `item` değerini sağlar. `get_inventory()` fonksiyonunun dönüş değeri `stock` parametresine aktarılır.

Bağımlılığınızın [alt bağımlılıkları](dependencies/sub-dependencies.md) varsa hem FastAPI'ın hem de FastMCP'nin bunları da çözümleyebildiğinden emin olun.

## Daha Fazla Bilgi { #learn-more }

`app.mcp()` tarafından döndürülen sunucuyu kullanarak **resources** (kaynaklar) ve **prompts** (istemler) gibi diğer MCP özelliklerini ekleyebilirsiniz. Daha fazla bilgi için [FastMCP dokümantasyonuna](https://gofastmcp.com/docs/servers/server) bakın.

## Uygulamanızı Yayına Alın { #deploy-your-app }

MCP sunucusu dahil [**FastAPI** uygulamanızı yayına alabilirsiniz](../deployment/index.md). Bunun diğer FastAPI uygulamalarını yayına almaktan bir farkı yoktur.

Uygulamanızı herkese açık bir alan adında yayına alıyorsanız `FASTAPI_PUBLIC_URL` değerini uygulamanızın herkese açık URL'si olarak ayarlayın; örneğin, `https://api.example.com`. Bu ayar, FastMCP'nin bu host'a gelen request'leri kabul etmesini sağlar.

Uygulamanızı [FastAPI Cloud](../deployment/fastapicloud.md) üzerinde yayına alırsanız `FASTAPI_PUBLIC_URL` sizin için otomatik olarak ayarlanır.
