# Test yoziş { #testing }

[Starlette](https://starlette.dev/testclient/) yordamida **FastAPI** ilovalarini test qiliş qulay.

Test client [HTTPX](https://www.python-httpx.org) ga asoslangan. HTTPX esa Requests uslubida yaratilgan, şuning uçun uning interfeysi sizga taniş bölişi mumkin.

U orqali **FastAPI** bilan bevosita [pytest](https://docs.pytest.org/) dan foydalana olasiz.

## `TestClient` dan foydalaniş { #using-testclient }

/// note | Eslatma

`TestClient` ni işlatiş uçun avval [`httpx`](https://www.python-httpx.org) ni örnating.

Uni loyihangizga qöşing:

```console
$ uv add httpx
```

///

`TestClient` ni import qiling.

**FastAPI** ilovangizni argument sifatida berib, `TestClient` yarating.

Nomi `test_` bilan boşlanadigan funksiyalar yozing. Bu `pytest` ning odatiy qoidasi.

`TestClient` obyektini `httpx` bilan işlagandek işlating.

Tekşirmoqçi bölgan Python ifodalari uçun oddiy `assert` yozing. Bu ham `pytest` ning odatiy usuli.

{* ../../docs_src/app_testing/tutorial001.py hl[2,12,15:18] *}

/// tip | Maslahat

Test funksiyalari `async def` emas, oddiy `def` bilan yozilganiga e’tibor bering.

Client methodlari ham `await` siz oddiy çaqiriladi.

Şunda qöşimça sozlamalarsiz bevosita `pytest` dan foydalana olasiz.

///

/// note | Texnik tafsilotlar

`from starlette.testclient import TestClient` deb ham yoziş mumkin.

`starlette.testclient` bevosita Starlette dan keladi. **FastAPI** qulaylik uçun uni `fastapi.testclient` orqali ham taqdim etadi.

///

/// tip | Maslahat

Testda FastAPI ilovasiga request yuborişdan taşqari `async` funksiyalarni ham çaqirmoqçi bölsangiz (masalan, asinxron baza funksiyalarini), çuqurlaştirilgan qöllanmadagi [Async testlar](../advanced/async-tests.md) bölimiga qarang.

///

## Testlarni alohida faylga yoziş { #separating-tests }

Haqiqiy loyihada testlar odatda alohida faylda saqlanadi.

**FastAPI** ilovangizning özi ham bir neçta fayl yoki moduldan iborat bölişi mumkin.

### **FastAPI** ilova fayli { #fastapi-app-file }

Deylik, fayllaringiz [Kattaroq ilovalar](bigger-applications.md) bölimidagidek joylaşgan:

```
.
├── app
│   ├── __init__.py
│   └── main.py
```

**FastAPI** ilovasi `main.py` faylida:


{* ../../docs_src/app_testing/app_a/main.py *}

### Test fayli { #testing-file }

Testlarni `test_main.py` fayliga yoza olasiz. Uni öşa Python paketiga (`__init__.py` fayli bor katalogga) joylaştiring:

``` hl_lines="5"
.
├── app
│   ├── __init__.py
│   ├── main.py
│   └── test_main.py
```

Fayllar bitta paketda bölgani uçun nisbiy import orqali `main` modulidan (`main.py`) `app` obyektini oliş mumkin:

{* ../../docs_src/app_testing/app_a/test_main.py hl[3] *}


Test kodi esa avvalgidek qoladi.

## Kengaytirilgan test misoli { #testing-extended-example }

Endi misolni kengaytirib, ilovaning turli qismlarini qanday sinab körişni körib çiqamiz.

### Kengaytirilgan **FastAPI** ilova fayli { #extended-fastapi-app-file }

Fayl tuzilişi avvalgidek:

```
.
├── app
│   ├── __init__.py
│   ├── main.py
│   └── test_main.py
```

Endi **FastAPI** ilovasi joylaşgan `main.py` faylida qöşimça **path operation** lar bor deb olaylik.

Unda xato qaytarişi mumkin bölgan `GET` operation bor.

`POST` operation esa bir neça xil xato qaytarişi mumkin.

Ikkala *path operation* ham `X-Token` header ni talab qiladi.

{* ../../docs_src/app_testing/app_b/main.py *}

### Kengaytirilgan test fayli { #extended-testing-file }

Endi `test_main.py` faylini qöşimça testlar bilan yangilang:

{* ../../docs_src/app_testing/app_b/test_main.py *}


Request tarkibida ma’lumot yuboriş usulini bilmasangiz, buning `httpx` da qanday qilinişini qidirib köring. HTTPX Requests dizayniga asoslangani uçun hatto `requests` misollari ham qöl kelişi mumkin.

Topgan usulingizni testda tatbiq etasiz.

Masalan:

* *Path* yoki *query* parametrini URL manzilining öziga qöşing.
* JSON body yuboriş uçun `json` parametriga Python obyektini (masalan, `dict`) bering.
* JSON örniga *form data* yuboriş kerak bölsa, `data` parametridan foydalaning.
* *Header* larni `headers` parametriga `dict` sifatida bering.
* *Cookie* larni ham `cookies` parametriga `dict` körinişida bering.

`httpx` yoki `TestClient` orqali backend ga ma’lumot yuboriş haqida [HTTPX hujjatlarida](https://www.python-httpx.org) batafsil öqing.

/// note | Eslatma

`TestClient` JSON ga aylantirişi mumkin bölgan ma’lumotni qabul qiladi. Pydantic modelini unga bevosita berib bölmaydi.

Testdagi Pydantic modelini ilovaga yuboriş uçun [JSON compatible encoder](encoder.md) bölimidagi `jsonable_encoder` dan foydalanişingiz mumkin.

///

## Testlarni işga tuşiriş { #run-it }

Endi `pytest` ni örnating.

Uni loyihangizga qöşing:

<div class="termy">

```console
$ uv add pytest

---> 100%
```

</div>

U test fayllari va testlarni özi topadi, ularni bajaradi va natijani körsatadi.

Testlarni şu buyruq bilan işga tuşiring:

<div class="termy">

```console
$ uv run pytest

================ test session starts ================
platform linux -- Python 3.6.9, pytest-5.3.5, py-1.8.1, pluggy-0.13.1
rootdir: /home/user/code/superawesome-cli/app
plugins: forked-1.1.3, xdist-1.31.0, cov-2.8.1
collected 6 items

---> 100%

test_main.py <span style="color: green; white-space: pre;">......                            [100%]</span>

<span style="color: green;">================= 1 passed in 0.03s =================</span>
```

</div>
