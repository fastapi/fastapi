# Içki ilovalarni mount qiliş { #sub-applications-mounts }

Har birining öz OpenAPI tavsifi va hujjatlar interfeysi bölgan ikkita mustaqil FastAPI ilovasi kerak bölsa, birini asosiy ilova qilib, unga bitta yoki bir neçta içki ilovani *mount* qiliş mumkin.

## **FastAPI** ilovasini mount qiliş { #mounting-a-fastapi-application }

*Mount qiliş* — mustaqil ilovani muayyan path ga ulaş. Şu path bilan boşlanadigan barça request içki ilovaga ötadi va unda e’lon qilingan *path operation* orqali bajariladi.

### Asosiy ilova { #top-level-application }

Avval asosiy **FastAPI** ilovasini va uning *path operation* larini yarating:

{* ../../docs_src/sub_applications/tutorial001.py hl[3, 6:8] *}

### Içki ilova { #sub-application }

Keyin içki ilova va uning *path operation* larini yarating.

Bu ham odatiy FastAPI ilovasi. Uni asosiy ilovaga mount qilamiz:

{* ../../docs_src/sub_applications/tutorial001.py hl[11, 14:16] *}

### Içki ilovani ulaş { #mount-the-sub-application }

`app` asosiy ilovasiga `subapi` içki ilovasini mount qiling.

Bu misolda u `/subapi` manziliga ulanadi:

{* ../../docs_src/sub_applications/tutorial001.py hl[11, 19] *}

### Avtomatik API hujjatlarini tekşiriş { #check-the-automatic-api-docs }

`fastapi` buyruğini bajaring:

<div class="termy">

```console
$ uv run fastapi dev

<span style="color: green;">INFO</span>:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

</div>

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) manzilida hujjatlarni oçing.

Asosiy ilovaning avtomatik hujjatlarida faqat şu ilovaga tegişli *path operation* lar körinadi:

<img src="/img/tutorial/sub-applications/image01.png">

Endi içki ilova hujjatlarini [http://127.0.0.1:8000/subapi/docs](http://127.0.0.1:8000/subapi/docs) manzilida oçing.

Bu yerda faqat içki ilovaning *path operation* lari berilgan. Barça manzillar `/subapi` bilan boşlanadi:

<img src="/img/tutorial/sub-applications/image02.png">

Ikkala interfeysni ham sinab köring. Brauzer har birida tegişli ilovaga murojaat qila oladi.

### `root_path` haqida texnik tafsilotlar { #technical-details-root-path }

Içki ilova yuqoridagiça ulanganda, FastAPI unga qaysi path ga ulanganini ASGI spetsifikatsiyasidagi `root_path` orqali bildiradi.

Şu tufayli içki ilova hujjatlar interfeysida qaysi prefiksni işlatişni biladi.

Içki ilovaning ham öz içki ilovalari bölişi mumkin. FastAPI har bir `root_path` qiymatini avtomatik belgilagani uçun ular ham töğri işlaydi.

`root_path` va uni qölda sozlaş haqida [Proxy ortida işlaş](behind-a-proxy.md) bölimida batafsil öqiysiz.
