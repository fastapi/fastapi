# Header parameter { #header-parameters }

Header parametrlarini ham `Query`, `Path` va `Cookie` parametrlariga öxşab e’lon qilasiz.

## `Header` ni import qiliş { #import-header }

Avval `Header` ni import qiling:

{* ../../docs_src/header_params/tutorial001.py hl[3] *}

## `Header` parametrlarini e’lon qiliş { #declare-header-parameters }

Header parametrini `Path`, `Query` va `Cookie` bilan işlatilgan andaza asosida e’lon qiling.

Standart qiymat, qöşimça validation qoidalari va annotation parametrlarini körsata olasiz:

{* ../../docs_src/header_params/tutorial001.py hl[9] *}

/// note | Texnik tafsilotlar

`Header` ham `Path`, `Query` va `Cookie` kabi umumiy `Param` class dan meros olgan.

`fastapi` dan import qiladigan `Query`, `Path`, `Header` va boşqalar aslida funksiya bölib, har biri tegişli class ning instance ini qaytaradi.

///

/// note | Eslatma

Qiymat header dan olinişi uçun `Header` ni albatta körsating. Aks holda u query parameter deb talqin qilinadi.

///

## Nomni avtomatik ögiriş { #automatic-conversion }

`Header` da `Path`, `Query` va `Cookie` imkoniyatlaridan taşqari yana bitta qulaylik bor.

Standart HTTP header nomlarida sözlar odatda çiziqça (minus belgisi, `-`) bilan ajratiladi.

Python tilida esa `user-agent` özgaruvçi nomi böla olmaydi.

Şuning uçun `Header` parametr nomidagi pastki çiziqni (`_`) header ni öqiş va hujjatda körsatiş uçun avtomatik ravişda çiziqçaga (`-`) almaştiradi.

HTTP header nomida harfning katta-kiçikligi ahamiyatsiz. Parametrni odatdagi Python uslubida (snake_case) yoza olasiz.

Masalan, `User_Agent` deb yoziş örniga oddiy `user_agent` deb yozavering.

Pastki çiziqni çiziqçaga ögirişni öçiriş kerak bölsa, `Header` dagi `convert_underscores` parametriga `False` bering:

{* ../../docs_src/header_params/tutorial002.py hl[10] *}

/// warning | Ogohlantiriş

`convert_underscores` ni `False` qilişdan oldin, ba’zi HTTP proxy va serverlar nomida pastki çiziq bor header larni qabul qilmasligini yodda tuting.

///

## Takrorlanuvçi header { #duplicate-headers }

Bir nomdagi header bir neça marta yuborilib, turli qiymatlarni olib kelişi mumkin.

Bunday parametrning tipini röyxat sifatida e’lon qiling.

Şunda header ning barça qiymatlarini Python `list` körinişida olasiz.

Masalan, bir neça marta kelişi mumkin bölgan `X-Token` header ni şu tarzda e’lon qiling:

{* ../../docs_src/header_params/tutorial003.py hl[9] *}

Şu *path operation* ga ikkita HTTP header yuborsangiz:

```
X-Token: foo
X-Token: bar
```

Javob mana bunday körinadi:

```JSON
{
    "X-Token values": [
        "bar",
        "foo"
    ]
}
```

## Xulosa { #recap }

Header ni `Header` yordamida `Query`, `Path` va `Cookie` bilan bir xil usulda e’lon qiling.

Özgaruvçi nomidagi pastki çiziqlarni **FastAPI** ning özi ögiradi.
