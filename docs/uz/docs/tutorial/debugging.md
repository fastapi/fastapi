# Debugging { #debugging }

Kod muharriringizdagi debugger ni ilovaga ulaşingiz mumkin. Quyida Visual Studio Code va PyCharm misollarini körib çiqamiz.

## `uvicorn` ni çaqiriş { #call-uvicorn }

FastAPI ilovangizda `uvicorn` ni import qiling va bevosita işga tuşiring:

{* ../../docs_src/debugging/tutorial001.py hl[1,15] *}

### `__name__ == "__main__"` haqida { #about-name-main }

`__name__ == "__main__"` şarti faylni quyidagiça bevosita işga tuşirganda muayyan kod bajarilişini ta’minlaydi:

<div class="termy">

```console
$ uv run python myapp.py
```

</div>

Boşqa fayl uni quyidagidek import qilsa, şu kod bajarilmaydi:

```Python
from myapp import app
```

#### Batafsil { #more-details }

Aytaylik, faylingiz `myapp.py` deb nomlangan.

Uni quyidagiça işga tuşirsangiz:

<div class="termy">

```console
$ uv run python myapp.py
```

</div>

Python avtomatik yaratadigan `__name__` özgaruvçisining qiymati `"__main__"` böladi.

Demak, quyidagi qism:

```Python
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

bajariladi.

---

Modulni (faylni) import qilganingizda esa bunday bölmaydi.

Masalan, `importer.py` faylida quyidagi kod bölsa:

```Python
from myapp import app

# Some more code
```

`myapp.py` içidagi `__name__` özgaruvçisining qiymati `"__main__"` bölmaydi.

Şuning uçun quyidagi qator:

```Python
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

bajarilmaydi.

/// note | Eslatma

Tafsilotlar [Python rasmiy hujjatlarida](https://docs.python.org/3/library/__main__.html) berilgan.

///

## Kodni debugger bilan işga tuşiriş { #run-your-code-with-your-debugger }

Uvicorn serverni bevosita kodingizdan işga tuşirganingiz uçun Python dasturini (FastAPI ilovasini) debugger içidan çaqira olasiz.

---

Masalan, Visual Studio Code da quyidagilarni bajaring:

* “Debug” panelini oçing.
* “Add configuration...” ni bosing.
* “Python” ni tanlang.
* Debugger ni “`Python: Current File (Integrated Terminal)`” bilan işga tuşiring.

Şunda server **FastAPI** kodingiz bilan işga tuşadi va belgilangan breakpointlarda töxtaydi.

Masalan, ekranda şunday körinadi:

<img src="/img/tutorial/debugging/image01.png">

---

PyCharm dan foydalansangiz:

* “Run” menyusini oçing.
* “Debug...” ni tanlang.
* Kontekst menyusi oçiladi.
* Debug qiliş uçun faylni tanlang (bu misolda `main.py`).

Şunda server **FastAPI** kodingiz bilan işga tuşadi va belgilangan breakpointlarda töxtaydi.

Masalan, ekranda şunday körinadi:

<img src="/img/tutorial/debugging/image02.png">
