# FastAPI versiyalari haqida { #about-fastapi-versions }

**FastAPI** köplab ilova va tizimlarda allaqaçon production muhitida işlatilmoqda. Test qamrovi 100% darajasida saqlanadi. Şu bilan birga, loyiha tez rivojlanmoqda.

Yangi imkoniyatlar tez-tez qöşiladi, xatolar muntazam tuzatiladi va kod takomillaştirib boriladi.

Versiya raqami hozirça `0.x.x`. [Semantic Versioning](https://semver.org/) qoidalariga köra, bunday raqam har bir versiyada avvalgi kod bilan moslikka ta’sir qiladigan özgarişlar bölişi mumkinligini bildiradi.

**FastAPI** bilan bugunoq production ilovalarini yaratişingiz mumkin, ehtimol, allaqaçon şunday qilyapsiz. Tanlagan versiyangiz kodingizning qolgan qismi bilan töğri işlaşini tekşiriş kifoya.

## `fastapi` versiyasini belgilab qöyiş { #pin-your-fastapi-version }

Avval ilovangiz bilan töğri işlaşi ma’lum bölgan eng sönggi **FastAPI** versiyasini aniq belgilab qöying (version pinning).

Masalan, ilovangiz `0.112.0` versiyasida işlayapti, deylik.

Agar `requirements.txt` faylidan foydalansangiz, versiyani şunday yozasiz:

```txt
fastapi[standard]==0.112.0
```

Bunda faqat `0.112.0` örnatiladi.

Yoki ruxsat etilgan oraliqni körsating:

```txt
fastapi[standard]>=0.112.0,<0.113.0
```

Bu yozuv `0.112.0` dan boşlab, `0.113.0` ga yetmaydigan versiyalarga ruxsat beradi. Masalan, `0.112.2` mos keladi.

Paketlarni `uv`, Poetry, Pipenv yoki boşqa vosita bilan boşqarsangiz ham, ularda paket versiyasini belgilaş imkoni bor.

## Mavjud versiyalar { #available-versions }

Versiyalar röyxatini, jumladan eng yangisini [Release Notes](../release-notes.md) sahifasidan topasiz.

## Versiya raqamlari qanday öqiladi? { #about-versions }

Semantic Versioning qoidalariga köra, `1.0.0` gaça bölgan har qanday versiya avvalgi kodga özgartiriş kiritişni talab qilişi mumkin.

FastAPI da PATCH versiyasi xatolarni tuzatiş va moslikni saqlaydigan özgarişlar uçun işlatiladi.

/// tip | Maslahat

PATCH — oxirgi raqam. Masalan, `0.2.3` versiyasida PATCH — `3`.

///

Şuning uçun versiya oraliğini quyidagiça belgilaşingiz mumkin:

```txt
fastapi>=0.45.0,<0.46.0
```

Yangi imkoniyatlar va moslikka ta’sir qiladigan özgarişlar MINOR versiyalarda çiqadi.

/// tip | Maslahat

MINOR — örtadagi raqam. Masalan, `0.2.3` versiyasida MINOR — `2`.

///

## FastAPI versiyasini yangilaş { #upgrading-the-fastapi-versions }

Ilovangiz uçun testlar yozing.

Starlette tufayli **FastAPI** da test yoziş oson. [Testing](../tutorial/testing.md) bölimini öqing.

Testlar tayyor bölganda **FastAPI** ni yangilang. Söng testlarni işga tuşirib, kod töğri işlayotganini tekşiring.

Zarur özgartirişlarni kiritib, barça testlardan muvaffaqiyatli ötgaç, `fastapi` ning yangi versiyasini belgilab qöyişingiz mumkin.

## Starlette haqida { #about-starlette }

`starlette` versiyasini alohida belgilab qöyiş tavsiya etilmaydi.

**FastAPI** ning turli versiyalari Starlette ning öziga mos yangi versiyalaridan foydalanadi.

**FastAPI** mos versiyani özi tanlasin.

## Pydantic haqida { #about-pydantic }

Pydantic öz testlari bilan birga **FastAPI** testlarini ham işga tuşiradi. Şu tariqa Pydantic ning yangi versiyalarida (`1.0.0` dan keyin) FastAPI bilan moslik tekşiriladi.

Pydantic ning `1.0.0` dan yuqori va loyihangizda töğri işlaydigan istalgan versiyasini belgilab qöyişingiz mumkin.

Masalan:

```txt
pydantic>=2.7.0,<3.0.0
```
