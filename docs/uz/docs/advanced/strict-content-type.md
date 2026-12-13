# Content-Type ni qat’iy tekşiriş { #strict-content-type-checking }

**FastAPI** odatda JSON request body uçun `Content-Type` header qiymatini qat’iy tekşiradi. Body JSON sifatida öqilişi uçun request **albatta** yaroqli `Content-Type` header bilan kelişi kerak. Masalan, `application/json`.

## CSRF xavfi { #csrf-risk }

Bu standart sozlama muayyan bir holatda **Cross-Site Request Forgery (CSRF)** hujumlaridan himoya qiladi.

Brauzer hamma request uçun ham CORS preflight tekşiruvini ötkazmaydi. Şuning uçun server quyidagilarga e’tibor berişi kerak:

* Request body haqiqatan ham tegişli `Content-Type` bilan yuborilganmi?
* Request yuboruvçining authentication ma’lumotlari tekşirilganmi?

Bu xavf ayniqsa quyidagi holatlarda muhim:

* ilova lokal kompyuterda (masalan, `localhost` manzilida) yoki içki tarmoqda işlaydi;
* ilovada authentication yöq va u ayni tarmoqdan kelgan har qanday request ga işonadi.

## Xavfga misol { #example-attack }

Faraz qiling, siz kompyuterda AI agent ni işga tuşiradigan dastur yaratdingiz.

U API ni şu manzilda taqdim etadi:

```
http://localhost:8000/v1/agents/multivac
```

Frontend ham bor:

```
http://localhost:8000
```

/// tip | Maslahat

Ikkala manzilda ham host bir xil.

///

Frontend orqali agentga sizning nomingizdan vazifa bajarişni topşira olasiz.

Ilova **lokal** işlaydi. Siz uni faqat mahalliy tarmoqdan oçiş mumkin deb hisoblab, **authentication qöşmadingiz**.

Foydalanuvçi ilovani öz kompyuteriga örnatib, işga tuşiradi.

Keyin brauzerda işonçsiz saytni oçib qolişi mumkin. Masalan:

```
https://evilhackers.example.com
```

Bunday sayt saytlararo request orqali lokal API ga murojaat qilişga urinişi mumkin:

```
http://localhost:8000/v1/agents/multivac
```

Sayt va ilovaning host nomi har xil bölsa ham, brauzerning CORS preflight tekşiruvi hamma holatda himoya bermaydi:

* Lokal ilova kimdan request kelganini tekşirmaydi.
* Body qanday formatda ekanini faqat brauzerga qarab aniqlab bölmaydi.

Natijada begona sayt lokal agentni foydalanuvçi istamagan amalni bajarişga undaşi mumkin. Masalan, sobiq rahbariga noxuş xabar yuborişga. 😅

## Oçiq internet { #open-internet }

Oçiq internetdagi ilovada faqat tarmoqqa işonib, istalgan odamga authentication siz imtiyozli request yuborişga ruxsat bermaysiz.

Internetdan körinadigan API ga brauzersiz ham murojaat qiliş mumkin. Şu sababli odatda imtiyozli endpoint lar alohida himoyalanadi.

Şunday himoya mavjud bölsa, **aynan yuqoridagi ssenariy sizga taalluqli emas**.

Bu xavf asosan ilova **lokal tarmoqda** işlaganda va **yagona himoya sifatida** faqat tarmoqqa işonilganda yuzaga keladi.

## Content-Type siz keladigan request larga ruxsat beriş { #allowing-requests-without-content-type }

`Content-Type` header yubormaydigan client larni qöllaş talab qilinsa, `strict_content_type=False` orqali qat’iy tekşiruvni öçiriş mumkin:

{* ../../docs_src/strict_content_type/tutorial001.py hl[4] *}

Bu sozlama bilan `Content-Type` siz kelgan body JSON sifatida öqiladi. FastAPI ning avvalgi versiyalari ham şunday işlagan.

/// note | Eslatma

Bu xususiyat va uni boşqariş sozlamasi FastAPI 0.132.0 da qöşilgan.

///
