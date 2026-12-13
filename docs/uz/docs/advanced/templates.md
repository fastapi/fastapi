---
render_macros: false
---

# Template bilan işlaş { #templates }

**FastAPI** bilan istalgan template engine dan foydalana olasiz.

Eng köp işlatiladiganlaridan biri Jinja2. Flask va boşqa vositalarda ham u qöllanadi.

**FastAPI** ilovasida Jinja2 ni oson sozlaş uçun Starlette taqdim etadigan yordamçi vositalar bor.

## Kerakli paketlarni örnatiş { #install-dependencies }

Loyihangizga `jinja2` qöşing:

<div class="termy">

```console
$ uv add jinja2

---> 100%
```

</div>

## `Jinja2Templates` dan foydalaniş { #using-jinja2templates }

* `Jinja2Templates` ni import qiling.
* Keyin qayta işlatadigan `templates` obyektini yarating.
* Template qaytaradigan *path operation* da `Request` parametrini e’lon qiling.
* `templates` obyekti orqali `TemplateResponse` yarating va qaytaring. Unga template nomi, request obyekti va Jinja2 template içida işlatiladigan kalit-qiymat juftliklari bilan context luğatini bering.

{* ../../docs_src/templates/tutorial001.py hl[4,11,15:18] *}

/// note | Eslatma

FastAPI 0.108.0 va Starlette 0.29.0 dan avval `name` birinçi parametr edi.

Avvalgi versiyalarda `request` obyekti ham Jinja2 ga beriladigan context luğati içida uzatilardi.

///

/// tip | Maslahat

`response_class=HTMLResponse` deb e’lon qilsangiz, hujjatlar interfeysi javob HTML ekanini körsatadi.

///

/// note | Texnik tafsilotlar

`from starlette.templating import Jinja2Templates` ham işlaydi.

**FastAPI** qulaylik uçun `starlette.templating` ni `fastapi.templating` orqali ham taqdim etadi. Mavjud response class larining aksariyati Starlette dan keladi. `Request` va `StaticFiles` ham şunday.

///

## Template yoziş { #writing-templates }

Masalan, `templates/item.html` fayliga quyidagi template ni yozing:

```jinja hl_lines="7"
{!../../docs_src/templates/templates/item.html!}
```

### Template context qiymatlari { #template-context-values }

HTML faylida mana bu parça:

```jinja
Item ID: {{ id }}
```

context sifatida uzatilgan `dict` içidagi `id` qiymatini körsatadi:

```Python
{"id": id}
```

Masalan, ID `42` bölsa, quyidagi natija çiqadi:

```html
Item ID: 42
```

### Template içida `url_for` argumentlari { #template-url-for-arguments }

Template içida `url_for()` ni işlatişingiz mumkin. U *path operation function* qabul qiladigan argumentlarni oladi.

Masalan, şu parça:

```jinja
<a href="{{ url_for('read_item', id=id) }}">
```

`read_item(id=id)` *path operation function* javob beradigan URL manziliga havola yaratadi.

`url_for()` joriy request asosida sxema va host ni ham öz içiga olgan töliq URL qaytaradi.

Ilova `https://example.com` manzilida işlayotgan bölsa va ID `42` bölsa, natija quyidagiça böladi:

```html
<a href="https://example.com/items/42">
```

### Template içida URL path { #url-paths-in-templates }

Şu saytdagi sahifalarga havola uçun `.path` atributi orqali faqat URL path qismini oling. Masalan, `templates/item_path.html` faylida:

```jinja hl_lines="4 7"
{!../../docs_src/templates/templates/item_path.html!}
```

`TemplateResponse` ga template nomini bering:

{* ../../docs_src/templates/tutorial002.py ln[14:18] hl[17] *}

Yuqoridagi misolda elementga havola quyidagi körinişga keladi:

```html
<a href="/items/42">
```

Boşidagi `/` manzil joriy sayt ildizidan hisoblanişini bildiradi.

`.path` tarkibiga sxema, host, query parameter yoki fragment kirmaydi. Boşqa host ga havola berganda töliq URL ni işlating.

/// tip | Maslahat

Ilova proxy ortida bölsa, forwarded header va `root_path` ni [Proxy ortida işlaş](behind-a-proxy.md) bölimida körsatilgandek sozlang.

///

## Template va static fayllar { #templates-and-static-files }

Template içida `url_for()` ni, masalan, `name="static"` bilan ulangan `StaticFiles` uçun işlatişingiz ham mumkin.

```jinja hl_lines="4"
{!../../docs_src/templates/templates/item.html!}
```

Bu misolda `static/styles.css` fayliga quyidagiça havola beriladi:

```CSS hl_lines="4"
{!../../docs_src/templates/static/styles.css!}
```

`StaticFiles` ulanganligi uçun **FastAPI** ilovasi CSS faylini `/static/styles.css` manzilida avtomatik taqdim etadi.

## Batafsil ma’lumot { #more-details }

Template larni test qiliş va boşqa tafsilotlar uçun [Starlette template hujjatlarini](https://starlette.dev/templates/) öqing.
