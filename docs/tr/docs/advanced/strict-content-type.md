# Sıkı Content-Type Kontrolü { #strict-content-type-checking }

Varsayılan olarak **FastAPI**, bir request body'sini yalnızca `Content-Type` header'ı JSON belirtiyorsa, örneğin `application/json` ise, JSON olarak parse eder.

/// warning | Pydantic'in `Json` Tipi

Request verileri için Pydantic'in `Json` tipini kullanmaktan kaçının.

JSON request body'si için beklediğiniz tipi doğrudan belirtin, örneğin `Item`. Body tipini Pydantic'in `Json[Item]` tipiyle sarmalamayın.

Bu tip, doğrulama sırasında Pydantic'in bir string veya bytes değerinden JSON çözümlemesini ister. Bu şekilde tanımlanan bir endpoint, `strict_content_type=True` olsa bile `text/plain` olarak gönderilen JSON'u kabul edebilir.

Tarayıcı, CORS preflight olmadan farklı origin'ler arasında düz metin request'i gönderebilir. Tarayıcı, request'i gönderen sayfanın response'u okumasını engellese bile endpoint uygulamanın durumunu değiştirebilir.

///

## CSRF Riski { #csrf-risk }

Sıkı content-type kontrolü, bir uygulama `localhost` üzerinde veya dahili bir ağda çalışıp bu ağdan gelen request'lere kimlik doğrulama olmadan güvendiğinde, JSON endpoint'lerini **siteler arası request sahteciliğine (CSRF)** karşı korumaya yardımcı olur.

## Örnek Saldırı { #example-attack }

Yerelde çalışan bir AI agent'ı (yapay zeka ajanı) çalıştırmanın bir yolunu geliştirdiğinizi düşünün.

Bir API sunuyor:

```
http://localhost:8000/v1/agents/multivac
```

Ayrıca bir frontend var:

```
http://localhost:8000
```

/// tip | İpucu

İkisinin de host'u aynıdır.

///

Frontend'i kullanarak AI agent'a sizin adınıza işler yaptırabiliyorsunuz.

Uygulama **yerelde** çalıştığı ve açık internette olmadığı için, sadece yerel ağa güvenip **herhangi bir kimlik doğrulama kurmamaya** karar verdiniz.

Kullanıcılarınızdan biri de bunu kurup yerelde çalıştırabilir.

Sonra kötü niyetli bir web sitesini açabilir, örneğin:

```
https://evilhackers.example.com
```

Ve bu kötü niyetli site, body olarak `Blob` kullanan `fetch()` ile yerel API'ye request'ler gönderebilir:

```
http://localhost:8000/v1/agents/multivac
```

Bu örnekte request'te `Content-Type` header'ı veya CORS preflight tetikleyecek başka bir header yoktur. Yerel API, yerel ağdan erişime güvendiği için kimlik doğrulama bilgileri olmadan gelen request'leri kabul eder.

Böylece kötü niyetli site, yerel AI agent'ın kullanıcının eski patronuna sinirli mesajlar göndermesini sağlayabilir... ya da daha kötüsü. 😅

## Açık İnternet { #open-internet }

Uygulamanız açık internetteyse "ağa güvenmez" ve kimlik doğrulama olmadan kimsenin ayrıcalıklı request'ler göndermesine izin vermezsiniz.

Saldırganlar tarayıcı etkileşimine ihtiyaç duymadan basitçe bir script çalıştırıp API'nize request gönderebilir, bu yüzden muhtemelen ayrıcalıklı endpoint'leri zaten güvenceye almışsınızdır.

Yukarıdaki örnek, uygulamanın tek korumasının yerel ağ olmasına dayanır.

## Content-Type Olmadan Gelen Request'lere İzin Vermek { #allowing-requests-without-content-type }

`Content-Type` header'ı göndermeyen client'ları desteklemeniz gerekiyorsa, sıkı kontrolü `strict_content_type=False` ayarıyla kapatabilirsiniz:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

Bu ayarla, `Content-Type` header'ı olmayan request'lerin body'si JSON olarak parse edilir. Bu, FastAPI'nin eski sürümlerindeki davranışla aynıdır.

/// note | Not

Bu davranış ve yapılandırma FastAPI 0.132.0'da eklendi.

///
