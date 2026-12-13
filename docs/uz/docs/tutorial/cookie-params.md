# Cookie parameter { #cookie-parameters }

Cookie parameter ham `Query` va `Path` parametrlari kabi belgilanadi.

## `Cookie` ni import qiliş { #import-cookie }

Avval `Cookie` ni import qiling:

{* ../../docs_src/cookie_params/tutorial001.py hl[3] *}

## `Cookie` parametrlarini e’lon qiliş { #declare-cookie-parameters }

Cookie parametrlarini `Path` va `Query` uçun taniş bölgan usulda e’lon qiling.

Standart qiymatni, qöşimça validation şartlarini va annotation parametrlarini ham belgilaş mumkin:

{* ../../docs_src/cookie_params/tutorial001.py hl[9] *}

/// note | Texnik tafsilotlar

`Cookie`, `Path` va `Query` bir oilaga mansub classlar. Ularning har biri `Param` dan meros oladi.

Yodda tuting, `fastapi` paketidan import qilinadigan `Query`, `Path`, `Cookie` va şunga öxşaş nomlar aslida maxsus class obyektlarini qaytaradigan funksiyalardir.

///

/// note | Eslatma

Cookie qiymatini oliş uçun `Cookie` ni oçiq körsating. Aks holda parametr query parameter sifatida talqin qilinadi.

///

/// note | Eslatma

**Brauzer cookie bilan işlaşni** özi boşqaradi va **JavaScript** orqali unga murojaat qilişni çeklaydi.

`/docs` manzilidagi **API docs UI** da *path operation* uçun e’lon qilingan cookie **tavsifini** körasiz.

Hatto **qiymatni kiritsangiz** va “Execute” tugmasini bossangiz ham, hujjatlar interfeysi **JavaScript** da işlagani sababli bu cookie yuborilmaydi. Qiymat kiritilmagandagi kabi **xato** xabari çiqadi.

///

## Xulosa { #recap }

Cookie qiymatlarini `Cookie` bilan e’lon qiling. Bunda `Query` va `Path` dagi kabi usul qöllanadi.
