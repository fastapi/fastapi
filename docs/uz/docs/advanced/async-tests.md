# Asinxron testlar { #async-tests }

**FastAPI** ilovasini `TestClient` bilan sinab körgansiz. Hozirgaça yozilgan testlar sinxron edi va `async` funksiyalardan foydalanmas edi.

Test içida asinxron funksiya işlatiş, masalan, bazaga asinxron murojaat qilişda qulay. Deylik, FastAPI ilovasiga request yuborib, backend kerakli ma’lumotni bazaga yozganini asinxron kutubxona bilan tekşirmoqçisiz.

Buni qanday bajarişni körib çiqamiz.

## pytest.mark.anyio { #pytest-mark-anyio }

Testda asinxron funksiyalarni çaqiriş uçun test funksiyasining özi ham asinxron bölişi kerak. AnyIO tarkibidagi pytest plugin yordamida bunday testlarni belgilay olasiz.

## HTTPX { #httpx }

**FastAPI** ilovasida `async def` örniga oddiy `def` funksiyalarini yozgan bölsangiz ham, ilovaning özi `async` asosida işlaydi.

Oddiy pytest testida `TestClient` asinxron ilovani `def` funksiyasi içidan çaqirişni ta’minlaydi. Ammo şu usul asinxron funksiya içida işlamaydi. Testlar asinxron bajarilganda ularning içida `TestClient` ni işlatib bölmaydi.

`TestClient` [HTTPX](https://www.python-httpx.org) asosida yaratilgan. API ni test qiliş uçun HTTPX dan bevosita foydalaniş mumkin.

## Misol { #example }

[Kattaroq ilovalar](../tutorial/bigger-applications.md) va [Test qiliş](../tutorial/testing.md) bölimlaridagi kabi sodda fayl tuzilişini olaylik:

```
.
├── app
│   ├── __init__.py
│   ├── main.py
│   └── test_main.py
```

`main.py` fayli mazmuni:

{* ../../docs_src/async_tests/app_a/main.py *}

`main.py` uçun testlar `test_main.py` fayliga yoziladi. Endi u quyidagiça körinişi mumkin:

{* ../../docs_src/async_tests/app_a/test_main.py *}

## Testni bajariş { #run-it }

Testlarni odatdagidek işga tuşiring:

<div class="termy">

```console
$ uv run pytest

---> 100%
```

</div>

## Tafsilotlar { #in-detail }

`@pytest.mark.anyio` belgisi pytest ga şu test funksiyasini asinxron çaqirişni bildiradi:

{* ../../docs_src/async_tests/app_a/test_main.py hl[7] *}

/// tip | Maslahat

Test funksiyasi bu safar `async def` bilan yozilgan. `TestClient` bilan işlaganda esa `def` yetarli edi.

///

Söng ilova uçun `AsyncClient` yaratib, `await` yordamida unga asinxron request yuboramiz.

{* ../../docs_src/async_tests/app_a/test_main.py hl[9:12] *}

Bu quyidagi qatorning vazifasini bajaradi:

```Python
response = client.get("/")
```

Avval şu qator bilan `TestClient` orqali request yuborgan edik.

/// tip | Maslahat

`AsyncClient` bilan async/await işlatyapmiz. Request endi asinxron.

///

/// warning | Ogohlantiriş

Ilovangiz lifespan hodisalariga tayansa, `AsyncClient` ularni özi işga tuşirmaydi. Buning uçun [florimondmanca/asgi-lifespan](https://github.com/florimondmanca/asgi-lifespan#usage) tarkibidagi `LifespanManager` dan foydalaning.

///

## Boşqa asinxron funksiyalarni çaqiriş { #other-asynchronous-function-calls }

Test funksiyasi endi asinxron. FastAPI ilovasiga request yuborişdan taşqari, unda boşqa `async` funksiyalarni ham odatdagidek çaqira olasiz va natijasini `await` bilan kutasiz.

/// tip | Maslahat

Asinxron funksiyani testga qöşganda, masalan, [MongoDB MotorClient](https://stackoverflow.com/questions/41584243/runtimeerror-task-attached-to-a-different-loop) bilan işlaganda `RuntimeError: Task attached to a different loop` xatosi çiqsa, event loop talab qiladigan obyektlarni faqat asinxron funksiya içida yarating. Masalan, `@app.on_event("startup")` callback içida.

///
