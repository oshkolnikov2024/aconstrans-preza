# -*- coding: utf-8 -*-
"""Add Clients section and push competitors to bottom."""
from pathlib import Path

FILES = [
    Path(r"C:\D\Zerocoder\Вайб кодинг\Для Татьяны\aconstrans-preza\preza\presentation.html"),
    Path(r"C:\D\Zerocoder\Вайб кодинг\Для Татьяны\presentation.html"),
]

CSS = """
    .slide-body.slide-company {
      display: flex;
      flex-direction: column;
      min-height: 0;
    }
    .slide-top { flex: 0 0 auto; }
    .clients-section {
      flex: 1 1 auto;
      display: flex;
      flex-direction: column;
      justify-content: center;
      margin: 8px 0;
      padding: 10px 0;
      border-top: 1px solid var(--gray-light);
      border-bottom: 1px solid var(--gray-light);
      background: rgba(255,255,255,0.55);
    }
    .clients-section h3 {
      text-align: center;
      margin: 0 0 10px;
      color: var(--navy);
      font-size: clamp(14px, 1.45vw, 18px);
    }
    .clients-logos {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      align-items: center;
      gap: 10px 14px;
      padding: 0 8px;
    }
    .client-logo {
      display: flex;
      align-items: center;
      justify-content: center;
      min-width: 108px;
      height: 46px;
      padding: 6px 12px;
      background: white;
      border: 1px solid var(--gray-light);
      border-radius: 5px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }
    .client-logo img {
      max-height: 32px;
      max-width: 120px;
      object-fit: contain;
    }
    .client-logo .client-logo-text {
      font-weight: 700;
      font-size: clamp(11px, 1.1vw, 13px);
      color: var(--navy);
      text-align: center;
      line-height: 1.2;
    }
    .competitors-section.bottom {
      flex: 0 0 auto;
      margin-top: auto;
      padding-top: 6px;
    }
"""

CLIENTS = {
    "astz": """
        <div class="clients-section">
          <h3>Клиенты</h3>
          <div class="clients-logos">
            <div class="client-logo"><span class="client-logo-text">Роскосмос<br><small style="font-weight:400;font-size:9px">НКЦ</small></span></div>
            <div class="client-logo"><span class="client-logo-text">Минпромторг</span></div>
            <div class="client-logo"><span class="client-logo-text">МГУ им. Огарёва</span></div>
            <div class="client-logo"><span class="client-logo-text">Образовательные<br>учреждения</span></div>
            <div class="client-logo"><span class="client-logo-text">Медицинские<br>комплексы</span></div>
            <div class="client-logo"><span class="client-logo-text">Спортивные<br>объекты</span></div>
          </div>
        </div>""",
    "km": """
        <div class="clients-section">
          <h3>Клиенты</h3>
          <div class="clients-logos">
            <div class="client-logo"><span class="client-logo-text" style="color:#e21a1a">РЖД</span></div>
            <div class="client-logo"><span class="client-logo-text">Минпромторг</span></div>
            <div class="client-logo"><span class="client-logo-text">Промышленные<br>предприятия</span></div>
            <div class="client-logo"><span class="client-logo-text">Инфраструктурные<br>объекты</span></div>
            <div class="client-logo"><span class="client-logo-text">Государственные<br>заказчики</span></div>
            <div class="client-logo"><span class="client-logo-text">ЭТМ / дистрибьюторы</span></div>
          </div>
        </div>""",
    "tl": """
        <div class="clients-section">
          <h3>Клиенты</h3>
          <div class="clients-logos">
            <div class="client-logo"><span class="client-logo-text">Промышленные<br>предприятия</span></div>
            <div class="client-logo"><span class="client-logo-text">Торговые сети</span></div>
            <div class="client-logo"><span class="client-logo-text">АЗС</span></div>
            <div class="client-logo"><span class="client-logo-text">Уличное<br>освещение</span></div>
            <div class="client-logo"><span class="client-logo-text">Юг России</span></div>
            <div class="client-logo"><span class="client-logo-text">Строительные<br>компании</span></div>
          </div>
        </div>""",
    "ledvance": """
        <div class="clients-section">
          <h3>Клиенты</h3>
          <div class="clients-logos">
            <div class="client-logo"><span class="client-logo-text">OBI</span></div>
            <div class="client-logo"><span class="client-logo-text">Леруа Мерлен</span></div>
            <div class="client-logo"><span class="client-logo-text">Федеральные<br>проекты</span></div>
            <div class="client-logo"><span class="client-logo-text">Городская<br>инфраструктура</span></div>
            <div class="client-logo"><span class="client-logo-text">Стадионы</span></div>
            <div class="client-logo"><span class="client-logo-text">Retail / B2B</span></div>
          </div>
        </div>""",
}


