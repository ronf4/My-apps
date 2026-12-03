# -*- coding: utf-8 -*-
import math

def svg(h, inner, label):
    return '<svg class="dg" viewBox="0 0 340 %d" role="img" aria-label="%s">%s</svg>' % (h, label, inner)

def tx(x, y, t, cls="", anchor="middle", fs=None, bold=False):
    lines = t.split("|")
    out = []
    for i, l in enumerate(lines):
        dy = 0 if i == 0 else (fs or 11) + 2
        out.append('<tspan x="%s" dy="%s">%s</tspan>' % (x, dy, l))
    st = ' font-size="%s"' % fs if fs else ""
    if bold:
        st += ' font-weight="700"'
    return '<text x="%s" y="%s" text-anchor="%s" class="%s"%s>%s</text>' % (x, y, anchor, cls, st, "".join(out))

def box(x, y, w, h, t, cls="b", fs=None, bold=False, dash=False):
    n = len(t.split("|"))
    f = fs or 11
    ty = y + h / 2 - (n - 1) * (f + 2) / 2 + f * 0.35
    d = ' stroke-dasharray="4 3"' if dash else ""
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="7" class="%s"%s/>' % (x, y, w, h, cls, d)) + tx(x + w / 2, ty, t, "", "middle", fs, bold)

