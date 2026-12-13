# WSGI ilovalarini ulaş: Flask, Django va boşqalar { #including-wsgi-flask-django-others }

[Içki ilovalarni mount qiliş](sub-applications.md) va [Proxy ortida işlaş](behind-a-proxy.md) bölimlarida körganingizdek, WSGI ilovalarini ham mount qiliş mumkin.

Buning uçun Flask yoki Django kabi WSGI ilovasini `WSGIMiddleware` bilan örang.

## `WSGIMiddleware` bilan işlaş { #using-wsgimiddleware }

/// note | Eslatma

Avval loyihaga `a2wsgi` paketini qöşing. Masalan, `uv add a2wsgi` buyruğini bajaring.

///

`a2wsgi` paketidan `WSGIMiddleware` ni import qiling.

WSGI ilovasini (masalan, Flask ilovasini) middleware bilan örang.

Söng uni tanlangan path ga mount qiling.

{* ../../docs_src/wsgi/tutorial001.py hl[1,3,23] *}

/// note | Eslatma

Ilgari `WSGIMiddleware` ni `fastapi.middleware.wsgi` dan import qiliş tavsiya etilgan. Bu usul endi eskirgan.

Endi `a2wsgi` paketidan foydalaniş tavsiya qilinadi. Uni işlatiş tartibi öşa-öşa.

`a2wsgi` örnatilgan bölişi va `WSGIMiddleware` ni `a2wsgi` dan import qilişingiz kifoya.

///

## Natijani tekşiriş { #check-it }

Endi `/v1/` bilan boşlanadigan barça request Flask ilovasiga uzatiladi.

Qolgan request bilan **FastAPI** işlaydi.

Ilovani işga tuşirib, [http://localhost:8000/v1/](http://localhost:8000/v1/) manzilini oçsangiz, Flask qaytargan response ni körasiz:

```txt
Hello, World from Flask!
```

[http://localhost:8000/v2](http://localhost:8000/v2) manzilida esa FastAPI qaytargan response çiqadi:

```JSON
{
    "message": "Hello World"
}
```
