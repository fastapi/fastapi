# Benchmark natijalari { #benchmarks }

Mustaqil TechEmpower sinovlarida Uvicorn bilan işlaydigan **FastAPI** ilovalari [eng tezkor Python frameworklari qatoridan joy olgan](https://www.techempower.com/benchmarks/#section=test&runid=7464e520-0dc2-473d-bd34-dbdfd7e85911&hw=ph&test=query&l=zijzen-7). Ulardan faqat FastAPI ning özi tayanadigan Starlette va Uvicorn oldinda.

Benchmark natijalari va taqqoslaşlarni körib çiqayotganda quyidagilarni hisobga oling.

## Benchmark va tezlik { #benchmarks-and-speed }

Benchmark jadvallarida turli vazifalarni bajaradigan vositalar köpinça bir qatorda soliştiriladi.

Masalan, Uvicorn, Starlette va FastAPI ni boşqa köplab vositalar bilan bitta jadvalda körasiz.

Vosita qançalik sodda masalani yeçsa, tezlik körsatkiçi şunçalik yuqori böladi. Aksariyat benchmarklarda uning qöşimça imkoniyatlari sinalmaydi.

Ularning özaro boğliqligi quyidagiça:

* **Uvicorn** — ASGI server.
    * **Starlette** — Uvicorn bilan işlaydigan web microframework.
        * **FastAPI** — Starlette ga asoslangan API microframework. API yaratiş uçun data validation kabi qöşimça imkoniyatlarga ega.

* **Uvicorn**:
    * Serverdan taşqari qöşimça kod deyarli bölmagani uçun eng yuqori natija unda böladi.
    * Odatda butun ilovani bevosita Uvicorn asosida yozmaysiz. Aks holda Starlette (yoki **FastAPI**) bajaradigan işlarning deyarli barçasini öz kodingizda bajarişga töğri keladi. Natijada ilova taxminan framework bilan işlagandagiça resurs sarflaydi. Framework esa yoziladigan kodni va xatolar sonini kamaytiradi.
    * Uvicorn ni Daphne, Hypercorn, uWSGI kabi boşqa application serverlar bilan soliştiring.
* **Starlette**:
    * Unumdorlik böyiça Uvicorn dan keyingi örinda turadi. Starlette ning özi ham Uvicorn orqali işlaydi. Qöşimça kod bajarilgani sababli u Uvicorn dan sekinroq bölişi mumkin.
    * Evaziga oddiy web ilova yaratiş uçun path asosidagi routing kabi vositalarni beradi.
    * Starlette ni Sanic, Flask, Django kabi web framework yoki microframeworklar bilan soliştiring.
* **FastAPI**:
    * Starlette Uvicorn ga tayanib, undan tezroq işlay olmaganidek, **FastAPI** ham Starlette ga tayanadi va undan tezroq böla olmaydi.
    * FastAPI Starlette imkoniyatlariga API yaratişda deyarli har doim kerak böladigan data validation va serialization kabi vazifalarni qöşadi. Hujjatlar ham avtomatik yaratiladi. Ular ilova işga tuşayotganda tayyorlanadi va request larni qayta işlaşga qöşimça yuk bermaydi.
    * Starlette bilan bevosita (yoki Sanic, Flask, Responder kabi vositalar bilan) işlaganingizda, validation va serialization kodini özingiz yozasiz. Tayyor ilovaning qöşimça yuki FastAPI bilan yaratilgandagiga yaqin böladi. Köpgina ilovalarda kodning eng katta qismi aynan şu vazifalarga töğri keladi.
    * Demak, FastAPI bilan kamroq kod yozasiz, vaqt tejaysiz va xatolar kamayadi. Hammasini özingiz yozganingizga nisbatan tezlik öşa darajada qolişi yoki undan yaxşiroq bölişi mumkin.
    * FastAPI ni Flask-apispec, NestJS, Molten kabi validation, serialization va hujjatlarni avtomatik yaratiş imkonini beradigan frameworklar yoki vositalar töplami bilan soliştiring.
