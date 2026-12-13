# Test paytida dependency ni almaştiriş { #testing-dependencies-with-overrides }

## Testda dependency örniga boşqa funksiya işlatiş { #overriding-dependencies-during-testing }

Ba’zan test davomida dependency ni vaqtinça almaştiriş kerak böladi.

Asl dependency va u çaqiradigan sub-dependency lar işga tuşmasligi kerak.

Buning örniga faqat testlarda yoki ayrim testlarda işlaydigan dependency berasiz. Uning qiymati asl dependency qaytaradigan qiymat örnida işlatiladi.

### Misol: taşqi xizmat { #use-cases-external-service }

Deylik, authentication uçun taşqi provider ga murojaat qilişingiz kerak.

Unga token yuborasiz, u esa tekşirilgan foydalanuvçini qaytaradi.

Provider har bir request uçun haq olişi mumkin. Unga murojaat qiliş ham testda oldindan tayyorlangan mock foydalanuvçini qaytarişdan köproq vaqt oladi.

Taşqi provider bilan boğlanişni bir marta sinaş kifoya bölişi mumkin. Har bir testda uni çaqiriş talab qilinmaydi.

Bunday holda providerni çaqiradigan dependency ni test uçun mock foydalanuvçini qaytaradigan funksiya bilan almaştiring.

### `app.dependency_overrides` atributidan foydalaniş { #use-the-app-dependency-overrides-attribute }

**FastAPI** ilovasida şu maqsad uçun `app.dependency_overrides` atributi bor. Bu oddiy `dict`.

Asl dependency funksiyasini kalit sifatida, test paytida uning örniga çaqiriladigan funksiyani esa qiymat sifatida yozing.

**FastAPI** test davomida almaştiruvçi funksiyani çaqiradi.

{* ../../docs_src/dependency_testing/tutorial001.py hl[26:27,30] *}

/// tip | Maslahat

Buni **FastAPI** ilovasining istalgan joyida işlatiladigan dependency uçun sozlaş mumkin.

Dependency *path operation function*, *path operation decorator* (natija kerak bölmaganda), `.include_router()` çaqiruvi yoki boşqa joyda işlatilişi mumkin.

FastAPI ularning barçasida yangi funksiyadan foydalanadi.

///

Testdan keyin almaştirişlarni bekor qiliş uçun `app.dependency_overrides` ga böş `dict` bering:

```Python
app.dependency_overrides = {}
```

/// tip | Maslahat

Dependency faqat ayrim testlarda almaşişi kerak bölsa, test funksiyasi boşida uni almaştiring va funksiya oxirida avvalgi holatni tiklang.

///
