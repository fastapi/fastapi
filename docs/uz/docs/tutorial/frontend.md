# Frontend { #frontend }

Statik frontend ilovasini `app.frontend()` (yoki `router.frontend()`) orqali tarqatiş mumkin.

Bu React va Vite, TanStack Router, Astro, Vue, Svelte, Angular yoki Solid kabi statik fayl yaratadigan vositalar uçun qulay.

Bunday vositalarda odatda frontend ni yiğadigan (build) bosqiç bor. Misol uçun:

```bash
npm run build
```

Natijada frontend fayllari `./dist/` kabi katalogda hosil böladi.

`app.frontend()` öşa katalogni frontend framework kutgan qoidalar asosida tarqatadi.

**FastAPI** avval *path operation* larni tekşiradi. Faqat mos route topilmasa frontend fayllarini qidiradi. Şuning uçun API avvalgidek işlaydi.

## Frontend fayllarini tarqatiş { #serve-a-frontend }

Masalan, `npm run build` bilan frontend ni yiğing va yaratilgan fayllarni `dist` kabi katalogga joylaştiring.

Loyiha tuzilişi quyidagiça bölişi mumkin:

```text
.
├── pyproject.toml
├── app
│   ├── __init__.py
│   └── main.py
└── dist
    ├── index.html
    └── assets
        └── app.js
```

Endi uni `app.frontend()` orqali tarqating:

{* ../../docs_src/frontend/tutorial001.py hl[5] *}

Şunda `/assets/app.js` manziliga kelgan request uçun `dist/assets/app.js` fayli yuboriladi.

Ayni manzilga **FastAPI** *path operation* ham berilgan bölsa, *path operation* ustun keladi.

## Client-side routing { #client-side-routing }

Köp frontend ilovalar, jumladan **single-page app** (SPA) lar client-side routing dan foydalanadi. Masalan, `/dashboard/settings` haqiqiy fayl bölmasligi mumkin: bu manzilni framework özi talqin qiladi.

Manzil ilova içidagi havola orqali emas, bevosita oçilsa ham, backend `index.html` ni yuborişi kerak. Şunda frontend framework client-side routing ni bajaradi.

Buning uçun `fallback="index.html"` dan foydalaning:

{* ../../docs_src/frontend/tutorial002.py hl[5] *}

**FastAPI** bu fallback ni faqat HTML ni `Accept: text/html` yoki `Accept: application/xhtml+xml` orqali aniq qabul qiladigan `GET` va `HEAD` request lar uçun qöllaydi. Brauzer sahifa oçganda odatda şunday request yuboradi. Topilmagan JavaScript, CSS yoki rasm fayli uçun esa `404` qaytadi.

Faqat frontend fallback ga mos kelgan manzilga `POST` yoki `PUT` kabi boşqa method bilan murojaat qilinsa ham `404` qaytadi. Odatiy **FastAPI** *path operation* lari frontend route laridan ustun turadi.

/// tip | Maslahat

Standart qiymat `fallback="auto"`. Köpinça `fallback` ni alohida körsatiş şart emas. Tafsilotlar quyida.

///

React va TanStack Router, Vue, Angular, SvelteKit yoki Solid kabi client-side routing qöllaydigan frontend uçun odatda aynan şu kerak.

## Maxsus 404 sahifasi { #custom-404-page }

Mavjud bölmagan frontend manzillari uçun statik `404.html` ni ham körsatiş mumkin:

{* ../../docs_src/frontend/tutorial003.py hl[5] *}

Bunda response status code `404` bölib qoladi.

Bu sozlamada **FastAPI** topilmagan manzil uçun `index.html` örniga `404.html` faylini qaytaradi.

/// tip | Maslahat

Standart `fallback="auto"` sozlamasi `404.html` faylini topsa, undan avtomatik fallback sifatida foydalanadi.

Şuning uçun odatda `fallback` argumentini berişning hojati yöq.

///

Bu har bir sahifa uçun statik HTML fayl yaratadigan Astro kabi vositalarga mos keladi.

## Avtomatik fallback { #fallback-auto }

`app.frontend()` odatda `fallback="auto"` ni qöllaydi.

Frontend katalogida `404.html` mavjud bölsa, topilmagan manzillar uçun şu fayl `404` kodi bilan qaytadi.

Aks holda katalogda `index.html` bölsa, brauzerda oçilayotgan noma’lum manzillar uçun `index.html` qaytadi. Client-side routing bilan işlaydigan köp ilovalar şuni kutadi.

Demak, köpinça `fallback` argumentini körsatmay, `app.frontend("/", directory="dist")` deb yoziş kifoya.

{* ../../docs_src/frontend/tutorial001.py hl[5] *}

## Fallback ni öçiriş { #disable-fallback }

Topilmagan frontend manzili uçun alohida fayl yubormaslik uçun `fallback=None` ni bering:

{* ../../docs_src/frontend/tutorial005.py hl[5] *}

Şunda odatiy `404` javobi qaytadi.

## Katalogni tekşiriş { #check-directory }

`app.frontend()` odatda `check_dir="auto"` bilan işlaydi.

`FASTAPI_ENV` environment variable qiymati `development` bölsa, frontend build katalogi yöqligida **FastAPI** faqat ogohlantiradi. [`fastapi dev` buyruği](https://github.com/fastapi/fastapi-cli#fastapi-dev) bu qiymat hali berilmagan bölsa, uni özi örnatadi. Şu tariqa development paytida backend ni frontend yiğilişi yoki işga tuşişidan oldin boşlaş mumkin.

Boşqa muhitda **FastAPI** ilovani yaratişda xato çiqaradi. Bu frontend fayllarisiz ilovani deploy qilişdan oldin sozlama xatosini payqaşga yordam beradi.

Ilova yaratilganda katalogni har doim tekşiriş uçun `check_dir=True` ni bering.

Frontend fayllari keyinroq (masalan, ilova obyekti yaratilgandan söng alohida build bosqiçida) hosil bölganda `check_dir=False` ni işlating:

{* ../../docs_src/frontend/tutorial006.py hl[5] *}

`check_dir=False` bölsa, **FastAPI** ilova yaratilganda katalogni tekşirmaydi. Request kelganda ham katalog mavjud bölmasa, öşanda xato çiqadi.

## `APIRouter` bilan işlatiş { #use-it-with-apirouter }

Frontend fayllarini `APIRouter` ga ham qöşib, ilovaga ma’lum prefiks bilan ulaysiz:

{* ../../docs_src/frontend/tutorial004.py hl[6,7] *}

Misolda frontend manzillari `/app` ostida tarqatiladi.

Ilovadagi odatiy *path operation* lar, jumladan boşqa router lardagilari ham ustunlikni saqlab qoladi.

## Dependency va middleware { #dependencies-and-middleware }

Frontend response odatiy **FastAPI** ilovasi içida yaratiladi. Demak, HTTP middleware unga ham ta’sir qiladi.

Ilova, `APIRouter` va `include_router()` dependency lari frontend response ga ham tegişli. Masalan, frontend ni cookie authentication bilan himoyalaş mumkin.

Odatiy *path operation* dagi kabi, dependency response header larini özgartirişi va background task qöşişi ham mumkin.

## Faqat statik build fayllari { #static-build-output-only }

`app.frontend()` frontend build avval yaratgan fayllarni tarqatadi.

U server-side rendering bajarmaydi. Bu usul har bir request ga serverda dinamik sahifa yaratişni talab qiladigan frameworklar uçun emas, statik fayl yaratadigan frontend lar uçun möljallangan.
