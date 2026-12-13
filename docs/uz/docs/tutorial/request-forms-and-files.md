# Bir request içida forma va fayl qabul qiliş { #request-forms-and-files }

Fayl va forma maydonlarini birga qabul qiliş uçun `File` va `Form` dan foydalaning.

/// note | Eslatma

Yuklangan fayllar yoki forma ma’lumotlarini qabul qiliş uçun avval [`python-multipart`](https://github.com/Kludex/python-multipart) paketini örnating.

Uni loyihangizga qöşing:

```console
$ uv add python-multipart
```

///

## `File` va `Form` ni import qiliş { #import-file-and-form }

{* ../../docs_src/request_forms_and_files/tutorial001.py hl[3] *}

## `File` va `Form` parametrlarini e’lon qiliş { #define-file-and-form-parameters }

Fayl va forma parametrlarini `Body` yoki `Query` kabi e’lon qiling:

{* ../../docs_src/request_forms_and_files/tutorial001.py hl[10:12] *}

Client fayllar va maydonlarni forma ma’lumotlari sifatida yuboradi. Ilova ikkalasini ham qabul qiladi.

Ayrim fayllar tipini `bytes`, boşqalarinikini esa `UploadFile` deb belgilay olasiz.

/// warning | Ogohlantiriş

Bir *path operation* içida bir neçta `File` va `Form` parametri bölişi mumkin. Şu request içida JSON kutadigan `Body` maydonlarini ham e’lon qilib bölmaydi. Sababi body `application/json` örniga `multipart/form-data` bilan kodlanadi.

Bu qoida HTTP protokoliga tegişli, **FastAPI** ga xos çeklov emas.

///

## Xulosa { #recap }

Bir request orqali ma’lumot bilan faylni birga qabul qiliş uçun `File` va `Form` ni birga işlating.
