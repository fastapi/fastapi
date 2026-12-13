# Tarix, dizayn va kelajak { #history-design-and-future }

Bir safar [**FastAPI** foydalanuvçilaridan biri sörağandi](https://github.com/fastapi/fastapi/issues/3#issuecomment-454956920):

> Bu loyiha qanday paydo bölgan? Göyo bir neça hafta içida yöq joydan çiqib, hammani hayratda qoldirgandek [...]

Quyida şu tarixning bir qismini hikoya qilaman.

## Muqobil yeçimlar { #alternatives }

Bir neça yil davomida dasturçilar jamoalariga rahbarlik qilib, talablari murakkab bölgan API larni yaratdim. Ular orasida Machine Learning, taqsimlangan tizimlar, asynchronous job, NoSQL database bilan boğliq loyihalar bor edi.

Bu jarayonda köp yeçimlarni örganiş, sinab köriş va işda qöllaşga töğri keldi.

**FastAPI** tarixi köp jihatdan undan oldingi vositalarning ham tarixidir.

[Muqobil yeçimlar](alternatives.md) bölimida aytganimdek:

<blockquote markdown="1">

**FastAPI** mendan oldin boşqalar qilgan işlar tufayli mavjud.

Avval yaratilgan köplab vositalar uni yaratişimga ilhom berdi.

Yillar davomida yangi framework yaratişdan özimni tiyib keldim. Avval **FastAPI** bugun bajaradigan vazifalarning barçasini turli framework, plugin va vositalar bilan hal qilişga urindim.

Ammo oxir-oqibat barça imkoniyatni bir joyga jamlaydigan yeçim yaratişga töğri keldi. Avvalgi vositalarning eng yaxşi ğoyalarini birlaştirişda Python tilida yaqinda paydo bölgan imkoniyatlardan, xususan Python 3.6+ dagi type hint dan foydalandim.

</blockquote>

## Izlanişlar { #investigation }

Turli yeçimlarni işlatib körib, har biridan narsa örgandim. Ularning ğoyalarini özim va birga işlagan jamoalarim uçun qulay usulda birlaştira oldim.

Masalan, standart Python type hint asosida işlaş eng maqbul yöl ekani ayon böldi.

Mavjud standartlarga tayaniş ham töğri qaror edi.

**FastAPI** kodini yozişga kirişişdan oldin bir neça oy OpenAPI, JSON Schema, OAuth2 va boşqa spetsifikatsiyalarni örgandim. Ular bir-biriga qanday boğlanganini, qaysi joyda ustma-ust tuşişini va nimasi bilan farq qilişini tuşunib oldim.

## Dizayn { #design }

Şundan söng dasturçi sifatida FastAPI dan foydalanayotganda qanday “API” bilan işlaşni xohlaşimni loyihalaştirdim.

Bir qança ğoyalarni ommabop Python muharrirlarida sinadim: PyCharm, VS Code va Jedi asosidagi muharrirlarda.

Öşa paytdagi sönggi [Python Developer Survey](https://www.jetbrains.com/research/python-developers-survey-2018/#development-tools) ga köra, foydalanuvçilarning taxminan 80 foizi şu muharrirlardan foydalanardi.

Demak, **FastAPI** Python dasturçilarining 80 foizi işlatadigan muharrirlarda ataylab sinab körilgan. Qolgan muharrirlarning aksariyati ham öxşaş işlaydi, şuning uçun bu qulayliklar deyarli barçasida işlaşi kerak.

Şu sinovlar orqali takroriy kodni imkon qadar kamaytiriş, har joyda completion, tiplarni va xatolarni tekşiriş kabi imkoniyatlarni ta’minlaş yöllarini topdim.

Maqsad barça dasturçilar uçun kod yozişni qulay qiliş edi.

## Tayaniladigan paketlar { #requirements }

Bir neçta yeçimni sinab körgaç, afzalliklarini hisobga olib [**Pydantic**](https://pydantic.dev/docs/) dan foydalanişga qaror qildim.

JSON Schema bilan töliq moslikni ta’minlaş, çeklovlarni turli usullarda e’lon qiliş, turli muharrirlardagi sinovlarga tayanib tip tekşiruvi va autocompletion ni yaxşilaş uçun Pydantic loyihasiga ham hissa qöşdim.

Işlab çiqiş jarayonida FastAPI ning ikkinçi muhim tayançi bölgan [**Starlette**](https://starlette.dev/) loyihasiga ham hissa qöşdim.

## Dastur yaratilişi { #development }

**FastAPI** ning özini yozişni boşlaganimda, zarur qismlarning aksariyati tayyor edi. Dizayn belgilangandi, kerakli paket va vositalar bor edi, standartlar hamda spetsifikatsiyalarni esa yaqindagina puxta örgangan edim.

## Kelajak { #future }

Bugun **FastAPI** va unga asos bölgan ğoyalar köplab odamlarga foyda berayotgani körinib turibdi.

Turli vazifalarga yaxşiroq mos kelgani uçun uni avvalgi yeçimlar örniga tanlaşmoqda.

Köplab dasturçilar va jamoalar, jumladan men va jamoam ham loyihalarimizda **FastAPI** ga tayanamiz.

Oldinda hali köp takomillaştirişlar va yangi imkoniyatlar bor.

**FastAPI** ni ajoyib kelajak kutmoqda.

[Sizning yordamingizni](help-fastapi.md) juda qadrlaymiz.
