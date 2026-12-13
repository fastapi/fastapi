# Request obyektidan bevosita foydalaniş { #using-the-request-directly }

Hozirgaça request ning kerakli qismlarini ularning tiplari bilan birga e’lon qildingiz.

Masalan, ma’lumotni quyidagi manbalardan oldingiz:

* Path içidagi parametrlar.
* Header.
* Cookie.
* Va boşqalar.

Bunda **FastAPI** ma’lumotni tekşiradi, kerakli tipga ötkazadi va API hujjatlarini avtomatik yaratadi.

Ayrim hollarda esa `Request` obyektiga bevosita murojaat qiliş kerak böladi.

## `Request` obyekti haqida { #details-about-the-request-object }

**FastAPI** ning asosi **Starlette** dan iborat. Ustiga bir qança vositalar qöşilgan. Kerak bölganda Starlette ning [`Request`](https://starlette.dev/requests/) obyektidan bevosita foydalanişingiz mumkin.

`Request` obyektidan ma’lumotni özingiz olsangiz (masalan, body ni öqisangiz), FastAPI şu ma’lumotni tekşirmaydi, tipini özgartirmaydi va interaktiv hujjatlar uçun OpenAPI tavsifiga kiritmaydi.

Odatdagi usulda e’lon qilingan qolgan parametrlar, masalan, Pydantic modeli bilan berilgan body, ilgarigidek tekşiriladi, ögiriladi va hujjatlaştiriladi.

Ayrim vazifalar uçun `Request` obyektini oliş baribir qulay.

## `Request` obyektini bevosita işlatiş { #use-the-request-object-directly }

Masalan, *path operation function* içida client IP manzili yoki host nomini bilmoqçisiz.

Buning uçun request obyektiga murojaat qiling.

{* ../../docs_src/using_request_directly/tutorial001.py hl[1,7:8] *}

*Path operation function* parametriga `Request` tipini bersangiz, **FastAPI** unga `Request` obyektini uzatadi.

/// tip | Maslahat

Bu misolda request bilan birga path parameter ham e’lon qilingan.

Şuning uçun path parameter manzildan ajratib olinadi, tekşiriladi, körsatilgan tipga ötkaziladi va OpenAPI tavsifiga kiritiladi.

Boşqa parametrlarni ham odatdagidek e’lon qilib, ular bilan birga `Request` obyektini olişingiz mumkin.

///

## `Request` hujjatlari { #request-documentation }

[Starlette rasmiy hujjatlarida `Request` obyekti haqida](https://starlette.dev/requests/) batafsil öqing.

/// note | Texnik tafsilotlar

`from starlette.requests import Request` deb import qilişingiz ham mumkin.

**FastAPI** qulaylik uçun uni bevosita import qiliş imkonini beradi. Obyektning özi Starlette dan keladi.

///
