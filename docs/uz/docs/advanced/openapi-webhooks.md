# OpenAPI webhook { #openapi-webhooks }

Ba’zan API **foydalanuvçilariga** ilovangiz *ularning* ilovasiga ma’lumot yuborişi mumkinligini bildiriş kerak. Odatda maqsad — biror **voqea** yuz berganidan **xabardor qiliş**.

Odatda foydalanuvçi sizning API manzilingizga request yuboradi. Bu holatda esa **sizning API** (yoki ilovangiz) **ularning tizimiga**, ya’ni API yoki ilovasiga **request yuboradi**.

Bunday xabarnoma odatda **webhook** deyiladi.

## Webhook qanday işlaydi? { #webhooks-steps }

Avval **siz** kodingizda yuboriladigan xabarning tarkibini — **request body** ni belgilaysiz.

Ilova bu request yoki voqea xabarlarini **qaçon** yuborişini ham siz belgilaysiz.

**Foydalanuvçilar** esa request larni qabul qiladigan **URL** manzilini körsatadi. Masalan, uni web boşqaruv panelida kiritişi mumkin.

Webhook manzillarini röyxatdan ötkaziş va request yuboriş **mantiği** sizga boğliq. Buni **öz kodingizda** ehtiyojingizga mos yozasiz.

## Webhook ni **FastAPI** va OpenAPI bilan hujjatlaştiriş { #documenting-webhooks-with-fastapi-and-openapi }

**FastAPI** va OpenAPI yordamida webhook nomini, ilova qöllaydigan HTTP operation turlarini (masalan, `POST` yoki `PUT`) va yuboriladigan **request body** tarkibini belgilaysiz.

Bu foydalanuvçilarga **webhook** request larini qabul qiliş uçun **öz API sini yaratişni** osonlaştiradi. Hatto API kodining bir qismini avtomatik yaratişlari ham mumkin.

/// note | Eslatma

Webhook OpenAPI 3.1.0 va undan keyingi versiyalarda mavjud. FastAPI uni `0.99.0` dan boşlab qöllab-quvvatlaydi.

///

## Webhook bilan işlaydigan ilova { #an-app-with-webhooks }

**FastAPI** ilovasida *webhook* larni e’lon qiliş uçun `webhooks` atributi bor. Uni *path operation* kabi işlatasiz. Masalan, `@app.webhooks.post()` deb yoziş mumkin.

{* ../../docs_src/openapi_webhooks/tutorial001.py hl[9:12,15:20] *}

E’lon qilingan webhook **OpenAPI** schema va **interaktiv hujjatlarda** körinadi.

/// note | Eslatma

`app.webhooks` aslida `APIRouter` obyektidir. Ilovani bir neçta faylga ajratganda ham öşa tipdan foydalanasiz.

///

Webhook e’lonida `/items/` kabi *path* berilmaydi. Uzatiladigan matn webhook **identifikatori**, ya’ni voqea nomidir. Masalan, `@app.webhooks.post("new-subscription")` da webhook nomi `new-subscription`.

Sababi — webhook request qaysi **URL path** ga borişini **foydalanuvçilaringiz** boşqa yöl bilan, masalan, web panelda belgilaydi.

### Hujjatlarni tekşiriş { #check-the-docs }

Ilovani işga tuşiring va [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilini oçing.

Hujjatlarda odatdagi *path operation* lar bilan birga **webhook** lar ham körinadi:

<img src="/img/tutorial/openapi-webhooks/image01.png">
