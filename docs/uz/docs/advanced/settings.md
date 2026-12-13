# Sozlamalar va environment variable { #settings-and-environment-variables }

Ilovaga köp hollarda taşqaridan beriladigan sozlamalar kerak böladi. Masalan, maxfiy kalitlar, ma’lumotlar bazasiga ulaniş yoki elektron poçta xizmatiga kiriş uçun kerakli ma’lumotlar.

Baza URL manzili kabi sozlamalar özgarib turişi mumkin. Maxfiy kalitlar kabi ayrim qiymatlarni esa sir saqlaş kerak.

Şu sababli sozlamalar odatda environment variable orqali beriladi va ilova ularni öqib oladi.

**Environment variable** (qisqaça **env var**) — Python kodidan taşqarida, operatsion tizim muhitida saqlanadigan qiymat. Uni ilovangiz va boşqa dasturlar öqiy oladi.

Buyruqni bajarayotganingizda şu buyruq uçun environment variable belgilay olasiz. Quyida turli platformalar uçun misollar keltirilgan.

/// tip | Maslahat

Environment variable qanday işlaşini batafsil örganiş uçun [environment variable haqidagi qöllanmani](https://tiangolo.com/guides/environment-variables/) öqing.

///

## Tiplar va validation { #types-and-validation }

Environment variable qiymatlari faqat matn körinişida böladi. Ular Python dan taşqarida saqlanadi va boşqa dasturlar bilan ham, Linux, Windows va macOS kabi turli operatsion tizimlar bilan ham mos kelişi kerak.

Şuning uçun Python environment variable dan qiymat öqiganda `str` oladi. Uni boşqa tipga ötkaziş yoki talablarga mosligini tekşiriş kodda bajariladi.

## Pydantic `Settings` { #pydantic-settings }

Pydantic environment variable orqali keladigan sozlamalar bilan işlaş uçun [Pydantic Settings](https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/) vositasini taqdim etadi.

### `pydantic-settings` ni örnatiş { #install-pydantic-settings }

Loyihangizga `pydantic-settings` paketini qöşing:

<div class="termy">

```console
$ uv add pydantic-settings
---> 100%
```

</div>

FastAPI ni `all` qöşimça paketlari bilan örnatsangiz, `pydantic-settings` ham örnatiladi:

<div class="termy">

```console
$ uv add "fastapi[all]"
---> 100%
```

</div>

### `Settings` obyektini yaratiş { #create-the-settings-object }

Pydantic modelini yaratgandagi kabi, `BaseSettings` ni import qiling va undan meros oladigan class yarating.

Pydantic modelidagi kabi class atributlarining tiplarini type annotation orqali körsating. Kerak bölsa, standart qiymatlarni ham bering.

Pydantic modellari uçun mavjud validation vositalarining barçasidan foydalana olasiz. Masalan, turli ma’lumot tiplarini belgilaş yoki `Field()` yordamida qöşimça talablar qöyiş mumkin.

{* ../../docs_src/settings/tutorial001.py hl[2,5:8,11] *}

/// tip | Maslahat

Loyihangizga darhol köçirib işlatadigan namuna kerak bölsa, quyidagi eng oxirgi misolni oling.

///

`Settings` class idan obyekt yaratganingizda (misolimizda u `settings` deb nomlangan), Pydantic environment variable nomlarini öqişda katta-kiçik harflarni farqlamaydi. Masalan, `APP_NAME` qiymati `app_name` atributiga olinadi.

Keyin Pydantic qiymatlarni körsatilgan tiplarga ötkazadi va tekşiradi. Demak, `settings` obyektida ma’lumotlar siz e’lon qilgan tipda böladi. Masalan, `items_per_user` qiymati `int` böladi.

### `settings` obyektidan foydalaniş { #use-the-settings }

Endi ilovangizda yangi `settings` obyektidan foydalana olasiz:

{* ../../docs_src/settings/tutorial001.py hl[18:20] *}

### Serverni işga tuşiriş { #run-the-server }

Serverni işga tuşirişda sozlamalarni environment variable orqali bering. Masalan, `ADMIN_EMAIL` va `APP_NAME` qiymatlarini quyidagiça belgilang:

//// tab | Linux, macOS, Windows Bash

<div class="termy">

```console
$ ADMIN_EMAIL="deadpool@example.com" APP_NAME="ChimichangApp" uv run fastapi run main.py

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

////

//// tab | Windows PowerShell

<div class="termy">

```console
$ $Env:ADMIN_EMAIL = "deadpool@example.com"
$ $Env:APP_NAME = "ChimichangApp"
$ uv run fastapi run main.py

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

////

/// tip | Maslahat

Bash da bir buyruq uçun bir neçta environment variable bermoqçi bölsangiz, ularni böş joy bilan ajratib, barçasini buyruqdan oldin yozing.

///

Natijada `admin_email` qiymati `"deadpool@example.com"` böladi.

`app_name` esa `"ChimichangApp"` qiymatini oladi.

`items_per_user` uçun standart qiymat `50` saqlanadi.

## Sozlamalarni alohida modulga joylaştiriş { #settings-in-another-module }

[Katta ilovalarni bir neçta faylga ajratiş](../tutorial/bigger-applications.md) bölimidagi kabi sozlamalarni ham alohida modulga joylaştirişingiz mumkin.

Masalan, `config.py` fayliga quyidagilarni yozing:

{* ../../docs_src/settings/app01/config.py *}

Keyin undan `main.py` faylida foydalaning:

{* ../../docs_src/settings/app01/main.py hl[3,11:13] *}

/// tip | Maslahat

[Katta ilovalarni bir neçta faylga ajratiş](../tutorial/bigger-applications.md) bölimida körganingizdek, `__init__.py` fayli ham kerak böladi.

///

## Sozlamalarni dependency orqali beriş { #settings-in-a-dependency }

Ba’zan ilovaning turli qismlarida bitta global `settings` obyektiga murojaat qilişdan köra, sozlamalarni dependency orqali olgan qulay.

Bu ayniqsa testlarda qöl keladi. Dependency ni test uçun kerakli sozlamalarni qaytaradigan funksiya bilan osongina almaştirasiz.

### Sozlamalar fayli { #the-config-file }

Oldingi misolni davom ettirib, `config.py` faylini quyidagiça yoziş mumkin:

{* ../../docs_src/settings/app02/config.py hl[10] *}

E’tibor bering, bu safar `settings = Settings()` deb, standart obyektni oldindan yaratmaymiz.

### Ilovaning asosiy fayli { #the-main-app-file }

Endi `config.Settings()` yordamida yangi obyekt yaratib, uni qaytaradigan dependency yozamiz.

{* ../../docs_src/settings/app02/main.py hl[6,12:13] *}

/// tip | Maslahat

`@lru_cache` qanday işlaşini quyida körib çiqamiz.

Hozirça `get_settings()` ni oddiy funksiya sifatida tasavvur qiling.

///

Endi *path operation function* da uni dependency sifatida körsatib, qayerda kerak bölsa, öşa yerda sozlamalardan foydalanamiz.

{* ../../docs_src/settings/app02/main.py hl[17,19:21] *}

### Sozlamalar bilan test yoziş { #settings-and-testing }

Testda boşqa sozlamalar obyektini beriş uçun `get_settings` funksiyasiga dependency override yozing:

{* ../../docs_src/settings/app02/test_main.py hl[9:10,13,21] *}

Bu dependency override yangi `Settings` obyektini yaratganda `admin_email` ga boşqa qiymat beradi va şu obyektni qaytaradi.

Testda aynan şu qiymat işlatilayotganini tekşiriş mumkin.

## `.env` faylini öqiş { #reading-a-env-file }

Sozlamalar köp bölsa, tez-tez özgarsa yoki muhitga qarab farqlansa, ularni bir faylga jamlaş qulay. Ilova fayldagi qiymatlarni environment variable kabi öqiydi.

Odatda bunday fayl `.env` deb nomlanadi. Uni “dotenv” fayli deb ham ataşadi.

/// tip | Maslahat

Linux va macOS kabi Unix turkumidagi tizimlarda nomi nuqta (`.`) bilan boşlanadigan fayl yaşirin hisoblanadi.

Dotenv fayliga boşqa nom ham berişingiz mumkin.

///

Pydantic bunday fayllarni qöşimça kutubxona yordamida öqiydi. Tafsilotlar [Pydantic Settings ning dotenv haqidagi bölimida](https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/#dotenv-env-support) berilgan.

/// tip | Maslahat

Buning uçun `uv add python-dotenv` buyruği bilan loyihaga `python-dotenv` paketini qöşing.

///

### `.env` fayli { #the-env-file }

Masalan, `.env` fayliga quyidagilarni yozing:

```bash
ADMIN_EMAIL="deadpool@example.com"
APP_NAME="ChimichangApp"
```

### Sozlamalarni `.env` faylidan öqiş { #read-settings-from-env }

Keyin `config.py` faylini yangilang:

{* ../../docs_src/settings/app03/config.py hl[9] *}

/// tip | Maslahat

`model_config` atributi faqat Pydantic ning özini sozlaş uçun işlatiladi. Bu haqda [Pydantic sozlamalari](https://pydantic.dev/docs/validation/latest/concepts/config/) bölimida batafsil öqişingiz mumkin.

///

Bu yerda Pydantic `Settings` class i içidagi `env_file` sozlamasiga öqiladigan dotenv faylining nomini beramiz.

### `lru_cache` bilan `Settings` obyektini bir marta yaratiş { #creating-the-settings-only-once-with-lru-cache }

Diskdan fayl öqiş odatda nisbatan sekin amal. Uni bir marta öqib, keyingi request larda tayyor sozlamalar obyektidan qayta foydalaniş qulay.

Lekin har safar quyidagi ifoda bajarilganda:

```Python
Settings()
```

yangi `Settings` obyekti yaratiladi va `.env` fayli qaytadan öqiladi.

Agar dependency funksiyasi şu körinişda bölsa:

```Python
def get_settings():
    return Settings()
```

har bir request uçun obyekt yangidan yaratiladi va `.env` fayli yana öqiladi. ⚠️

Funksiya ustiga `@lru_cache` decorator ini qöysak, `Settings` obyekti faqat birinçi çaqiruvda yaratiladi. ✔️

{* ../../docs_src/settings/app03/main.py hl[1,11] *}

Keyingi request larda dependency orqali `get_settings()` çaqirilganda uning kodi takroran bajarilmaydi va yangi `Settings` yaratilmaydi. Har safar birinçi çaqiruvda yaratilgan obyekt qaytadi.

#### `lru_cache` qanday işlaydi? { #lru-cache-technical-details }

`@lru_cache` funksiya qaytargan qiymatni saqlab qoladi. Argumentlar takrorlanganda öşa qiymat qaytariladi va funksiya kodi qayta bajarilmaydi.

Ya’ni argumentlarning har bir alohida birikmasi uçun funksiya bir marta bajariladi. Keyin aynan öşa argumentlar bilan çaqirilsa, avval olingan natija qaytadi.

Masalan, quyidagi funksiyani olaylik:

```Python
@lru_cache
def say_hi(name: str, salutation: str = "Ms."):
    return f"Hello {salutation} {name}"
```

Dastur uni quyidagi tartibda çaqirişi mumkin:

```mermaid
sequenceDiagram

participant code as Code
participant function as say_hi()
participant execute as Execute function

    rect rgba(0, 255, 0, .1)
        code ->> function: say_hi(name="Camila")
        function ->> execute: execute function code
        execute ->> code: return the result
    end

    rect rgba(0, 255, 255, .1)
        code ->> function: say_hi(name="Camila")
        function ->> code: return stored result
    end

    rect rgba(0, 255, 0, .1)
        code ->> function: say_hi(name="Rick")
        function ->> execute: execute function code
        execute ->> code: return the result
    end

    rect rgba(0, 255, 0, .1)
        code ->> function: say_hi(name="Rick", salutation="Mr.")
        function ->> execute: execute function code
        execute ->> code: return the result
    end

    rect rgba(0, 255, 255, .1)
        code ->> function: say_hi(name="Rick")
        function ->> code: return stored result
    end

    rect rgba(0, 255, 255, .1)
        code ->> function: say_hi(name="Camila")
        function ->> code: return stored result
    end
```

Misolimizdagi `get_settings()` umuman argument olmaydi. Şuning uçun keyingi çaqiruvlarda doim öşa qiymat qaytadi.

Şu jihatdan u global özgaruvçiga öxşaydi. Qiymatni dependency funksiya orqali olganimiz uçun uni testlarda oson almaştiramiz.

`@lru_cache` Python standart kutubxonasidagi `functools` moduliga kiradi. Batafsil ma’lumotni [Python ning `@lru_cache` haqidagi hujjatlaridan](https://docs.python.org/3/library/functools.html#functools.lru_cache) topasiz.

## Xulosa { #recap }

Pydantic Settings orqali ilova sozlamalarini Pydantic modellarining tip va validation imkoniyatlari bilan birga boşqarişingiz mumkin.

* Sozlamalarni dependency orqali beriş test yozişni soddalaştiradi.
* Sozlamalarni `.env` faylidan öqiş mumkin.
* `@lru_cache` har bir request da dotenv faylini qayta öqişning oldini oladi. Testlarda esa sozlamalarni almaştiriş imkoniyati saqlanib qoladi.
