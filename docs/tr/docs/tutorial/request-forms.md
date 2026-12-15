# Form Verisi { #form-data }

JSON yerine form alanlarını almanız gerektiğinde `Form` kullanabilirsiniz.

/// note | Not

Formları kullanmak için önce [`python-multipart`](https://github.com/Kludex/python-multipart) paketini kurun.

Projenize ekleyin:

```console
$ uv add python-multipart
```

///

## `Form`'u Import Edin { #import-form }

`Form`'u `fastapi`'den import edin:

{* ../../docs_src/request_forms/tutorial001.py hl[3] *}

## `Form` Parametrelerini Tanımlayın { #define-form-parameters }

Form parametrelerini `Body` veya `Query` için yaptığınız gibi oluşturun:

{* ../../docs_src/request_forms/tutorial001.py hl[9] *}

Örneğin OAuth2 spesifikasyonunun kullanılabileceği ("password flow" olarak adlandırılan) yollardan birinde, form alanları olarak bir `username` ve `password` göndermek zorunludur.

<dfn title="spesifikasyon">spesifikasyon</dfn>, alanların adının tam olarak `username` ve `password` olmasını ve JSON değil form alanları olarak gönderilmesini gerektirir.

`Form` ile `Body` (ve `Query`, `Path`, `Cookie`) ile yaptığınız aynı konfigürasyonları tanımlayabilirsiniz; validasyon, örnekler, alias (örn. `username` yerine `user-name`) vb. dahil.

/// note | Not

`Form`, doğrudan `Body`'den miras alan bir sınıftır.

///

/// tip | İpucu

Form body'lerini tanımlamak için `Form`'u açıkça kullanmanız gerekir; çünkü bunu yapmazsanız parametreler query parametreleri veya body (JSON) parametreleri olarak yorumlanır.

///

## Boolean Form Alanları { #boolean-form-fields }

Tarayıcılar, HTML formlarını gönderirken işaretlenmemiş onay kutularını göndermez. Onay kutusu işaretlenmediğinde `False` almak için varsayılan değeri `False` olan bir boolean form parametresi tanımlayın:

{* ../../docs_src/request_forms/tutorial002.py hl[9] *}

İşaretli bir onay kutusu, varsayılan olarak `"on"` olan değerini gönderir. **FastAPI**, `"on"` değerini `True` olarak kabul eder.

## "Form Alanları" Hakkında { #about-form-fields }

HTML formlarının (`<form></form>`) verileri sunucuya gönderme şekli normalde bu veri için JSON'dan farklı "özel" bir encoding kullanır.

**FastAPI** bu veriyi JSON yerine doğru yerden okuyacaktır.

/// warning | Form Alanında `Json`

JSON içeren bir form alanı hâlâ form verisidir. Alanı Pydantic'in `Json[Item]` türüyle tanımlarsanız, **FastAPI** formu okuduktan sonra Pydantic bu alandaki metni ayrıştırır. Bir tarayıcı, CORS preflight yapmadan başka bir origin'den formu gönderebilir.

Bir form alanında Pydantic'in `Json` türüne nadiren ihtiyaç duyarsınız ve burada kullanılmasını önermiyoruz. Formun gönderilmesi verileri değiştiriyorsa, uygulamanızın siteler arası request sahteciliğini (CSRF) nasıl önlediğini değerlendirin.

///

/// note | Teknik Detaylar

Formlardan gelen veri normalde "media type" `application/x-www-form-urlencoded` kullanılarak encode edilir.

Ancak form dosyalar içerdiğinde `multipart/form-data` olarak encode edilir. Dosyaları ele almayı bir sonraki bölümde okuyacaksınız.

OpenAPI'da bir multipart formunu tanımlamak için `Form(media_type="multipart/form-data")` kullanabilirsiniz. Form parametrelerini veya modellerini birleştirirken bunu tek bir parametrede ayarlamanız yeterlidir.

Bu encoding'ler ve form alanları hakkında daha fazla okumak isterseniz, [<abbr title="Mozilla Developer Network - Mozilla Geliştirici Ağı">MDN</abbr> `POST` için web dokümanları](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST) sayfasına gidin.

///

/// warning | Uyarı

Bir *path operation* içinde birden fazla `Form` parametresi tanımlayabilirsiniz, ancak JSON olarak almayı beklediğiniz `Body` alanlarını da ayrıca tanımlayamazsınız; çünkü bu durumda request'in body'si `application/json` yerine `application/x-www-form-urlencoded` ile encode edilmiş olur.

Bu **FastAPI**'ın bir kısıtlaması değildir, HTTP protokolünün bir parçasıdır.

///

## Özet { #recap }

Form verisi girdi parametrelerini tanımlamak için `Form` kullanın.
