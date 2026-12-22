# Request Body Sınırları { #request-body-limits }

Uygulamanızın küçük JSON request'leri aldığını, ancak kullanıcıların daha büyük dosyalar yüklemesine de izin vermek istediğinizi düşünün.

`FastAPI` uygulamanızı oluştururken `max_body_size` değerini bayt cinsinden ayarlayabilirsiniz. Ardından bir `APIRouter` veya tek bir *path operation* için farklı bir sınır belirleyebilirsiniz.

{* ../../docs_src/request_body_limits/tutorial001.py hl[3:4,17] *}

* `POST /items`, uygulamanın 1 MiB (`1024 * 1024` bayt) sınırını kullanır.
* `POST /uploads/`, router'ın 100 MiB sınırını kullanır.
* `POST /uploads/small` için ayrı bir 10 MiB sınırı vardır.

## Sınıra Neler Dahildir? { #what-counts-toward-the-limit }

Sınır, **request body'sinin tamamı** için geçerlidir. Aynı request içinde iki dosya yüklerseniz her iki dosya, tüm form alanları ve multipart formunu kodlamak için kullanılan baytlar bu tek sınıra dahil edilir. URL ve request header'ları body'nin dışındadır.

İstemci body'yi `Content-Length` header'ı olmadan parçalar halinde gönderse bile **FastAPI** okuduğu baytları sayar. Bir okuma sırasında sınır aşılırsa FastAPI okumayı durdurur ve response henüz başlamadıysa HTTP **413 Content Too Large** response'u döndürür.

*Path operation* body'yi kendisi okuyorsa FastAPI toplam boyutu öğrenmeden çalışmaya başlayabilir. Örneğin, yüklenen bir dosyayı akış halinde geçici bir dosyaya yazıyorsanız dosyayı erişime açmadan önce okumayı tamamlayın.

[`UploadFile`](../tutorial/request-files.md#file-parameters-with-uploadfile) kullanıldığında, dosya büyüdükçe bellekten diske taşınabilir. Ancak içeriği yine aynı sınıra dahil edilir.

## Router İçin Varsayılan Sınır Belirleyin { #set-a-default-for-a-router }

`max_body_size` değerini `include_router()` çağrısına da geçirebilirsiniz. Dahil edilen router, kendi sınırını tanımlamadığı sürece bu varsayılan değeri kullanır. Bir *path operation* her zaman kendine ait daha küçük veya daha büyük bir sınır tanımlayabilir.

`max_body_size` değerini varsayılan `None` olarak bırakırsanız sınır, onu içeren router veya uygulamadan devralınır. Mount edilen uygulamalar da aynı şekilde üst uygulamanın sınırını devralır. Hiçbir yerde sınır belirlemezseniz FastAPI body boyutunu sınırlamaz. Bayt sayısı için pozitif bir tam sayı, yalnızca boş bir body'ye izin vermek için ise `0` kullanın.

/// note | Body'yi Okuyan Middleware

Middleware'iniz, FastAPI bir *path operation* seçmeden önce body'yi okuyorsa bu okuma için uygulamanın sınırı geçerlidir. Yukarıdaki örnekte, `await request.body()` çağrısı yapan bir middleware, 2 MiB boyutundaki bir yüklemeyi 100 MiB'a izin veren router'a ulaşmadan reddeder.

Middleware request'i mount edilmiş bir uygulamaya aktarırsa bu uygulamanın sınırı, daha önce okunmuş baytlar için de geçerli olur.

Middleware'inizin bu yüklemeleri okuması gerekiyorsa uygulamanın sınırını bunlara yetecek kadar yüksek tutun. Daha küçük sınırlara ihtiyaç duyan *path operation*'larda ise bu sınırları ayrıca belirleyin.

///

## Form Alanları ve Dosyalar İçin Sınır Belirleyin { #set-limits-for-form-fields-and-files }

Form alanları ve dosyalar için sınırları `form_limits` yapılandırmasında belirleyebilirsiniz.

Her ayar birbirinden bağımsız olarak devralınır. Böylece uygulamada, bir router'da, `include_router()` çağrısında veya tek bir *path operation*'da yalnızca ihtiyaç duyduğunuz sınırları değiştirebilirsiniz.

{* ../../docs_src/request_body_limits/tutorial002.py hl[5,13] *}

* `max_fields`, en fazla kaç metin alanı olabileceğini belirler. Varsayılan değer 1.000'dir.
* `max_files`, bir multipart formunda en fazla kaç dosya olabileceğini belirler. Varsayılan değer 1.000'dir.
* `max_part_size`, her metin alanının bayt cinsinden en büyük boyutunu belirler. Varsayılan değer 1 MiB'dır. URL kodlamalı formlarda Starlette, kodlanmış ad ve değerin toplam boyutunu sayar.

FastAPI, dependency'lerdeki parametreler de dahil olmak üzere bir `Form`, `File` veya `UploadFile` parametresi için request'i ayrıştırırken bu ayarları Starlette'e iletir. Ayrıştırıcı sınırlarından biri aşılırsa HTTP 400 döndürülür. Yüklenen dosyaların içerikleri de dahil olmak üzere request'in tamamını sınırlamak için `max_body_size` kullanın.

Formu kendiniz ayrıştırıyorsanız sınırlarınızı ilk `request.form()` çağrısında geçirin. Starlette, ayrıştırılan formu o request üzerinde önbelleğe alır.
