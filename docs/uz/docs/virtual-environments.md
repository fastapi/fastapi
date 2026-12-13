# Virtual environment { #virtual-environments }

Python loyihalari bilan işlaganda har bir loyihaga örnatilgan paketlarni boşqalaridan ajratib turiş uçun **virtual environment** dan foydalaning.

FastAPI loyihasini, uning dependency larini va virtual environment ni boşqariş uçun [uv](https://docs.astral.sh/uv/) ni tavsiya qilaman.

## Loyiha yaratiş { #create-a-project }

[Rasmiy örnatiş qöllanmasi](https://docs.astral.sh/uv/getting-started/installation/) orqali `uv` ni örnating, söng loyiha yarating:

<div class="termy">

```console
$ uv init awesome-project --bare
$ cd awesome-project
$ uv add "fastapi[standard]"
```

</div>

`uv` loyiha uçun virtual environment ni avtomatik yaratadi. Uni özingiz yaratişingiz yoki faollaştirişingiz şart emas.

Buyruqlarni loyiha muhitida bajariş uçun `uv run` dan foydalaning. Masalan:

<div class="termy">

```console
$ uv run fastapi dev
```

</div>

## Batafsil { #learn-more }

[Virtual environment qöllanmasida](https://tiangolo.com/guides/virtual-environments/) uning qanday işlaşi, muhitni faollaştiriş va muqobil usul sifatida `python -m venv` hamda `pip` bilan işlaş tuşuntirilgan.
