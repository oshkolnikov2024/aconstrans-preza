# -*- coding: utf-8 -*-
"""Update presentation: larger fonts + competitor tables."""
from pathlib import Path

FILES = [
    Path(r"C:\D\Zerocoder\Вайб кодинг\Для Татьяны\aconstrans-preza\preza\presentation.html"),
    Path(r"C:\D\Zerocoder\Вайб кодинг\Для Татьяны\presentation.html"),
]

FONT_REPLACEMENTS = [
    ('font-size: clamp(15px, 1.8vw, 22px);', 'font-size: clamp(17px, 2.1vw, 26px);'),
    ('font-size: clamp(11px, 1.1vw, 14px);', 'font-size: clamp(13px, 1.35vw, 17px);'),
    ('font-size: clamp(12px, 1.2vw, 15px);', 'font-size: clamp(14px, 1.45vw, 18px);'),
    ('font-size: clamp(10px, 1.05vw, 13px);', 'font-size: clamp(12px, 1.25vw, 15px);'),
    ('font-size: clamp(9px, 0.95vw, 12px);', 'font-size: clamp(11px, 1.15vw, 14px);'),
    ('font-size: clamp(11px, 1.1vw, 13px);', 'font-size: clamp(13px, 1.3vw, 16px);'),
    ('font-size: clamp(9px, 0.95vw, 11.5px);', 'font-size: clamp(11px, 1.15vw, 14px);'),
    ('font-size: 11px;', 'font-size: 13px;'),
    ('font-size: 9px;', 'font-size: 11px;'),
    ('font-size: 8.5px;', 'font-size: 10.5px;'),
]

CSS_ADDITION = """
    .competitors-section { margin-top: 10px; }
    .competitors-section h3 { margin-top: 8px; margin-bottom: 6px; font-size: clamp(13px, 1.35vw, 16px); }
    .competitors-table { margin-top: 4px; font-size: clamp(10px, 1.05vw, 13px); }
    .competitors-table th { padding: 5px 6px; font-size: clamp(10px, 1.05vw, 12px); }
    .competitors-table td { padding: 4px 6px; font-size: clamp(10px, 1.05vw, 12px); }
    .competitors-table .rank-col { width: 5%; text-align: center; }
    .competitors-table .score-col { width: 8%; text-align: center; white-space: nowrap; }
    .competitors-table .contact-col { width: 22%; }
    .slide-body.dense { padding: 14px 22px 10px; }
    .company-grid.compact { gap: 10px; }
    .company-grid.compact .card { padding: 8px 10px; }
    .company-grid.compact .card ul li { font-size: clamp(10px, 1.05vw, 13px); padding: 2px 0 2px 14px; }
    .verdict.compact { margin-top: 8px; padding: 8px 12px; font-size: clamp(12px, 1.2vw, 14px); }
"""