def arrow(x1, y1, x2, y2):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" marker-end="url(#ar)"/>' % (x1, y1, x2, y2)

SVG = {}

# 1. три круга
SVG["venn"] = svg(250,
    '<circle cx="125" cy="95" r="72" fill="rgba(47,91,234,.30)"/><circle cx="215" cy="95" r="72" fill="rgba(26,157,90,.30)"/><circle cx="170" cy="165" r="72" fill="rgba(240,176,80,.35)"/>'
    + tx(85, 70, "Бизнес", "", "middle", 12, True) + tx(85, 84, "приносит деньги", "m", "middle", 9)
    + tx(255, 70, "Пользователи", "", "middle", 12, True) + tx(255, 84, "им это нужно", "m", "middle", 9)
    + tx(170, 212, "Технологии", "", "middle", 12, True) + tx(170, 225, "это можно сделать", "m", "middle", 9)
    + tx(170, 118, "Успешный|продукт", "", "middle", 11, True),
    "Три круга: бизнес, технологии, пользователи. В пересечении успешный продукт")

# 2. front / API / back
SVG["stack"] = svg(112,
    box(10, 20, 66, 42, "Front-end") + box(94, 20, 66, 42, "API") + box(178, 20, 66, 42, "Back-end") + box(262, 20, 66, 42, "База|данных")
    + arrow(76, 41, 94, 41) + arrow(160, 41, 178, 41) + arrow(244, 41, 262, 41)
    + tx(43, 80, "зал", "m") + tx(127, 80, "официант", "m") + tx(211, 80, "кухня", "m") + tx(295, 80, "склад", "m")
    + tx(170, 104, "Что видит пользователь → связь → логика → данные", "m", "middle", 9),
    "Схема: front-end, API, back-end, база данных")

# 3. waterfall vs agile
def _pt(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)
cx, cy, r = 246, 108, 48
arcs = ""
for a1, a2 in [(-72, -18), (18, 72), (108, 162), (198, 252)]:
    x1, y1 = _pt(cx, cy, r, a1); x2, y2 = _pt(cx, cy, r, a2)
    arcs += '<path d="M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" class="ln" marker-end="url(#ar)"/>' % (x1, y1, r, r, x2, y2)
steps = ["Требования", "Проектирование", "Разработка", "Тесты", "Выпуск"]
wf = "".join(box(8 + i * 18, 30 + i * 30, 96, 24, s, "b", 10) for i, s in enumerate(steps))
SVG["wfag"] = svg(190,
    tx(70, 16, "Waterfall: ступени", "", "middle", 11, True) + wf
    + tx(246, 16, "Agile: цикл", "", "middle", 11, True) + arcs
    + box(cx - 32, cy - 58, 64, 20, "Планируем", "b", 10) + box(cx + 24, cy - 10, 64, 20, "Делаем", "g", 10)
    + box(cx - 32, cy + 38, 64, 20, "Показываем", "b", 10) + box(cx - 88, cy - 10, 64, 20, "Учимся", "w", 10)
    + tx(cx, cy + 3, "1–4 нед", "m", "middle", 9),
    "Слева водопад из ступеней, справа цикл Agile")

# 4. CHAOS
def _bar(y, vals, cols):
    x = 20; o = ""
    for v, c in zip(vals, cols):
        w = 3 * v
        o += '<rect x="%d" y="%d" width="%d" height="30" class="%s"/>' % (x, y, w, c) + tx(x + w / 2, y + 19, "%d%%" % v, "", "middle", 11, True)
        x += w
    return o
SVG["chaos"] = svg(176,
    tx(20, 22, "Waterfall", "", "start", 11, True) + _bar(28, [14, 57, 29], ["g", "w", "r"])
    + tx(20, 88, "Agile", "", "start", 11, True) + _bar(94, [42, 49, 9], ["g", "w", "r"])
    + '<rect x="20" y="142" width="10" height="10" class="g"/>' + tx(34, 151, "успешно", "m", "start", 10)
    + '<rect x="100" y="142" width="10" height="10" class="w"/>' + tx(114, 151, "с проблемами", "m", "start", 10)
    + '<rect x="200" y="142" width="10" height="10" class="r"/>' + tx(214, 151, "провал", "m", "start", 10)
    + tx(20, 170, "Данные Standish Group: критикуются, как иллюстрацию брать можно", "m", "start", 9),
    "Столбчатая диаграмма CHAOS: успешно, с проблемами, провал для Waterfall и Agile")

# 6. Scrum поток
SVG["scrum"] = svg(222,
    box(6, 12, 62, 44, "Бэклог|продукта") + box(84, 12, 62, 44, "Планиро-|вание") + box(162, 12, 62, 44, "Бэклог|спринта") + box(240, 12, 94, 44, "Спринт|1–4 недели", "g", 11, True)
    + arrow(68, 34, 84, 34) + arrow(146, 34, 162, 34) + arrow(224, 34, 240, 34)
    + tx(334, 74, "каждый день: стендап 15 мин", "m", "end", 9)
    + arrow(287, 80, 287, 100)
    + box(240, 102, 94, 44, "Инкремент|готовая часть", "g", 11, True)
    + box(162, 102, 62, 44, "Обзор|итогов") + box(84, 102, 62, 44, "Ретро-|спектива") + box(6, 102, 62, 44, "Новые идеи|в бэклог", "n", 10)
    + arrow(240, 124, 224, 124) + arrow(162, 124, 146, 124) + arrow(84, 124, 68, 124)
    + box(6, 168, 328, 40, "Состав спринта после старта|не меняется: новое идёт в бэклог", "w", 11, True),
    "Схема Scrum: бэклог продукта, планирование, бэклог спринта, спринт, инкремент, обзор, ретроспектива")

# 8. луковица
rings = [(128, "Стратегия", "b"), (106, "Портфель", "n"), (84, "Продукт", "b"), (62, "Релиз", "n"), (40, "Спринт", "b")]
on = ""
for rr, name, c in rings:
    on += '<circle cx="170" cy="150" r="%d" class="%s"/>' % (rr, c)
for rr, name, c in rings:
    on += tx(170, 150 - rr + 15, name, "", "middle", 10, True)
on += '<circle cx="170" cy="150" r="17" class="g"/>' + tx(170, 154, "День", "", "middle", 10, True)
SVG["onion"] = svg(284, on + tx(170, 281, "каждый слой задаёт цели слоям внутри него", "m", "middle", 9), "Луковица планирования: стратегия, портфель, продукт, релиз, спринт, день")

# 9. иерархия
tree = box(120, 8, 100, 26, "Релиз", "g", 11, True)
sp = [22, 100, 178, 256]
for i, x in enumerate(sp):
    tree += box(x, 62, 62, 26, "Спринт %d" % (i + 1), "b", 10) + '<line x1="170" y1="34" x2="%d" y2="62"/>' % (x + 31)
st = [40, 104, 168]
for i, x in enumerate(st):
    tree += box(x, 116, 58, 26, "История %d" % (i + 1), "w", 10) + '<line x1="53" y1="88" x2="%d" y2="116"/>' % (x + 29)
tk = [14, 68, 122]
for i, x in enumerate(tk):
    tree += box(x, 170, 50, 24, "Задача %d" % (i + 1), "n", 9) + '<line x1="69" y1="142" x2="%d" y2="170"/>' % (x + 25)
tree += tx(262, 184, "и так для каждого|спринта и истории", "m", "middle", 9)
SVG["tree"] = svg(204, tree, "Иерархия: релиз, спринты, истории, задачи")

# 10. доска спринта
cols = [("Бэклог|продукта", 6, "n"), ("Бэклог|спринта", 4, "b"), ("Задачи", 5, "b"), ("В работе", 3, "w"), ("Готово", 2, "g")]
bd = ""
for i, (h, n, c) in enumerate(cols):
    x = 3 + i * 67
    bd += box(x, 6, 63, 32, h, "n", 10, True) + '<rect x="%d" y="42" width="63" height="148" rx="7" class="%s"/>' % (x, "w" if i == 3 else "n")
    for k in range(n):
        bd += '<rect x="%d" y="%d" width="47" height="17" rx="4" class="%s"/>' % (x + 8, 50 + k * 22, c)
SVG["board"] = svg(200, bd, "Доска спринта: бэклог продукта, бэклог спринта, задачи, в работе, готово")

# 11. MoSCoW
SVG["moscow"] = svg(138,
    tx(20, 18, "Все трудозатраты периода = 100%", "m", "start", 10)
    + '<rect x="20" y="26" width="180" height="34" class="g"/>' + tx(110, 48, "Must: до 60%", "", "middle", 11, True)
    + '<rect x="200" y="26" width="60" height="34" class="b"/>' + tx(230, 48, "Should", "", "middle", 11, True)
    + '<rect x="260" y="26" width="60" height="34" class="w"/>' + tx(290, 48, "Could ~20%", "", "middle", 10, True)
    + tx(20, 80, "Must даёт минимально рабочий продукт, остальное служит запасом", "m", "start", 9)
    + box(20, 94, 300, 30, "Won't have this time: не в этот раз, за рамками периода", "n", 11, False, True),
    "Полоса MoSCoW: Must до 60 процентов, Should, Could около 20 процентов, Won't вне рамок")

# 12. Planning Poker
cards = ""
for i, v in enumerate([1, 2, 3, 5, 8, 13, 20]):
    cards += '<rect x="%d" y="8" width="36" height="50" rx="6" class="n"/>' % (20 + i * 44) + tx(38 + i * 44, 40, str(v), "", "middle", 17, True)
def _round(y, label, vals, c, note):
    o = tx(8, y + 20, label, "m", "start", 10)
    for i, v in enumerate(vals):
        o += '<rect x="%d" y="%d" width="32" height="30" rx="5" class="%s"/>' % (66 + i * 38, y, c) + tx(82 + i * 38, y + 20, str(v), "", "middle", 14, True)
    return o + tx(228, y + 20, note, "m", "start", 10)
SVG["poker"] = svg(208,
    cards + tx(20, 78, "Пример со слайда: история «Как страховой агент, я хочу создать…»", "m", "start", 9)
    + _round(88, "Раунд 1", [3, 8, 2, 5], "r", "разброс: обсуждаем")
    + _round(126, "Раунд 2", [5, 5, 5, 8], "w", "один выбивается")
    + _round(164, "Раунд 3", [5, 5, 5, 5], "g", "сошлись: 5 очков"),
    "Карты Planning Poker и три раунда оценки: 3 8 2 5, затем 5 5 5 8, затем 5 5 5 5")

# 13. burn
SVG["burn"] = svg(168,
    tx(85, 14, "Burndown: осталось работы", "", "middle", 10, True) + tx(255, 14, "Burnup: сделано и объём", "", "middle", 10, True)
    + '<line x1="14" y1="22" x2="14" y2="124"/><line x1="14" y1="124" x2="160" y2="124"/>'
    + '<line x1="14" y1="34" x2="156" y2="118" stroke-dasharray="4 3"/>'
    + '<polyline points="14,34 44,44 74,62 104,70 130,98 156,112" class="plg"/>'
    + tx(85, 140, "пунктир: план", "m", "middle", 9)
    + '<line x1="184" y1="22" x2="184" y2="124"/><line x1="184" y1="124" x2="330" y2="124"/>'
    + '<polyline points="184,40 262,40 262,28 328,28" class="plr"/>'
    + '<polyline points="184,118 214,104 244,92 274,76 304,60 328,50" class="plg"/>'
    + tx(222, 36, "объём", "m", "middle", 9) + tx(298, 22, "объём вырос", "m", "middle", 9) + tx(262, 140, "зелёная линия: сделано", "m", "middle", 9)
    + tx(170, 162, "Burnup показывает рост объёма (scope creep), burndown его прячет", "m", "middle", 9),
    "Графики burndown и burnup")

# 14. Lean Canvas
def _lc(x, y, w, h, n, t):
    return ('<rect x="%d" y="%d" width="%d" height="%d" class="b"/>' % (x, y, w, h)
            + '<circle cx="%d" cy="%d" r="8" class="g"/>' % (x + 12, y + 12) + tx(x + 12, y + 16, str(n), "", "middle", 10, True)
            + tx(x + w / 2, y + 34, t, "", "middle", 9.5))
SVG["lean"] = svg(292,
    _lc(5, 6, 66, 184, 1, "Проблема|и аль-|терна-|тивы") + _lc(71, 6, 66, 92, 2, "Сегменты,|ранние|клиенты") + _lc(71, 98, 66, 92, 9, "Каналы")
    + _lc(137, 6, 66, 184, 8, "Ключевые|метрики") + _lc(203, 6, 66, 184, 4, "Решение") + _lc(269, 6, 66, 184, 3, "Уникальная|ценность")
    + _lc(5, 190, 165, 64, 7, "Структура издержек") + _lc(170, 190, 165, 64, 6, "Потоки прибыли")
    + tx(170, 268, "Цифры: порядок заполнения. Блока №5 (несправедливое|преимущество) в вашем бланке нет", "m", "middle", 8.5),
    "Бланк Lean Canvas: восемь блоков с номерами порядка заполнения")

# 15. CustDev + HADI
steps4 = [("Открытие|клиента", 5), ("Проверка|модели", 89), ("Создание|спроса", 173), ("Рост|компании", 257)]
cd = "".join(box(x, 8, 78, 40, t, "b", 10) for t, x in steps4) + arrow(83, 28, 89, 28) + arrow(167, 28, 173, 28) + arrow(251, 28, 257, 28)
cd += tx(170, 66, "Не подтвердилось: возвращаемся к клиенту или меняем курс (pivot)", "m", "middle", 9)
cd += tx(170, 92, "HADI-цикл проверки гипотез", "", "middle", 11, True)
cd += box(30, 102, 120, 44, "H Гипотеза|Если X, то Y", "b", 10) + box(190, 102, 120, 44, "A Действие|что сделаем", "b", 10)
cd += box(190, 164, 120, 44, "D Данные|что измерим", "w", 10) + box(30, 164, 120, 44, "I Вывод|верно или нет", "g", 10)
cd += arrow(150, 124, 190, 124) + arrow(250, 146, 250, 164) + arrow(190, 186, 150, 186) + arrow(90, 164, 90, 146)
SVG["custdev"] = svg(218, cd, "Четыре шага Customer Development и цикл HADI")

# 17. риски и стороны
rk = ""
cols_ = ["g", "g", "w", "g", "w", "r", "w", "r", "r"]
for i in range(9):
    rr, cc = divmod(i, 3)
    rk += '<rect x="%d" y="%d" width="86" height="46" class="%s"/>' % (60 + cc * 86, 8 + rr * 46, cols_[i])
rk += tx(56, 36, "высокое", "m", "end", 9) + tx(56, 82, "среднее", "m", "end", 9) + tx(56, 128, "низкое", "m", "end", 9) + tx(6, 8, "Влияние", "m", "start", 9)
rk += tx(103, 160, "низкая", "m", "middle", 9) + tx(189, 160, "средняя", "m", "middle", 9) + tx(275, 160, "высокая", "m", "middle", 9) + tx(189, 174, "Вероятность", "m", "middle", 9)
rk += '<circle cx="275" cy="31" r="9" fill="#d64545"/>' + tx(275, 35, "A", "", "middle", 10, True)
SVG["risk"] = svg(182, rk, "Матрица рисков: вероятность и влияние")
SVG["stake"] = svg(180,
    box(50, 8, 138, 64, "Держать в курсе", "b", 11) + box(190, 8, 138, 64, "Работать плотно|(заказчик)", "g", 11, True)
    + box(50, 74, 138, 64, "Минимум внимания", "n", 11) + box(190, 74, 138, 64, "Информировать|(пользователи)", "b", 11)
    + tx(6, 8, "Влияние", "m", "start", 9) + tx(46, 44, "высокое", "m", "end", 9) + tx(46, 110, "низкое", "m", "end", 9)
    + tx(119, 152, "интерес низкий", "m", "middle", 9) + tx(259, 152, "интерес высокий", "m", "middle", 9),
    "Карта заинтересованных сторон: влияние и интерес")

# 18. Kanban WIP
kb = ""
cols_k = [("Анализ", 3, 2), ("Разработка", 5, 4), ("Проверка", 2, 3), ("Тест", 4, 1)]
for i, (n, lim, cnt) in enumerate(cols_k):
    x = 6 + i * 83; over = cnt > lim
    kb += box(x, 6, 78, 34, "%s|лимит %d" % (n, lim), "r" if over else "n", 10, True) + '<rect x="%d" y="44" width="78" height="96" rx="7" class="n"/>' % x
    for k in range(cnt):
        kb += '<rect x="%d" y="%d" width="60" height="17" rx="4" class="%s"/>' % (x + 9, 52 + k * 22, "r" if over else "b")
kb += tx(170, 158, "В «Проверке» 3 задачи при лимите 2: это затор. Новую задачу не берём,", "m", "middle", 9) + tx(170, 170, "пока команда не разгрузит колонку", "m", "middle", 9)
SVG["wip"] = svg(180, kb, "Доска Kanban с лимитами WIP, в колонке проверки затор")

# HTML-вставки
SVG["uxchips"] = '<div class="chips"><span>Стратегия</span><span>Исследование</span><span>Анализ</span><span>Проектирование</span><span>Разработка</span><span>Beta</span><span>Оценка</span><span>Запуск</span></div><p class="mut">Цикл: после оценки возвращаются к исследованию.</p>'
SVG["agilechips"] = '<div class="chips"><span>люди в фокусе</span><span>заказчик рядом</span><span>команды из разных специалистов</span><span>доверие</span><span>продукт растёт частями</span><span>работа по тайм-боксам</span></div>'
SVG["tri"] = '''<div class="tri"><div><b>3 роли</b><ul><li>Владелец продукта</li><li>Scrum-мастер</li><li>Команда</li></ul></div><div><b>3 артефакта</b><ul><li>Бэклог продукта</li><li>Бэклог спринта</li><li>Инкремент</li></ul></div><div><b>6 мероприятий</b><ul><li>Организация бэклога</li><li>Спринт</li><li>Планирование</li><li>Стендап</li><li>Обзор</li><li>Ретро</li></ul></div></div>'''
SVG["persona"] = '''<div class="persona"><div class="av">Д</div><div class="pb"><b>Дмитрий, 29 лет</b><span class="mut"> менеджер по продажам, к барберу раз в 3 недели</span>
<div class="pf"><b>Цель</b> подстричься, не теряя время в рабочий день</div>
<div class="pf"><b>Боль</b> в салон не дозвониться, забывает о записи</div>
<div class="pf"><b>Поведение</b> всё делает в телефоне, пишет в мессенджерах</div>
<div class="pf"><b>Цитата</b> «Записался бы сам, если бы это занимало минуту»</div></div></div>'''

# Планирование спринта: вход -> действия -> результат
_in = ["Бэклог продукта", "Ёмкость команды (по|прошлой скорости)", "Бизнес-условия", "Стабильность технологий", "Последний инкремент", "Состояние проекта"]
_pl = '<rect x="4" y="8" width="150" height="176" rx="8" class="b"/>' + tx(79, 24, "Вход: что учитываем", "", "middle", 10, True)
_y = 34
for _t in _in:
    _n = len(_t.split("|"))
    _pl += tx(12, _y + 9, "• " + _t.replace("|", "|  "), "", "start", 9.5)
    _y += 22 if _n == 1 else 34
_pl += box(162, 52, 76, 84, "1 Изучить|(Review)|2 Обдумать|(Consider)|3 Организовать|(Organize)", "w", 9)
_pl += box(250, 52, 86, 84, "1 Цель спринта|2 Бэклог|спринта|3 План спринта", "g", 9, True)
_pl += arrow(154, 94, 162, 94) + arrow(238, 94, 250, 94)
_pl += tx(200, 150, "встреча:|2 часа на неделю", "m", "middle", 9) + tx(293, 150, "Результат", "m", "middle", 9)
SVG["plan"] = svg(192, _pl, "Планирование спринта: вход, три действия, результат")

# Velocity
_v = [40, 49, 60, 58, 62, 65]
_x0, _x1, _y0, _y1 = 40, 320, 130, 18  # 0..70
def _yy(v): return _y0 - (_y0 - _y1) * v / 70.0
_vs = ""
for _g in (0, 20, 40, 60):
    _vs += '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="var(--ln)"/>' % (_x0, _yy(_g), _x1, _yy(_g)) + tx(32, _yy(_g) + 3, str(_g), "m", "end", 9)
_pts = []
for _i, _val in enumerate(_v):
    _x = _x0 + 20 + _i * 48
    _pts.append("%d,%.1f" % (_x, _yy(_val)))
    _vs += tx(_x, 146, "Спринт %d" % (_i + 1), "m", "middle", 9) + tx(_x, _yy(_val) - 8, str(_val), "", "middle", 9, True)
_vs += '<polyline points="%s" class="plg"/>' % " ".join(_pts)
for _p in _pts:
    _a, _b = _p.split(",")
    _vs += '<circle cx="%s" cy="%s" r="3.5" fill="var(--ok)"/>' % (_a, _b)
SVG["velocity"] = svg(170, _vs + tx(170, 164, "Очки истории, закрытые за спринт (значения со слайда приблизительные)", "m", "middle", 8.5), "График скорости команды velocity по шести спринтам")

# Affinity / футболки
_sz = ["XS", "S", "M", "L", "XL"]
_sh = ""
for _i, _s in enumerate(_sz):
    _w = 36 + _i * 8
    _x = 14 + sum(36 + k * 8 + 14 for k in range(_i))
    _h = 30 + _i * 7
    _y = 92 - _h
    _sh += '<path d="M%d %d l%d -6 q%d 8 %d 0 l%d 6 l-8 12 l-6 -3 l0 %d l-%d 0 l0 -%d l-6 3 z" class="b"/>' % (_x, _y + 6, _w * 0.28, _w * 0.22, _w * 0.22, _w * 0.28, _h - 12, _w * 0.72 - 0, _h - 12) if False else '<rect x="%d" y="%d" width="%d" height="%d" rx="6" class="%s"/>' % (_x, _y, _w, _h, "g" if _i < 2 else ("w" if _i == 2 else "b"))
    _sh += tx(_x + _w / 2, _y + _h / 2 + 4, _s, "", "middle", 11, True)
_mx = 14 + sum(36 + k * 8 + 14 for k in range(2))
_sh += '<line x1="%d" y1="14" x2="%d" y2="100" stroke="#d98f1f" stroke-width="2"/><line x1="%d" y1="14" x2="%d" y2="100" stroke="#d98f1f" stroke-width="2"/>' % (_mx - 7, _mx - 7, _mx + 52 + 7, _mx + 52 + 7)
_sh += tx(60, 14, "Small (малые)", "m", "middle", 10) + tx(270, 14, "Large (большие)", "m", "middle", 10)
_sh += tx(170, 120, "1) быстро разложить истории по размерам  2) назначить оценки группам", "m", "middle", 9)
_sh += tx(170, 133, "3) пересортировать, если история оказалась не в той группе", "m", "middle", 9)
SVG["affinity"] = svg(142, _sh, "Affinity Estimation: размеры XS, S, M, L, XL, малые и большие истории")

# Niko-niko calendar
_names = ["Томас", "Хавьер", "Алехандро", "Даниэль", "Карлос"]
_days = ["Пн", "Вт", "Ср", "Чт", "Пт"]
_m = ["nrrrr", "grngg", "gngng", "gggng", "ggggg"]
_col = {"g": "#5fb04a", "n": "#6a9fd1", "r": "#e0614a"}
_nk = ""
for _c, _dn in enumerate(_days):
    _nk += tx(110 + _c * 44, 16, _dn, "m", "middle", 10)
for _r, _nm in enumerate(_names):
    _yy = 34 + _r * 36
    _nk += tx(8, _yy + 4, _nm, "", "start", 10)
    for _c, _k in enumerate(_m[_r]):
        _cx = 110 + _c * 44
        _nk += '<circle cx="%d" cy="%d" r="14" fill="%s"/>' % (_cx, _yy, _col[_k])
        _nk += '<circle cx="%d" cy="%d" r="1.8" fill="#fff"/><circle cx="%d" cy="%d" r="1.8" fill="#fff"/>' % (_cx - 5, _yy - 3, _cx + 5, _yy - 3)
        if _k == "g":
            _nk += '<path d="M%d %d q5 6 10 0" stroke="#fff" stroke-width="1.8" fill="none"/>' % (_cx - 5, _yy + 3)
        elif _k == "r":
            _nk += '<path d="M%d %d q5 -6 10 0" stroke="#fff" stroke-width="1.8" fill="none"/>' % (_cx - 5, _yy + 8)
        else:
            _nk += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#fff" stroke-width="1.8"/>' % (_cx - 5, _yy + 6, _cx + 5, _yy + 6)
_nk += '<circle cx="12" cy="222" r="6" fill="#5fb04a"/>' + tx(22, 225, "хорошо", "m", "start", 9)
_nk += '<circle cx="82" cy="222" r="6" fill="#6a9fd1"/>' + tx(92, 225, "нейтрально", "m", "start", 9)
_nk += '<circle cx="172" cy="222" r="6" fill="#e0614a"/>' + tx(182, 225, "плохо", "m", "start", 9)
_nk += tx(8, 244, "Томас четыре дня подряд грустит: повод поговорить с ним", "m", "start", 9)
SVG["niko"] = svg(254, _nk, "Календарь niko-niko: настроение пяти участников команды по дням недели")

# Product Backlog: приоритет и оценка
_pb = tx(80, 16, "Владелец продукта", "", "middle", 10, True) + tx(80, 29, "выбирает по бизнес-ценности", "m", "middle", 8.5)
_pb += tx(262, 16, "Команда разработки", "", "middle", 10, True) + tx(262, 29, "оценивает: очки или часы", "m", "middle", 8.5)
_items = [("Функция 2", "1 месяц"), ("Функция 1", "3 недели"), ("Доработка", "2 недели"), ("Функция 3", "1 месяц")]
for _i, (_n, _e) in enumerate(_items):
    _y = 42 + _i * 38
    _pb += box(40, _y, 100, 28, _n, "b", 10, True) + box(212, _y, 100, 28, _e, "w", 10) + '<line x1="140" y1="%d" x2="212" y2="%d" stroke-dasharray="3 3"/>' % (_y + 14, _y + 14)
_pb += '<line x1="20" y1="186" x2="20" y2="46" stroke="#d98f1f" stroke-width="3" marker-end="url(#ar)"/>' + tx(20, 200, "важнее", "m", "middle", 8.5)
_pb += tx(176, 200, "Бэклог продукта: сверху самое ценное", "m", "middle", 9)
SVG["pbl"] = svg(208, _pb, "Бэклог продукта: владелец продукта расставляет приоритет, команда оценивает")

# SCM: ветки
_s = '<line x1="90" y1="14" x2="90" y2="196" stroke="#2f5bea" stroke-width="3"/>'
_s += tx(90, 10, "MAINLINE: главная версия", "", "middle", 9, True)
_s += '<path d="M90 50 C90 62 200 62 200 78" fill="none" stroke="#d98f1f" stroke-width="2.5" marker-end="url(#ar)"/>'
_s += '<line x1="200" y1="78" x2="200" y2="150" stroke="#d98f1f" stroke-width="2.5"/>'
_s += '<path d="M200 150 C200 165 90 160 90 178" fill="none" stroke="#5fb04a" stroke-width="2.5" stroke-dasharray="5 3" marker-end="url(#ar)"/>'
_s += tx(200, 96, "BRANCH: ветка", "", "middle", 9, True)
_s += box(172, 104, 56, 16, "V1.0", "w", 9) + box(172, 126, 56, 16, "V1.1", "w", 9)
_s += tx(10, 46, "CHECKOUT:|взять копию", "m", "start", 8.5)
_s += tx(214, 168, "MERGE: влить|ветку обратно", "m", "start", 8.5)
_s += '<circle cx="90" cy="190" r="6" fill="#2f5bea"/>' + tx(104, 193, "HEAD: последняя версия", "m", "start", 8.5)
_s += tx(240, 108, "в ветке готовят|релиз и помечают|версии (LABEL)", "m", "start", 8.5)
SVG["scm"] = svg(206, _s, "Схема управления конфигурацией: главная линия, ветка с версиями, слияние")

# TDD
_t = box(20, 10, 130, 34, "1 Написать тест|(или переписать)", "b", 10)
_t += box(20, 70, 130, 34, "2 Проверить:|тест падает?", "w", 10)
_t += box(20, 130, 130, 34, "3 Написать рабочий код", "b", 10)
_t += box(20, 190, 130, 34, "4 Запустить все тесты", "w", 10)
_t += box(20, 250, 130, 34, "5 Почистить код", "g", 10)
_t += arrow(85, 44, 85, 70) + arrow(85, 104, 85, 130) + arrow(85, 164, 85, 190) + arrow(85, 224, 85, 250)
_t += tx(92, 120, "падает: верно", "m", "start", 8.5) + tx(92, 240, "все прошли", "m", "start", 8.5)
_t += '<path d="M150 87 L196 87 L196 27 L150 27" fill="none" class="ln" marker-end="url(#ar)"/>' + tx(204, 62, "тест сразу проходит:|значит, тест|не годится,|перепиши", "m", "start", 8.5)
_t += '<path d="M150 207 L236 207 L236 147 L150 147" fill="none" class="ln" marker-end="url(#ar)"/>' + tx(244, 182, "тесты падают:|дорабатываем код", "m", "start", 8.5)
_t += '<path d="M150 267 L326 267 L326 4 L85 4 L85 10" fill="none" stroke="#5fb04a" stroke-width="1.8" marker-end="url(#ar)"/>' + tx(320, 250, "повторить цикл", "m", "end", 8.5)
SVG["tdd"] = svg(296, _t, "Цикл TDD: написать тест, проверить падение, написать код, запустить тесты, почистить код, повторить")

# Спектр контрактов
_c = '<line x1="52" y1="62" x2="292" y2="62" stroke="#8a93b0" stroke-width="3"/>'
_pts = [(52, "Фиксированная|цена", "r", "жёстко"), (125, "Целевая|стоимость", "w", "делим риск"), (205, "Необязательный|объём", "w", "объём гибкий"), (292, "Time &|Materials", "g", "гибко")]
for _x, _n, _cl, _t in _pts:
    _c += '<circle cx="%d" cy="62" r="9" class="%s"/>' % (_x, _cl) + tx(_x, 92, _n, "", "middle", 9.5, True) + tx(_x, 116, _t, "m", "middle", 8.5)
_c += tx(10, 36, "изменения дорого", "m", "start", 9) + tx(330, 36, "изменения легко", "m", "end", 9)
_c += tx(170, 140, "чем больше неясных требований, тем ближе к правому краю", "m", "middle", 9)
SVG["contracts"] = svg(150, _c, "Спектр Agile-контрактов от фиксированной цены до Time and Materials")
