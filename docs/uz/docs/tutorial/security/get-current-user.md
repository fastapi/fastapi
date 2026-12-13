# Joriy foydalanuvçini oliş { #get-current-user }

Avvalgi bobda dependency injection ga asoslangan xavfsizlik tizimi *path operation function* ga `token` qiymatini `str` sifatida uzatdi:

{* ../../docs_src/security/tutorial001.py hl[12] *}

Hozirça buning özi yetarli emas.

Endi token orqali joriy foydalanuvçini oladigan qilamiz.

## Foydalanuvçi modeli { #create-a-user-model }

Avval Pydantic bilan foydalanuvçi modelini yarating.

Pydantic ni request body e’lon qilişda qanday işlatgan bölsak, model kerak bölgan boşqa joyda ham xuddi şunday işlatamiz:

{* ../../docs_src/security/tutorial002.py hl[5,12:16] *}

## `get_current_user` dependency yaratiş { #create-a-get-current-user-dependency }

`get_current_user` nomli dependency yarating.

Dependency ning öz dependency lari ham bölişi mumkinligi yodingizdami?

`get_current_user` avval yaratilgan `oauth2_scheme` ga boğliq böladi.

Avval *path operation* bevosita qabul qilgan `token` ni endi yangi `get_current_user` dependency `oauth2_scheme` orqali `str` sifatida oladi:

{* ../../docs_src/security/tutorial002.py hl[25] *}

## Foydalanuvçini oliş { #get-the-user }

`get_current_user` biz yozgan yordamçi funksiyani çaqiradi. Hozirça bu sinov funksiyasi tokenni `str` sifatida qabul qilib, Pydantic `User` modelini qaytaradi:

{* ../../docs_src/security/tutorial002.py hl[19:22,26:27] *}

## Joriy foydalanuvçini dependency orqali uzatiş { #inject-the-current-user }

Endi *path operation* içida `get_current_user` ni öşa `Depends` orqali qöllaymiz:

{* ../../docs_src/security/tutorial002.py hl[31] *}

`current_user` tipi Pydantic modeli `User` deb körsatilganiga e’tibor bering.

Bu funksiya içida kod yozganda completion takliflari va tip tekşiruvidan foydalaniş imkonini beradi.

/// tip | Maslahat

Avval request body ni ham Pydantic modeli orqali e’lon qilgan edik.

Bu yerda **FastAPI** `Depends` ni körib, qiymatni dependency dan oliş kerakligini biladi.

///

/// tip | Maslahat

Dependency tizimi tufayli bir neçta turli dependency (`Depends` qabul qiladigan callable lar) ayni `User` modelini qaytarişi mumkin.

Muayyan tipdagi qiymatni qaytaradigan dependency soni bittaga çeklanmagan.

///

## Boşqa modellar { #other-models }

*Path operation function* içida joriy foydalanuvçini bevosita olasiz. Xavfsizlik mexanizmlarini esa `Depends` bilan **Dependency Injection** darajasida boşqarasiz.

Xavfsizlik talablaringizga mos istalgan modeldan yoki ma’lumotdan foydalaniş mumkin. Bu misolda Pydantic `User` modeli işlatildi.

Ma’lum bir ma’lumot modeli, class yoki tipni tanlaş majburiy emas.

Modelingizda `username` örniga faqat `id` va `email` bölişini istaysizmi? Şu vositalarning özi yetarli.

Faqat `str`, `dict` yoki ma’lumotlar bazasi modeli obyektini qabul qilişni istasangiz ham usul özgarmaydi.

Ilovaga odamlar emas, faqat access token bilan robotlar, botlar yoki boşqa tizimlar ulanadimi? Bu holatda ham usul bir xil.

Ilovangizga mos model, class va ma’lumotlar bazasini tanlang. **FastAPI** ning dependency injection tizimi ular bilan işlaş imkonini beradi.

## Kod hajmi { #code-size }

Misol uzun körinişi mumkin. Bitta faylda xavfsizlik qoidalari, ma’lumot modellari, yordamçi funksiyalar va *path operation* larni birlaştirdik.

Muhim jihat şundaki:

xavfsizlik va dependency injection kodi bir marta yoziladi.

Zarur bölsa, u murakkab bölişi ham mumkin, lekin baribir bitta joyda yoziladi va keyin qayta işlatiladi.

Bitta xavfsizlik tizimidan minglab endpoint (*path operation*) foydalanişi mumkin.

Ularning barçasi yoki tanlagan qismi şu dependency lardan va keyin yaratadigan boşqa dependency lardan qayta foydalana oladi.

Minglab *path operation* ning har biri atigi uç qatordan iborat bölişi mumkin:

{* ../../docs_src/security/tutorial002.py hl[30:32] *}

## Xulosa { #recap }

Endi joriy foydalanuvçini bevosita *path operation function* içida ola olasiz.

Vazifaning yarmi tayyor.

Endi foydalanuvçi yoki client `username` va `password` ni yubora oladigan *path operation* qöşişimiz kerak.

Keyingi bobda şuni qilamiz.
