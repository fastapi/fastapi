# Python tiplari haqida batafsil { #advanced-python-types }

Python tiplari bilan işlaşda yana bir neça usul qöl keladi.

## `Union` yoki `Optional` dan foydalaniş { #using-union-or-optional }

Ba’zan kodda `|` belgisini işlatib bölmaydi. Masalan, ifoda type annotation örnida emas, `response_model=` kabi argumentda kelgan bölişi mumkin. Vertikal çiziq (`|`) örniga `typing` modulidan `Union` ni işlatişingiz mumkin.

Masalan, qiymat `str` yoki `None` bölişi mumkinligini quyidagiça yozasiz:

```python
from typing import Union


def say_hi(name: Union[str, None]):
    print(f"Hi {name}!")
```

`typing` modulida qiymat `None` ham böla olişini körsatişning qisqa yozuvi bor — `Optional`.

Bu borada men özim quyidagini tavsiya qilaman. Bu **şaxsiy fikrim**:

* 🚨 `Optional[SomeType]` yozuvidan qoçing.
* ✨ **`Union[SomeType, None]`** deb yozing. ✨

Ikkalasi ham bir xil ma’noni bildiradi va içki işlaşi ham bir xil. `Optional` dagi **optional** sözi qiymatni bermaslik mumkin degan taassurot uyğotadi. Aslida qiymat `None` bölişi mumkin, parametrning özi esa majburiy bölib qolişi mumkin. Şu sababli men `Union` ni tavsiya qilaman.

Menimça, `Union[SomeType, None]` bu ma’noni aniqroq ifodalaydi.

Gap faqat nom tanlaş ustida, lekin sözlar siz va hamkasblaringiz kodni qanday tuşunişiga ta’sir qilişi mumkin.

Masalan, şu funksiyani olaylik:

```python
from typing import Optional


def say_hi(name: Optional[str]):
    print(f"Hey {name}!")
```

`name` parametri `Optional[str]` deb belgilangan. Lekin u **majburiy**: funksiyani parametrsiz çaqirib bölmaydi.

```Python
say_hi()  # Oh, no, this throws an error! 😱
```

`name` uçun standart qiymat berilmagan, demak u **majburiy**. Ammo `name` qiymati `None` böla oladi:

```Python
say_hi(name=None)  # This works, None is valid 🎉
```

Yaxşi tomoni, köpinça tiplarni birlaştiriş uçun oddiygina `|` belgisidan foydalana olasiz:

```python
def say_hi(name: str | None):
    print(f"Hey {name}!")
```

Odatda `Optional` va `Union` nomlari ustida öylab ötirişga hojat qolmaydi. 😎
