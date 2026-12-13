# Butun ilova uçun dependency { #global-dependencies }

Ayrim ilovalarda bir dependency hamma joyda bajarilişi kerak böladi.

[*Path operation decorator* ga `dependencies` qöşganingiz](dependencies-in-path-operation-decorators.md) kabi, uni `FastAPI` ilovasiga ham qöşa olasiz.

Şunda u ilovaning barça *path operation* lariga tatbiq etiladi:

{* ../../docs_src/dependencies/tutorial012.py hl[17] *}


[*Path operation decorator* ga `dependencies` qöşiş](dependencies-in-path-operation-decorators.md) bölimidagi qoidalar bu yerda ham amal qiladi. Farqi — ular butun ilovani qamrab oladi.

## Bir guruh *path operation* uçun dependency { #dependencies-for-groups-of-path-operations }

[Yirik ilovani bir neçta faylga ajratiş](../../tutorial/bigger-applications.md) bobida bir guruh *path operation* uçun umumiy `dependencies` parametrini e’lon qilişni örganasiz.
