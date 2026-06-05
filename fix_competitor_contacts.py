# -*- coding: utf-8 -*-
"""Keep only website, country and city in competitor contacts."""
from pathlib import Path

FILES = [
    Path(r"C:\D\Zerocoder\Вайб кодинг\Для Татьяны\aconstrans-preza\preza\presentation.html"),
    Path(r"C:\D\Zerocoder\Вайб кодинг\Для Татьяны\presentation.html"),
]

REPLACEMENTS = [
    ('ltcompany.com</a><br>Москва', 'ltcompany.com</a><br>Россия, Москва'),
    ('ledsvet.ru</a><br>+7 (499) 921-02-73', 'ledsvet.ru</a><br>Россия, Москва'),
    ('itl-light.ru</a><br>Россия', 'itl-light.ru</a><br>Россия, Саранск'),
    ('bstz.ru</a><br>Россия', 'bstz.ru</a><br>Россия, Барнаул'),
    ('ledvance.ru</a><br>+7 (495) 935-70-70', 'ledvance.ru</a><br>Россия, Москва'),
    ('dkc.ru</a><br>8-800-250-52-63', 'dkc.ru</a><br>Россия, Москва'),
    ('ostec.ru</a><br>6 филиалов в РФ', 'ostec.ru</a><br>Россия, Москва'),
    ('ekfline.ekfgroup.com</a><br>Россия', 'ekfline.ekfgroup.com</a><br>Россия, Санкт-Петербург'),
    ('zavod-kmk.ru</a><br>Москва, СПб, Н. Новгород', 'zavod-kmk.ru</a><br>Россия, Москва'),
    ('kubanlotok.ru</a><br>ЮФО, Москва, СПб', 'kubanlotok.ru</a><br>Россия, Краснодар'),
    ('lsd-group.ru</a><br>Саранск, Москва', 'lsd-group.ru</a><br>Россия, Саранск'),
    ('prom-svet.com</a><br>Россия', 'prom-svet.com</a><br>Россия, Челябинск'),
    ('signify.com</a><br>Глобальный бренд', 'signify.com</a><br>Нидерланды, Эйндхoven'),
    ('navigator-light.ru</a><br>+7 (495) 727-27-77', 'navigator-light.ru</a><br>Россия, Москва'),
    ('b2b.gauss.ru</a><br>+7 (495) 649-81-33', 'b2b.gauss.ru</a><br>Россия, Москва'),
    ('feron.ru</a><br>Россия', 'feron.ru</a><br>Россия, Москва'),
]

for path in FILES:
    text = path.read_text(encoding="utf-8")
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    path.write_text(text, encoding="utf-8")
    print(f"Updated: {path}")
