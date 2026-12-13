# Path operation decorator içida dependency e’lon qiliş { #dependencies-in-path-operation-decorators }

Ba’zan *path operation function* içida dependency qaytargan qiymat kerak bölmaydi.

Ayrim dependency lar umuman qiymat qaytarmaydi.

Lekin ularni bari bir bajariş kerak.

Bunday holda *path operation function* parametrini `Depends` bilan e’lon qiliş örniga, *path operation decorator* ga `dependencies` röyxatini (`list`) bering.

## *Path operation decorator* ga `dependencies` qöşiş { #add-dependencies-to-the-path-operation-decorator }

*Path operation decorator* ixtiyoriy `dependencies` argumentini qabul qiladi.

U `Depends()` elementlaridan iborat `list` bölişi kerak:

{* ../../docs_src/dependencies/tutorial006.py hl[19] *}

Bu dependency lar ham odatdagidek bajariladi. Faqat ular qiymat qaytarsa, bu qiymat *path operation function* ga uzatilmaydi.

/// tip | Maslahat

Ba’zi muharrirlar foydalanilmagan funksiya parametrini xato deb körsatadi.

`dependencies` ni *path operation decorator* da bersangiz, dependency lar bajariladi, muharrir va boşqa vositalar esa bunday xato körsatmaydi.

Kod bilan yangi tanişayotgan dasturçi ham işlatilmayotgan parametrni ortiqça deb öylab qolmaydi.

///

/// note | Eslatma

Misolda özimiz tanlagan `X-Key` va `X-Token` header larini işlatamiz.

Amaliy loyihada xavfsizlikni ta’minlaş uçun [keyingi bobdagi tayyor xavfsizlik vositalari](../security/index.md) köproq imkoniyat beradi.

///

## Dependency xatolari va qaytariladigan qiymatlar { #dependencies-errors-and-return-values }

Bu yerda ham odatdagi dependency *funksiyalaridan* foydalanişingiz mumkin.

### Dependency talablari { #dependency-requirements }

Ular request ga talab (masalan, header) qöyişi yoki boşqa dependency ni e’lon qilişi mumkin:

{* ../../docs_src/dependencies/tutorial006.py hl[8,13] *}

### Exception kötariş { #raise-exceptions }

Oddiy dependency kabi bular ham `raise` bilan exception kötarişi mumkin:

{* ../../docs_src/dependencies/tutorial006.py hl[10,15] *}

### Qaytariladigan qiymatlar { #return-values }

Dependency qiymat qaytarişi ham, qaytarmasligi ham mumkin. Qiymat bu yerda işlatilmaydi.

Boşqa joyda qiymat qaytariş uçun işlatayotgan dependency ni qayta işlatavering. Qaytgan qiymat kerak bölmasa ham dependency bajariladi:

{* ../../docs_src/dependencies/tutorial006.py hl[11,16] *}

## Bir guruh *path operation* uçun dependency { #dependencies-for-a-group-of-path-operations }

[Yirik ilovani bir neçta faylga ajratiş](../../tutorial/bigger-applications.md) bobida bir guruh *path operation* uçun yagona `dependencies` parametrini e’lon qilişni örganasiz.

## Butun ilova uçun dependency { #global-dependencies }

Keyingi bölimda barça *path operation* lar uçun dependency ni `FastAPI` ilovasining öziga qöşamiz.