COMPETITORS = {
    "astz": """
        <div class="competitors-section">
          <h3>Конкуренты в сегменте светотехники (ТОП-5)</h3>
          <table class="competitors-table">
            <tr><th class="rank-col">№</th><th>Компания</th><th class="contact-col">Контакты</th><th class="score-col">Рейтинг</th><th>Краткое обоснование</th></tr>
            <tr><td class="center">1</td><td><strong>ООО «Световые Технологии»</strong></td><td><a href="https://www.ltcompany.com" target="_blank" rel="noopener">ltcompany.com</a><br>Москва</td><td><span class="badge badge-high">9,5</span></td><td>Крупнейший российский производитель LED, федеральные проекты, широкий ассортимент</td></tr>
            <tr><td class="center">2</td><td><strong>ООО «ФОКУС»</strong></td><td><a href="https://ledsvet.ru" target="_blank" rel="noopener">ledsvet.ru</a><br>+7 (499) 921-02-73</td><td><span class="badge badge-high">9,0</span></td><td>Полный производственный цикл, ISO 9001, 2000+ моделей промышленного и уличного освещения</td></tr>
            <tr><td class="center">3</td><td><strong>Завод «Энерго-Арсенал» (ITL)</strong></td><td><a href="https://itl-light.ru" target="_blank" rel="noopener">itl-light.ru</a><br>Россия</td><td><span class="badge badge-high">8,5</span></td><td>Реестр Минпромторга, 245 госконтрактов, промышленное и уличное освещение</td></tr>
            <tr><td class="center">4</td><td><strong>БСТЗ</strong></td><td><a href="https://bstz.ru" target="_blank" rel="noopener">bstz.ru</a><br>Россия</td><td><span class="badge badge-mid">8,0</span></td><td>Собственное производство LED, гарантия 7 лет, светотехнический расчёт под проект</td></tr>
            <tr><td class="center">5</td><td><strong>АО «Ледванс»</strong></td><td><a href="https://ledvance.ru" target="_blank" rel="noopener">ledvance.ru</a><br>+7 (495) 935-70-70</td><td><span class="badge badge-mid">8,0</span></td><td>Мировой бренд, высокое качество, но более высокая цена и корпоративные процедуры</td></tr>
          </table>
        </div>""",
    "km": """
        <div class="competitors-section">
          <h3>Конкуренты в сегменте кабеленесущих систем (ТОП-5)</h3>
          <table class="competitors-table">
            <tr><th class="rank-col">№</th><th>Компания</th><th class="contact-col">Контакты</th><th class="score-col">Рейтинг</th><th>Краткое обоснование</th></tr>
            <tr><td class="center">1</td><td><strong>ДКС (Combitech)</strong></td><td><a href="https://www.dkc.ru" target="_blank" rel="noopener">dkc.ru</a><br>8-800-250-52-63</td><td><span class="badge badge-high">9,5</span></td><td>Лидер рынка, система Combitech — отраслевой стандарт, BIM и техподдержка</td></tr>
            <tr><td class="center">2</td><td><strong>OSTEC</strong></td><td><a href="https://ostec.ru" target="_blank" rel="noopener">ostec.ru</a><br>6 филиалов в РФ</td><td><span class="badge badge-high">9,0</span></td><td>Крупнейший ассортимент лотков, заводы в Калуге и Электростали</td></tr>
            <tr><td class="center">3</td><td><strong>EKF-Line</strong></td><td><a href="https://ekfline.ekfgroup.com" target="_blank" rel="noopener">ekfline.ekfgroup.com</a><br>Россия</td><td><span class="badge badge-high">9,0</span></td><td>Собственное производство в РФ, патентованная технология, широкая линейка аксессуаров</td></tr>
            <tr><td class="center">4</td><td><strong>ЗКМК</strong></td><td><a href="https://zavod-kmk.ru" target="_blank" rel="noopener">zavod-kmk.ru</a><br>Москва, СПб, Н. Новгород</td><td><span class="badge badge-mid">8,5</span></td><td>12 000+ позиций, быстрое изготовление на заказ, сертификация по ГОСТ</td></tr>
            <tr><td class="center">5</td><td><strong>ПКФ «Кубань-Лоток»</strong></td><td><a href="https://www.kubanlotok.ru" target="_blank" rel="noopener">kubanlotok.ru</a><br>ЮФО, Москва, СПб</td><td><span class="badge badge-mid">8,0</span></td><td>Российский производитель, аналоги ДКС/КМ, конкурентная цена для проектов</td></tr>
          </table>
        </div>""",
    "tl": """
        <div class="competitors-section">
          <h3>Конкуренты в сегменте LED-освещения (ТОП-5)</h3>
          <table class="competitors-table">
            <tr><th class="rank-col">№</th><th>Компания</th><th class="contact-col">Контакты</th><th class="score-col">Рейтинг</th><th>Краткое обоснование</th></tr>
            <tr><td class="center">1</td><td><strong>ООО «Световые Технологии»</strong></td><td><a href="https://www.ltcompany.com" target="_blank" rel="noopener">ltcompany.com</a><br>Москва</td><td><span class="badge badge-high">9,5</span></td><td>Лидер рынка LED в РФ, крупные проекты, широкая продуктовая линейка</td></tr>
            <tr><td class="center">2</td><td><strong>ООО «ФОКУС»</strong></td><td><a href="https://ledsvet.ru" target="_blank" rel="noopener">ledsvet.ru</a><br>+7 (499) 921-02-73</td><td><span class="badge badge-high">9,0</span></td><td>Крупный НПК, промышленное и уличное освещение, развитая дистрибуция</td></tr>
            <tr><td class="center">3</td><td><strong>БСТЗ</strong></td><td><a href="https://bstz.ru" target="_blank" rel="noopener">bstz.ru</a><br>Россия</td><td><span class="badge badge-high">8,5</span></td><td>Полный цикл производства, гарантия 7 лет, проектный подход</td></tr>
            <tr><td class="center">4</td><td><strong>ООО «ЛидерСветоДиодов» (LSD)</strong></td><td><a href="https://lsd-group.ru" target="_blank" rel="noopener">lsd-group.ru</a><br>Саранск, Москва</td><td><span class="badge badge-mid">8,0</span></td><td>Собственное производство + дилерство Ферекс/Эра, широкий ассортимент</td></tr>
            <tr><td class="center">5</td><td><strong>ООО «Пром-Свет»</strong></td><td><a href="https://prom-svet.com" target="_blank" rel="noopener">prom-svet.com</a><br>Россия</td><td><span class="badge badge-mid">7,5</span></td><td>Нишевый производитель промышленных LED-светильников, конкурентная цена</td></tr>
          </table>
        </div>""",
    "ledvance": """
        <div class="competitors-section">
          <h3>Конкуренты на рынке светотехники (ТОП-5)</h3>
          <table class="competitors-table">
            <tr><th class="rank-col">№</th><th>Компания</th><th class="contact-col">Контакты</th><th class="score-col">Рейтинг</th><th>Краткое обоснование</th></tr>
            <tr><td class="center">1</td><td><strong>Signify (Philips)</strong></td><td><a href="https://www.signify.com" target="_blank" rel="noopener">signify.com</a><br>Глобальный бренд</td><td><span class="badge badge-high">9,5</span></td><td>Мировой лидер освещения, премиум-сегмент, ограниченное присутствие в РФ после 2022</td></tr>
            <tr><td class="center">2</td><td><strong>Navigator</strong></td><td><a href="https://navigator-light.ru" target="_blank" rel="noopener">navigator-light.ru</a><br>+7 (495) 727-27-77</td><td><span class="badge badge-high">9,0</span></td><td>Крупный российский бренд, массовый и профессиональный сегмент, своё производство</td></tr>
            <tr><td class="center">3</td><td><strong>Gauss</strong></td><td><a href="https://b2b.gauss.ru" target="_blank" rel="noopener">b2b.gauss.ru</a><br>+7 (495) 649-81-33</td><td><span class="badge badge-high">8,5</span></td><td>Быстрорастущий бренд LED-ламп и светильников, широкая розничная сеть</td></tr>
            <tr><td class="center">4</td><td><strong>Feron</strong></td><td><a href="https://feron.ru" target="_blank" rel="noopener">feron.ru</a><br>Россия</td><td><span class="badge badge-mid">8,0</span></td><td>Массовый сегмент, доступные цены, широкое присутствие в retail и B2B</td></tr>
            <tr><td class="center">5</td><td><strong>ООО «Световые Технологии»</strong></td><td><a href="https://www.ltcompany.com" target="_blank" rel="noopener">ltcompany.com</a><br>Москва</td><td><span class="badge badge-mid">8,0</span></td><td>Крупный отечественный производитель, сильные позиции в профессиональном сегменте</td></tr>
          </table>
        </div>""",
}


