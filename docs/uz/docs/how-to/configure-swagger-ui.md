# Swagger UI ni sozlaş { #configure-swagger-ui }

[Swagger UI parametrlari](https://swagger.io/docs/open-source-tools/swagger-ui/usage/configuration/) orqali interfeysning qöşimça xususiyatlarini sozlaşingiz mumkin.

Sozlamalarni `FastAPI()` obyektini yaratganda yoki `get_swagger_ui_html()` funksiyasini çaqirganda `swagger_ui_parameters` argumentida bering.

`swagger_ui_parameters` bevosita Swagger UI ga uzatiladigan sozlamalarni luğat sifatida qabul qiladi.

Swagger UI JavaScript bilan işlagani uçun FastAPI sozlamalarni unga mos **JSON** körinişiga ötkazadi.

## Syntax highlighting ni öçiriş { #disable-syntax-highlighting }

Masalan, Swagger UI da kod qismlarini rang bilan ajratişni öçirişingiz mumkin.

Standart sozlamalarda syntax highlighting yoqilgan:

<img src="/img/tutorial/extending-openapi/image02.png">

Uni öçiriş uçun `syntaxHighlight` qiymatini `False` qilib belgilang:

{* ../../docs_src/configure_swagger_ui/tutorial001.py hl[3] *}

Şunda Swagger UI kod qismlarini rang bilan ajratmaydi:

<img src="/img/tutorial/extending-openapi/image03.png">

## Ranglar mavzusini özgartiriş { #change-the-theme }

Xuddi şu tarzda `"syntaxHighlight.theme"` kaliti bilan ranglar mavzusini tanlaş mumkin. Kalit örtasidagi nuqtaga e’tibor bering:

{* ../../docs_src/configure_swagger_ui/tutorial002.py hl[3] *}

Bu sozlama kodni ajratişda işlatiladigan ranglarni özgartiradi:

<img src="/img/tutorial/extending-openapi/image04.png">

## Swagger UI ning standart parametrlarini özgartiriş { #change-default-swagger-ui-parameters }

FastAPI köp holatlarga mos standart sozlamalarni taqdim etadi.

Standart qiymatlar quyidagilar:

{* ../../fastapi/openapi/docs.py ln[9:24] hl[18:24] *}

Istalgan qiymatni `swagger_ui_parameters` argumentida yangisini berib özgartira olasiz.

Masalan, `deepLinking` ni öçiriş uçun `swagger_ui_parameters` ga şu sozlamani bering:

{* ../../docs_src/configure_swagger_ui/tutorial003.py hl[3] *}

## Swagger UI ning boşqa parametrlari { #other-swagger-ui-parameters }

Barça sozlamalar [Swagger UI parametrlarining rasmiy hujjatlarida](https://swagger.io/docs/open-source-tools/swagger-ui/usage/configuration/) keltirilgan.

## Faqat JavaScript da beriladigan sozlamalar { #javascript-only-settings }

Ayrim Swagger UI sozlamalari faqat **JavaScript obyektlarini**, masalan, JavaScript funksiyalarini qabul qiladi.

FastAPI ham `presets` uçun şu JavaScript sozlamalarini beradi:

```JavaScript
presets: [
    SwaggerUIBundle.presets.apis,
    SwaggerUIBundle.SwaggerUIStandalonePreset
]
```

Bular **JavaScript** obyektlari. Ularni oddiy matn kabi Python kodidan bevosita uzatib bölmaydi.

Şunday sozlama kerak bölsa, yuqoridagi usullardan foydalanib, Swagger UI *path operation* ni töliq qayta belgilang va kerakli JavaScript kodini özingiz yozing.
