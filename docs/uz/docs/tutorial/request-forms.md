# Forma ma’lumotlari { #form-data }

JSON örniga forma maydonlarini qabul qiliş uçun `Form` dan foydalaning.

/// note | Eslatma

Forma bilan işlaş uçun avval [`python-multipart`](https://github.com/Kludex/python-multipart) paketini örnating.

Uni loyihangizga qöşing:

```console
$ uv add python-multipart
```

///

## `Form` ni import qiliş { #import-form }

`Form` ni `fastapi` paketidan import qiling:

{* ../../docs_src/request_forms/tutorial001.py hl[3] *}

## `Form` parametrlarini e’lon qiliş { #define-form-parameters }

Forma parametrlarini `Body` yoki `Query` kabi e’lon qiling:

{* ../../docs_src/request_forms/tutorial001.py hl[9] *}

Masalan, OAuth2 spetsifikatsiyasidagi “password flow” usulida `username` va `password` forma maydonlari orqali yuborilişi şart.

<dfn title="spetsifikatsiya">Spetsifikatsiya</dfn> maydonlar aynan `username` va `password` deb nomlanişini hamda JSON bilan emas, forma maydonlari sifatida yuborilişini talab qiladi.

`Form` ham `Body` (şuningdek, `Query`, `Path`, `Cookie`) kabi sozlamalarni qabul qiladi. Masalan, validation, misollar yoki alias (`username` örniga `user-name`) beriş mumkin.

/// note | Eslatma

`Form` bevosita `Body` dan meros oladigan class.

///

/// tip | Maslahat

Forma ma’lumoti qabul qilinişini bildiriş uçun `Form` ni albatta körsating. Aks holda parametrlar query parameter yoki JSON body parametrlari deb talqin qilinadi.

///

## Forma maydonida boolean qiymat { #boolean-form-fields }

Brauzer HTML formani yuborganda belgilanmagan checkbox qiymatini yubormaydi. Bunday holatda `False` oliş uçun forma parametrini `bool` tipida e’lon qiling va standart qiymatini `False` deb belgilang:

{* ../../docs_src/request_forms/tutorial002.py hl[9] *}

Belgilangan checkbox öz qiymatini yuboradi. Unga qiymat berilmagan bölsa, brauzer `"on"` yuboradi. **FastAPI** `"on"` ni `True` deb qabul qiladi.

## Forma maydonlari haqida { #about-form-fields }

HTML formalar (`<form></form>`) ma’lumotni serverga odatda JSON dan farq qiladigan usulda kodlab yuboradi.

**FastAPI** forma ma’lumotini JSON kutmasdan, tegişli joydan öqiydi.

/// note | Texnik tafsilotlar

Oddiy forma ma’lumoti uçun odatda `application/x-www-form-urlencoded` media type işlatiladi.

Forma fayl ham yuborsa, `multipart/form-data` işlatiladi. Fayllar bilan işlaşni keyingi bobda körib çiqamiz.

OpenAPI da multipart formani tasvirlaş uçun `Form(media_type="multipart/form-data")` dan foydalaning. Bir neçta forma parametri yoki modeli birga işlatilsa, buni bittasida körsatiş kifoya.

Kodlaş usullari va forma maydonlari haqida [<abbr title="Mozilla Developer Network">MDN</abbr> ning `POST` haqidagi hujjatlarida](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST) batafsil öqing.

///

/// warning | Ogohlantiriş

Bir *path operation* içida bir neçta `Form` parametri bölişi mumkin. Biroq şu request içida JSON kutadigan `Body` maydonlari ham böla olmaydi, çunki body `application/json` örniga `application/x-www-form-urlencoded` bilan kodlanadi.

Bu qoida HTTP protokoliga tegişli, **FastAPI** ga xos çeklov emas.

///

## Xulosa { #recap }

Forma orqali keladigan parametrlarni `Form` bilan e’lon qiling.