def patch(content: str) -> str:
    if ".competitors-section" not in content:
        content = content.replace("    @media print {", CSS_ADDITION + "\n    @media print {")

    for old, new in FONT_REPLACEMENTS:
        content = content.replace(old, new)

    # ASTZ slide
    content = content.replace(
        '      <div class="slide-body">\n        <span class="inn-badge">ИНН 1301011495</span>\n        <div class="company-grid">',
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 1301011495</span>\n        <div class="company-grid compact">',
    )
    content = content.replace(
        '        <div class="verdict"><strong>Оценка:</strong> Средне-высокая — рабочий вариант при дополнительной проверке</div>\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 4 / 10</span>',
        '        <div class="verdict compact"><strong>Оценка:</strong> Средне-высокая — рабочий вариант при дополнительной проверке</div>\n' + COMPETITORS["astz"] + '\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 4 / 10</span>',
    )

    # KM-Profile slide
    content = content.replace(
        '      <div class="slide-body">\n        <span class="inn-badge">ИНН 5024094889</span>\n        <div class="company-grid">',
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 5024094889</span>\n        <div class="company-grid compact">',
    )
    content = content.replace(
        '        <div class="verdict"><strong>Оценка:</strong> Средне-высокая — перспективен для кабельных систем, с осторожностью</div>\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 5 / 10</span>',
        '        <div class="verdict compact"><strong>Оценка:</strong> Средне-высокая — перспективен для кабельных систем, с осторожностью</div>\n' + COMPETITORS["km"] + '\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 5 / 10</span>',
    )

    # Technologies of Light slide
    content = content.replace(
        '      <div class="slide-body">\n        <span class="inn-badge">ИНН 6123016770</span>\n        <div class="company-grid">',
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 6123016770</span>\n        <div class="company-grid compact">',
    )
    content = content.replace(
        '        <div class="verdict"><strong>Оценка:</strong> Средняя — нишевый производитель, перспективен после верификации</div>\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 6 / 10</span>',
        '        <div class="verdict compact"><strong>Оценка:</strong> Средняя — нишевый производитель, перспективен после верификации</div>\n' + COMPETITORS["tl"] + '\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 6 / 10</span>',
    )

    # Ledvance slide
    content = content.replace(
        '      <div class="slide-body">\n        <span class="inn-badge">ИНН 6731002815</span>\n        <div class="company-grid">',
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 6731002815</span>\n        <div class="company-grid compact">',
    )
    content = content.replace(
        '        <div class="verdict"><strong>Оценка:</strong> Высокая — наиболее надёжный партнёр по светотехнике</div>\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 7 / 10</span>',
        '        <div class="verdict compact"><strong>Оценка:</strong> Высокая — наиболее надёжный партнёр по светотехнике</div>\n' + COMPETITORS["ledvance"] + '\n      </div>\n      <div class="slide-footer">\n        <span>ООО «АконсТранс» | Сравнительный анализ контрагентов</span>\n        <span>Лобова Татьяна А. | 7 / 10</span>',
    )

    return content


def main():
    for path in FILES:
        text = path.read_text(encoding="utf-8")
        if ".competitors-section" in text:
            print(f"Skip (already patched): {path}")
            continue
        path.write_text(patch(text), encoding="utf-8")
        print(f"Updated: {path}")


if __name__ == "__main__":
    main()