def patch(content: str) -> str:
    if ".clients-section" not in content:
        content = content.replace(
            "    .competitors-section { margin-top: 10px; }",
            "    .competitors-section { margin-top: 10px; }" + CSS,
        )

    if 'class="slide-body dense slide-company"' in content:
        content = content.replace("<h3>Нам доверяют</h3>", "<h3>Клиенты</h3>")
        return content

    # ASTZ
    old = """        <div class="verdict compact"><strong>Оценка:</strong> Средне-высокая — рабочий вариант при дополнительной проверке</div>

        <div class="competitors-section">
          <h3>Конкуренты в сегменте светотехники (ТОП-5)</h3>"""
    new = """        <div class="verdict compact"><strong>Оценка:</strong> Средне-высокая — рабочий вариант при дополнительной проверке</div>
        </div>
""" + CLIENTS["astz"] + """
        <div class="competitors-section bottom">
          <h3>Конкуренты в сегменте светотехники (ТОП-5)</h3>"""
    content = content.replace(old, new, 1)
    content = content.replace(
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 1301011495</span>\n        <div class="company-grid compact">',
        '      <div class="slide-body dense slide-company">\n        <div class="slide-top">\n        <span class="inn-badge">ИНН 1301011495</span>\n        <div class="company-grid compact">',
        1,
    )

    # KM
    old = """        <div class="verdict compact"><strong>Оценка:</strong> Средне-высокая — перспективен для кабельных систем, с осторожностью</div>

        <div class="competitors-section">
          <h3>Конкуренты в сегменте кабеленесущих систем (ТОП-5)</h3>"""
    new = """        <div class="verdict compact"><strong>Оценка:</strong> Средне-высокая — перспективен для кабельных систем, с осторожностью</div>
        </div>
""" + CLIENTS["km"] + """
        <div class="competitors-section bottom">
          <h3>Конкуренты в сегменте кабеленесущих систем (ТОП-5)</h3>"""
    content = content.replace(old, new, 1)
    content = content.replace(
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 5024094889</span>\n        <div class="company-grid compact">',
        '      <div class="slide-body dense slide-company">\n        <div class="slide-top">\n        <span class="inn-badge">ИНН 5024094889</span>\n        <div class="company-grid compact">',
        1,
    )

    # TL
    old = """        <div class="verdict compact"><strong>Оценка:</strong> Средняя — нишевый производитель, перспективен после верификации</div>

        <div class="competitors-section">
          <h3>Конкуренты в сегменте LED-освещения (ТОП-5)</h3>"""
    new = """        <div class="verdict compact"><strong>Оценка:</strong> Средняя — нишевый производитель, перспективен после верификации</div>
        </div>
""" + CLIENTS["tl"] + """
        <div class="competitors-section bottom">
          <h3>Конкуренты в сегменте LED-освещения (ТОП-5)</h3>"""
    content = content.replace(old, new, 1)
    content = content.replace(
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 6123016770</span>\n        <div class="company-grid compact">',
        '      <div class="slide-body dense slide-company">\n        <div class="slide-top">\n        <span class="inn-badge">ИНН 6123016770</span>\n        <div class="company-grid compact">',
        1,
    )

    # Ledvance
    old = """        <div class="verdict compact"><strong>Оценка:</strong> Высокая — наиболее надёжный партнёр по светотехнике</div>

        <div class="competitors-section">
          <h3>Конкуренты на рынке светотехники (ТОП-5)</h3>"""
    new = """        <div class="verdict compact"><strong>Оценка:</strong> Высокая — наиболее надёжный партнёр по светотехнике</div>
        </div>
""" + CLIENTS["ledvance"] + """
        <div class="competitors-section bottom">
          <h3>Конкуренты на рынке светотехники (ТОП-5)</h3>"""
    content = content.replace(old, new, 1)
    content = content.replace(
        '      <div class="slide-body dense">\n        <span class="inn-badge">ИНН 6731002815</span>\n        <div class="company-grid compact">',
        '      <div class="slide-body dense slide-company">\n        <div class="slide-top">\n        <span class="inn-badge">ИНН 6731002815</span>\n        <div class="company-grid compact">',
        1,
    )

    return content


def main():
    for path in FILES:
        text = path.read_text(encoding="utf-8")
        path.write_text(patch(text), encoding="utf-8")
        print(f"Updated: {path}")


if __name__ == "__main__":
    main()
