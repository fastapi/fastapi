# JSON içida baytlarni Base64 körinişida uzatiş { #json-with-bytes-as-base64 }

Ilova JSON qabul qilsa va yuborsa, ikkilik ma’lumotni unga base64 orqali kodlab qöşiş mumkin.

## Base64 yoki fayl { #base64-vs-files }

Ikkilik ma’lumotni JSON ga joylaşdan oldin uni [fayl sifatida qabul qiliş](../tutorial/request-files.md) va [FileResponse yordamida yuboriş](./custom-response.md#fileresponse) imkonini körib çiqing.

JSON matni UTF-8 bilan kodlanadi. Unga xom baytlarni bevosita joylab bölmaydi.

Base64 ikkilik ma’lumotni matnda ifodalaydi. Biroq buning uçun asl baytlarga qaraganda köproq belgi kerak. Şuning uçun odatda fayldan foydalaniş samaraliroq.

Ikkilik ma’lumot aynan JSON içida bölişi şart bölsa va fayl işlatib bölmasa, base64 dan foydalaning.

## Pydantic modelida `bytes` { #pydantic-bytes }

Pydantic modelida `bytes` maydonlarini e’lon qiling. Model sozlamasidagi `val_json_bytes` qiymati JSON kiritişda base64 ni qanday *tekşirişni* belgilaydi. Tekşiruv jarayonida base64 matni baytlarga ögiriladi.

{* ../../docs_src/json_base64_bytes/tutorial001.py ln[1:9,29:35] hl[9] *}

`/docs` ni oçsangiz, `data` maydoni base64 körinişida kodlangan baytlar kutişini körasiz:

<div class="screenshot">
<img src="/img/tutorial/json-base64-bytes/image01.png">
</div>

Masalan, quyidagi request ni yuboriş mumkin:

```json
{
    "description": "Some data",
    "data": "aGVsbG8="
}
```

/// tip | Maslahat

`aGVsbG8=` — `hello` ning base64 körinişi.

///

Pydantic base64 matnini dekodlaydi va modelning `data` maydonida dastlabki baytlarni beradi.

Quyidagi kabi response olasiz:

```json
{
  "description": "Some data",
  "content": "hello"
}
```

## Çiqiş ma’lumotlari uçun Pydantic modelida `bytes` { #pydantic-bytes-for-output-data }

Çiqiş ma’lumotlari uçun ham `bytes` maydoni va model sozlamasida `ser_json_bytes` ni işlatiş mumkin. JSON response yaratilganda Pydantic baytlarni base64 körinişiga *serialize* qiladi.

{* ../../docs_src/json_base64_bytes/tutorial001.py ln[1:2,12:16,29,38:41] hl[16] *}

## Kiriş va çiqiş ma’lumotlari uçun Pydantic modelida `bytes` { #pydantic-bytes-for-input-and-output-data }

Bitta modelda ikkala sozlamani ham beriş mumkin: JSON qabul qilişda `val_json_bytes` orqali base64 ni *validate* qilasiz, JSON yuborişda esa `ser_json_bytes` orqali qiymatni *serialize* qilasiz.

{* ../../docs_src/json_base64_bytes/tutorial001.py ln[1:2,19:26,29,44:46] hl[23:26] *}
