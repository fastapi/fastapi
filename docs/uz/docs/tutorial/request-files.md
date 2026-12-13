# Request orqali fayl qabul qiliş { #request-files }

Client yuklaydigan fayllarni `File` yordamida e’lon qiling.

/// note | Eslatma

Yuklangan fayllarni qabul qiliş uçun avval [`python-multipart`](https://github.com/Kludex/python-multipart) ni örnating.

Uni loyihaga qöşing:

```console
$ uv add python-multipart
```

Çunki fayllar form data sifatida yuboriladi.

///

## `File` ni import qiliş { #import-file }

`File` va `UploadFile` ni `fastapi` dan import qiling:

{* ../../docs_src/request_files/tutorial001.py hl[3] *}

## `File` parametrlarini e’lon qiliş { #define-file-parameters }

Fayl parametrlarini `Body` yoki `Form` kabi yarating:

{* ../../docs_src/request_files/tutorial001.py hl[9] *}

/// note | Eslatma

`File` bevosita `Form` dan meros oladigan class.

Lekin `fastapi` dan import qiladigan `Query`, `Path`, `File` va boşqalar aslida maxsus class obyektlarini qaytaradigan funksiyalardir.

///

/// tip | Maslahat

Request body da fayl olmoqçi bölsangiz, `File` deb belgilang. Aks holda FastAPI parametrni query parameter yoki JSON body sifatida talqin qilişi mumkin.

///

Fayllar form data tarzida yuklanadi.

*Path operation function* parametrining tipi `bytes` bölsa, **FastAPI** faylni öqib, tarkibini `bytes` sifatida beradi.

Bu usulda faylning butun tarkibi xotirada saqlanadi. Kiçik fayllar uçun bu qulay.

Boşqa köp holatlarda esa `UploadFile` dan foydalaniş ma’qul.

## `UploadFile` bilan fayl parametrlari { #file-parameters-with-uploadfile }

Fayl parametrini `UploadFile` tipida e’lon qiling:

{* ../../docs_src/request_files/tutorial001.py hl[14] *}

`bytes` bilan soliştirganda `UploadFile` ning bir neçta afzalligi bor:

* Parametr standart qiymatida `File()` yoziş şart emas.
* U “spooled” fayldan foydalanadi:
    * Fayl muayyan hajmgaça xotirada turadi. Çegaradan oşsa, diskda saqlanadi.
* Şu sababli rasm, video yoki katta binary fayllar butun xotirani egallab olmaydi.
* Yuklangan faylning metadata sini öqiy olasiz.
* Unda [file-like](https://docs.python.org/3/glossary.html#term-file-like-object) asinxron (`async`) interfeys bor.
* File-like obyekt kutadigan boşqa kutubxonaga Python ning haqiqiy [`SpooledTemporaryFile`](https://docs.python.org/3/library/tempfile.html#tempfile.SpooledTemporaryFile) obyektini bevosita uzata olasiz.

### `UploadFile` { #uploadfile }

`UploadFile` quyidagi atributlarga ega:

* `filename` — yuklangan faylning asl nomi, tipi `str` (masalan, `myimage.jpg`).
* `content_type` — content type (MIME type yoki media type), tipi `str` (masalan, `image/jpeg`).
* `file` — [`SpooledTemporaryFile`](https://docs.python.org/3/library/tempfile.html#tempfile.SpooledTemporaryFile), ya’ni [file-like](https://docs.python.org/3/glossary.html#term-file-like-object) obyekt. Bu haqiqiy Python fayl obyektini fayl kutadigan funksiya yoki kutubxonaga bevosita bera olasiz.

`UploadFile` da quyidagi `async` methodlar bor. Ular içkarida `SpooledTemporaryFile` ning mos methodini çaqiradi.

* `write(data)` — faylga `data` (`str` yoki `bytes`) yozadi.
* `read(size)` — fayldan `size` (`int`) miqdorda bayt yoki belgi öqiydi.
* `seek(offset)` — fayl içida `offset` (`int`) bayt örniga ötadi.
    * Masalan, `await myfile.seek(0)` fayl boşiga qaytadi.
    * Bu `await myfile.read()` ni bir marta çaqirgandan keyin tarkibni yana öqiş kerak bölsa qöl keladi.
* `close()` — faylni yopadi.

Bu methodlar `async` bölgani uçun ularni `await` bilan çaqiring.

Masalan, `async` *path operation function* içida tarkibni quyidagiça olasiz:

```Python
contents = await myfile.read()
```

Oddiy `def` *path operation function* da esa `UploadFile.file` ga bevosita murojaat qila olasiz:

```Python
contents = myfile.file.read()
```

/// note | `async` haqida texnik tafsilotlar

`async` methodlar çaqirilganda, **FastAPI** fayl methodlarini threadpool da işga tuşiradi va natijani kutadi.

///

/// note | Starlette haqida texnik tafsilotlar

**FastAPI** dagi `UploadFile` **Starlette** ning `UploadFile` class idan bevosita meros oladi. Unga **Pydantic** va FastAPI ning boşqa qismlari bilan moslaşiş uçun zarur imkoniyatlar qöşilgan.

///

## Form data nima? { #what-is-form-data }

HTML form (`<form></form>`) odatda serverga ma’lumot yuborişda JSON dan farqli maxsus kodlaş usulini qöllaydi.

**FastAPI** ma’lumotni JSON örniga kerakli joydan öqiydi.

/// note | Texnik tafsilotlar

Faylsiz form ma’lumoti odatda `application/x-www-form-urlencoded` media type bilan kodlanadi.

Form da fayl bölsa, `multipart/form-data` işlatiladi. `File` körsatilganida **FastAPI** yuklangan faylni body ning tegişli qismidan oladi.

Bu formatlar hamda form maydonlari haqida [<abbr title="Mozilla Developer Network">MDN</abbr> ning `POST` bölimida](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods/POST) batafsil öqing.

///

/// warning | Ogohlantiriş

Bitta *path operation* da bir neçta `File` va `Form` parametrlari bölişi mumkin. Lekin ular bilan birga JSON sifatida keladigan `Body` maydonlarini e’lon qila olmaysiz: request body `application/json` örniga `multipart/form-data` bilan kodlanadi.

Bu HTTP protokolining xususiyati. **FastAPI** ham şunga amal qiladi.

///

## Fayl yuklaşni ixtiyoriy qiliş { #optional-file-upload }

Standart type annotation bilan faylni ixtiyoriy belgilang va unga `None` standart qiymatini bering:

{* ../../docs_src/request_files/tutorial001_02.py hl[9,17] *}

## `UploadFile` ga metadata qöşiş { #uploadfile-with-additional-metadata }

`UploadFile` bilan `File()` ni birga işlatib, masalan, qöşimça metadata berişingiz mumkin:

{* ../../docs_src/request_files/tutorial001_03.py hl[9,15] *}

## Bir neçta fayl yuklaş { #multiple-file-uploads }

Bir vaqtda bir neçta fayl yuklaş mumkin.

Barça fayl form data dagi bitta form maydoni nomi bilan yuboriladi.

Buning uçun `bytes` yoki `UploadFile` röyxatini e’lon qiling:

{* ../../docs_src/request_files/tutorial002.py hl[10,15] *}

E’loningizga qarab `bytes` yoki `UploadFile` obyektlaridan iborat `list` olasiz.

/// note | Texnik tafsilotlar

`from starlette.responses import HTMLResponse` deb ham yozişingiz mumkin.

**FastAPI** qulaylik uçun `starlette.responses` ni `fastapi.responses` sifatida ham taqdim etadi. Köp response class lari bevosita Starlette dan keladi.

///

### Bir neçta faylga qöşimça metadata beriş { #multiple-file-uploads-with-additional-metadata }

Avvalgidek `File()` orqali qöşimça parametrlar belgilay olasiz. Bu `UploadFile` röyxatiga ham tegişli:

{* ../../docs_src/request_files/tutorial003.py hl[11,18:20] *}

## Xulosa { #recap }

Request da form data orqali yuboriladigan fayllarni e’lon qiliş uçun `File`, `bytes` va `UploadFile` dan foydalaning.
