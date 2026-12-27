"""CSS — подземный комплекс, ред. 14: поэтажные планы ярусов −3/−2/−1, разрезы, ведомость. Комплект А3, эскиз."""
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Arc, Polygon
from matplotlib.backends.backend_pdf import PdfPages
import sys; sys.path[:0]=['/home/claude/tsns','/home/claude/tsns/geo']
import numpy as np
import tsns13 as TD; sys.modules['tsns11'] = TD

plt.rcParams['font.family'] = 'DejaVu Sans'
MM = 1 / 25.4
A3 = (420, 297)
ROCK = '#efeeea'
DATE = '27.12.2026'
NSHEETS = 22
VERT = ('lift', 'stair', 'shaft')
WALLS = TD.walls()

def frame(title, sheet_no, scale_txt):
    fig = plt.figure(figsize=(A3[0] * MM, A3[1] * MM))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, A3[0]); ax.set_ylim(0, A3[1]); ax.axis('off')
    ax.add_patch(Rectangle((20, 5), A3[0] - 25, A3[1] - 10, fill=False, lw=1.0))
    # штамп 185 × 40
    x0, y0 = A3[0] - 5 - 185, 5
    ax.add_patch(Rectangle((x0, y0), 185, 40, fill=False, lw=0.8))
    for yy in (15, 25, 32): ax.plot([x0, x0 + 185], [y0 + yy] * 2, lw=0.4, color='k')
    for xx in (120, 150): ax.plot([x0 + xx] * 2, [y0, y0 + 25], lw=0.4, color='k')
    ax.text(x0 + 3, y0 + 35.5, 'Central Scientific System (CSS) · Штаб-квартира, Хасли (вымышленный проект)', fontsize=7.2, va='center')
    ax.text(x0 + 3, y0 + 28.5, 'Подземный комплекс. Комплект CSS-HQ-AR-001, ред. 14', fontsize=7.2, va='center')
    ax.text(x0 + 3, y0 + 20, title, fontsize=8.6, va='center', weight='bold')
    ax.text(x0 + 3, y0 + 11.8, f'Масштаб {scale_txt}', fontsize=6.6, va='center')
    ax.text(x0 + 3, y0 + 7.2, 'Задание, правки, утверждает: И. С. (на согласовании)', fontsize=5.6, va='center'); ax.text(x0 + 3, y0 + 4.4, 'Расчёты и программа: Claude (ИИ). Чертёж построен программой plan13.py', fontsize=5.6, va='center'); ax.text(x0 + 3, y0 + 1.7, f'Совместная разработка · {DATE}', fontsize=5.6, va='center')
    ax.text(x0 + 123, y0 + 20, 'Стадия', fontsize=6, va='center'); ax.text(x0 + 140, y0 + 20, 'Эскиз', fontsize=7.5, va='center', ha='center')
    ax.text(x0 + 153, y0 + 20, 'Лист', fontsize=6, va='center'); ax.text(x0 + 165, y0 + 20, str(sheet_no), fontsize=8, va='center')
    ax.text(x0 + 172, y0 + 20, f'Листов {NSHEETS}', fontsize=6, va='center')
    ax.text(x0 + 135, y0 + 7.5, 'Protovision Electronics', fontsize=6.5, va='center', ha='center')
    ax.text(x0 + 167.5, y0 + 7.5, 'А3', fontsize=8, va='center', ha='center')
    return fig, ax

def sensor_sym(ax, x, y, lvl, sz=1.0, z=8):
    if lvl == 'low': ax.add_patch(Polygon([(x - sz, y + sz * .8), (x + sz, y + sz * .8), (x, y - sz)], closed=True, fc='#1f5fa8', ec='k', lw=0.3, zorder=z))
    elif lvl == 'high': ax.add_patch(Polygon([(x - sz, y - sz * .8), (x + sz, y - sz * .8), (x, y + sz)], closed=True, fc='#c0392b', ec='k', lw=0.3, zorder=z))
    else:
        ax.add_patch(Circle((x, y), sz * 1.15, fc='#f2c230', ec='k', lw=0.4, zorder=z)); ax.plot([x - sz * .8, x + sz * .8], [y - sz * .8, y + sz * .8], lw=0.5, color='k', zorder=z + .1); ax.plot([x - sz * .8, x + sz * .8], [y + sz * .8, y - sz * .8], lw=0.5, color='k', zorder=z + .1)

def legend(ax, x, y, sens=False):
    ax.text(x, y + 2, 'Условные обозначения', fontsize=7, weight='bold')
    items = ['wall', 'door', 'glass', 'void', 'vert', 'eq'] + (['low', 'high', 'tablo'] if sens else []) + ['fire']
    if not sens: pass
    names = ['Стена (план по сечению на высоте 1,2 м)', 'Дверь; цифра — номер по ведомости (лист 14)', 'Остеклённая стена / окно',
             'Крестом — верх высокого зала, пол которого ярусом ниже', 'Лифтовой ствол, лестница, шахта (на всех ярусах)',
             'Оборудование; цифра — номер позиции по ведомости справа',
             'Датчик кислорода у пола, 0,3 м (азот)', 'Датчик кислорода под потолком (гелий)', 'Световое табло и сирена у входа', 'Красная метка — чем тушим (лист 13)']
    names = names[:6] + (names[6:9] if sens else []) + names[9:]
    for i, (it, nm) in enumerate(zip(items, names)):
        yy = y - 4 - i * 4.7
        if it == 'wall': ax.plot([x, x + 10], [yy, yy], lw=2.2, color='k')
        elif it == 'door':
            ax.plot([x, x + 3], [yy, yy], lw=2.2, color='k'); ax.plot([x + 7, x + 10], [yy, yy], lw=2.2, color='k')
            ax.add_patch(Arc((x + 3, yy), 8, 8, theta1=0, theta2=90, lw=0.4)); ax.plot([x + 3, x + 3], [yy, yy + 4], lw=0.5, color='k')
        elif it == 'glass':
            for d in (-0.5, 0, 0.5): ax.plot([x, x + 10], [yy + d] * 2, lw=0.35, color='k')
        elif it == 'void':
            ax.add_patch(Rectangle((x, yy - 1.8), 10, 3.6, facecolor='white', edgecolor='k', lw=0.4))
            ax.plot([x, x + 10], [yy - 1.8, yy + 1.8], lw=0.3, color='k'); ax.plot([x, x + 10], [yy + 1.8, yy - 1.8], lw=0.3, color='k')
        elif it == 'vert':
            ax.add_patch(Rectangle((x, yy - 1.8), 10, 3.6, facecolor='#d6d6d6', edgecolor='k', lw=0.4, hatch='////'))
        elif it == 'eq':
            ax.add_patch(Rectangle((x + 1, yy - 1.5), 5, 3, facecolor='white', edgecolor='#555', lw=0.4))
            ax.text(x + 8.5, yy, '3', fontsize=5.5, ha='center', va='center', bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='#555', lw=0.3))
        elif it in ('low', 'high', 'tablo'): sensor_sym(ax, x + 5, yy, it, 1.5)
        elif it == 'fire': ax.text(x + 5, yy, 'ВТ', fontsize=5, color='#b91c1c', weight='bold', ha='center', va='center', bbox=dict(boxstyle='square,pad=0.15', fc='white', ec='#b91c1c', lw=.3))
        ax.text(x + 13, yy, nm, fontsize=6, va='center')

SHORT = {'1': 'Машинный зал ВОПР', '1.1': 'Аналоговый\nотсек', '3': 'Криостанция', '3.1': 'Хранилище азота и гелия', '3.3': 'Крио-\nоператорская', '4': 'Архив (диски)', '4.1': 'Архив\n(ленты)', '5.3': 'Кабельный этаж',
         '8.1': 'Трансформаторы', '8.2': 'Батареи', '8.3': 'Дизели', '8.4': 'Топливо', '9.1': 'Холод', '9.2': 'Вентиляция', '8.5': 'Трансформаторы', '8.6': 'Батареи', '8.7': 'Дизели', '8.8': 'Топливо', '0.9': 'Санузлы', '0.10': 'Санузлы', '6.3': 'Юристы совета', 'Д1': 'Дочерняя 1', 'Д2': 'Дочерняя 2', 'Д3': 'Дочерняя 3', '0.6': 'Нижняя галерея, запад', '0.7': 'Галерея дочерних', '10': 'Склад', '12.1': 'Технический\nотдел', 
         '5.4': 'Инструк-\nтаж', '5.5': 'Журналы', '5.6': 'Отдых\nоператоров', '5.7': 'Проек-\nционная', 'Ф.1': 'Зал совета\nдиректоров', 'Ф.2': 'Председ.\nсовета дир.', 'Ф.3': 'Приёмная\nфонда', 'Ф.4': 'Председ.\nнауч. совета', 'Ф.5': 'Бухгалте-\nрия, кадры', '5.2': 'Фойе', '12.3': 'Дежурная мастерская', '12.4': 'Кибербезо-\nпасность', '12.5': 'Разбор не-\nисправностей', '0.1': 'Магистральная галерея', '5': 'Операционный зал', '1.2': 'Галерея наблюдения', '7.1': 'Операторские', '7.2': 'Нач. смены', '7.2а': 'Планёрка',
         '7.3': 'Пост охраны', '7.13': 'Серверная охраны', '7.14': 'Раздевалки, отдых охраны', '7.15': 'Медпункт', '7.16': 'Санузлы', '5.1': 'Галерея для посетителей', '7.4': 'Связь', '7.5': 'Шифроваль-\nная', '7.6': 'Радио',
         '7.17': 'Отдых смены', '7.7': 'Конференц-зал 1', '7.0': 'Вестибюль', '7.8': 'Конференц-зал 2', '7.9': 'Переговор-\nные', '7.10': 'Юристы', '7.11': 'Столовая', '7.12': 'Санузлы', '2': 'Лифты', '2.1': 'Холл', '2.2': 'Холл', '2.3': 'Холл', '0.5': 'Электро-\nкары', 'К2.1': 'Буфет', 'К1.1': 'Ожидание', '6': 'Холл\nсовета', '6.1': 'Конференц-зал\nсовета', '6.2': 'Отдых совета', '7.18а': 'Приёмная', '7.18': 'Директор', '7.19': 'Консультанты,\nпосланники'}
def plan_sheet(pdf, t, region, sheet_no, title, cuts=True, legend_pos=None, pos_list_x=None, k=2.0, scale='1:500', detail=False):
    fig, ax = frame(title, sheet_no, scale)
    x0r, y0r, x1r, y1r = region
    OX = 28 - x0r * k; BY = 74 if t == 0 and not detail else 106; OY = BY - y0r * k
    P = lambda x, y: (OX + x * k, OY + y * k)
    clip = Rectangle(P(x0r, y0r), (x1r - x0r) * k, (y1r - y0r) * k, transform=ax.transData)
    ax.add_patch(Rectangle(P(x0r, y0r), (x1r - x0r) * k, (y1r - y0r) * k, facecolor=ROCK, edgecolor='#aaa', lw=0.3, ls=(0, (6, 3))))
    zf = TD.TIERS[t][2]
    def clipadd(o, z=2): o.set_zorder(z); ax.add_patch(o); o.set_clip_path(clip); return o
    rooms = TD.rooms_on(t)
    for r, kind in rooms:
        x, y, w, h = r['x'], r['y'], r['w'], r['h']
        vert = r['kind'] in VERT
        clipadd(Rectangle(P(x, y), w * k, h * k, facecolor='#d6d6d6' if vert else 'white', edgecolor='none', hatch='////' if vert else None, lw=0.3), 2)
        if kind == 'void' and not vert:
            for a, b in (((x, y), (x + w, y + h)), ((x, y + h), (x + w, y))):
                l, = ax.plot(*zip(P(*a), P(*b)), lw=0.3, color='#666', zorder=2.5); l.set_clip_path(clip)
    if t == 2:  # галерея 5.1 лежит внутри второго света зала 5 — закрасить её поверх
        r = next(q for q in TD.R if q['no'] == '5.1'); clipadd(Rectangle(P(r['x'], r['y']), r['w'] * k, r['h'] * k, facecolor='white', edgecolor='none'), 2.6)
    # стены по сечению 1,2 м
    seen = set(); zc = zf + 1.2
    for w in WALLS:
        if w['tier'] != t or not (w['z'][0] <= zc <= w['z'][1]): continue
        key = (round(w['s'][0], 2), round(w['s'][1], 2), round(w['s'][2], 2), round(w['s'][3], 2), w['typ'])
        if key in seen: continue
        seen.add(key)
        (a, b), (c, d) = P(w['s'][0], w['s'][1]), P(w['s'][2], w['s'][3])
        if w['typ'] == 'wall':
            l, = ax.plot([a, c], [b, d], lw=2.0, color='k', solid_capstyle='projecting', zorder=4); l.set_clip_path(clip)
        else:
            horiz = abs(b - d) < 1e-6
            for dd in (-0.45, 0, 0.45):
                l, = ax.plot([a, c] if horiz else [a + dd, c + dd], [b + dd, d + dd] if horiz else [b, d], lw=0.35, color='k', zorder=4); l.set_clip_path(clip)
    # двери: створки, номер по ведомости; ворота шире 3,2 м — откатные
    for o in TD.O:
        if o['tier'] != t or o['typ'] != 'door': continue
        x0, y0, x1, y1 = o['seg']; L = math.hypot(x1 - x0, y1 - y0); hz = abs(y0 - y1) < 1e-6; ty = o['dt']
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        if not (x0r <= mx <= x1r and y0r <= my <= y1r): continue
        col = {'В1': '#9a3412', 'В2': '#9a3412', 'П1': '#b91c1c', 'Б1': '#b91c1c', 'Э1': '#15803d', 'Г1': '#1d4ed8'}.get(ty, 'k')
        if ty in ('В1',):
            q = Rectangle(P(x0 + L * .5, y0 + .35), L * k, .5 * k, fc=col, ec='none', alpha=.75, zorder=4.6) if hz else Rectangle(P(x0 + .35, y0), .5 * k, L * k, fc=col, ec='none', alpha=.75, zorder=4.6); ax.add_patch(q)
            ax.plot(*zip(P(x0, y0), P(x1, y1)), lw=1.1, color=col, zorder=4.6)
        elif ty == 'Л0': ax.plot(*zip(P(x0, y0), P(x1, y1)), lw=1.0, color='#666', zorder=4.6)
        else:
            n = 2 if L > 1.65 else 1; l = L / n
            for j in range(n):
                if hz: c = P(min(x0, x1) + (L if j else 0), y0); th = (0, 90) if j == 0 else (90, 180); ax.plot([c[0]] * 2, [c[1], c[1] + l * k], lw=.7, color=col, zorder=4.6)
                else: c = P(x0, min(y0, y1) + (L if j else 0)); th = (0, 90) if j == 0 else (270, 360); ax.plot([c[0], c[0] + l * k], [c[1]] * 2, lw=.7, color=col, zorder=4.6)
                ax.add_patch(Arc(c, 2 * l * k, 2 * l * k, theta1=th[0], theta2=th[1], lw=.4, color=col, zorder=4.6))
        if ty != 'Л0':
            a, b = P(mx, my); ax.text(a + (0 if hz else -1.6), b - (1.6 if hz else 0), str(o['n']), fontsize=3.6 if k < 3 else 5, color=col, ha='center', va='center', zorder=9, bbox=dict(boxstyle='square,pad=0.05', fc='white', ec='none', alpha=.8))
    # оборудование
    first = {}
    for e in TD.EQ:
        if e['tier'] != t or e['pos'] is None: continue
        if e['typ'] == 'cyl': o = Circle(P(e['x'] + e['w'] / 2, e['y'] + e['h'] / 2), e['w'] / 2 * k, facecolor='white', edgecolor='#444', lw=0.4)
        else: o = Rectangle(P(e['x'], e['y']), e['w'] * k, max(e['h'] * k, 0.5), facecolor='white', edgecolor='#444', lw=0.4)
        clipadd(o, 3)
        rr = next((r for r, _ in rooms if r['tier'] == t and r['x'] <= e['x'] + 0.01 and e['x'] < r['x'] + r['w'] and r['y'] <= e['y'] + 0.01 and e['y'] < r['y'] + r['h']), None)
        key = (e['pos'], rr['no'] if rr else '')
        if key not in first: first[key] = e
    for (pos, _), e in first.items():
        cx, cy = P(e['x'] + e['w'] / 2, e['y'] + e['h'] / 2)
        if x0r <= e['x'] <= x1r and y0r <= e['y'] <= y1r:
            ax.text(cx, cy, str(pos), fontsize=5.3, ha='center', va='center', zorder=6,
                    bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='#555', lw=0.3))
    if t == 1:   # ступени амфитеатра
        for s_ in TD.STEPS:
            a, b = P(s_['x0'], s_['y1']); c, _ = P(s_['x1'], 0)
            ax.plot([a, c], [b, b], lw=0.35 if s_['kind'] == 'tread' else 0.6, color='k', zorder=2.8)
            if s_['kind'] == 'tread': ax.plot([a, a], [b, b - 0.3 * k], lw=0.35, color='k', zorder=2.8); ax.plot([c, c], [b, b - 0.3 * k], lw=0.35, color='k', zorder=2.8)
    if t == 0:
        for q in TD.SENS:
            if x0r < q['x'] < x1r and y0r < q['y'] < y1r: sensor_sym(ax, *P(q['x'], q['y']), q['lvl'], 1.5 if detail else 0.8)
    # номера помещений
    for r, kind in rooms:
        if kind != 'own' and r['kind'] not in VERT:
            if kind == 'void':
                cx, cy = P(r['x'] + r['w'] / 2, (r['y'] + 4.5) if r['no'] == '1' else (min(r['y'] + r['h'] / 2, y1r - 3.5) + (4 if r['no'] == '5' else 0)))
                if x0r < r['x'] + r['w'] / 2 < x1r and (y0r < r['y'] < y1r - 5):
                    ax.text(cx, cy, f'верхняя часть пом. {r["no"]}\n(пол — ярус −3)' if r['no'] != '5' else 'верхняя часть\nзала 5 (пол — ярус −2)', fontsize=5.8, ha='center', va='center', color='#444', zorder=6,
                            bbox=dict(boxstyle='square,pad=0.2', fc='white', ec='none'))
            continue
        if r['kind'] in ('conn', 'pass'): continue
        if r['kind'] in VERT and r['tier'] != t and False: continue
        cx, cy = r['x'] + r['w'] / 2, r['y'] + r['h'] / 2
        if r['no'] == '0.1': cx = 24 if x0r < 0 else 124
        if r['no'] == '0.2': cx = 74 if x0r < 0 else 118
        if r['no'] in ('К1', 'К2'): cx = r['x'] + 3
        if r['no'] == '1': cy = r['y'] + 3.5
        if r['no'] == '5' and t == 1: cy = r['y'] + 3
        if r['no'] == '3': cy = r['y'] + 9.5
        if r['no'] == '3.2' and detail: cx = r['x'] + 2.5
        if r['no'] == '3.1': cy = r['y'] + 1.6
        if not (x0r < cx < x1r and y0r < cy < y1r - 0.5): continue
        px, py = P(cx, cy)
        rad = 2.6 if len(r['no']) <= 3 else 3.1
        if r['kind'] in ('corr',) and r['h'] <= 4 and r['w'] > r['h']: rad = 1.9
        ax.add_patch(Circle((px, py), rad, facecolor='white', edgecolor='k', lw=0.5, zorder=7))
        ax.text(px, py, r['no'], fontsize=5.6 if rad < 2.5 else 6.2, ha='center', va='center', zorder=8)
        nm = SHORT.get(r['no']); tag = TD.FIRE.get(r['no']) if r['kind'] == 'room' else None
        if tag: ax.text(px + rad + .5, py + .2, tag, fontsize=4.3, color='#b91c1c', weight='bold', ha='left', va='center', zorder=9, bbox=dict(boxstyle='square,pad=0.08', fc='white', ec='#b91c1c', lw=.25))
        if nm: ax.text(px, py - rad - 0.7, nm, fontsize=4.7, ha='center', va='top', linespacing=1.0, zorder=8, bbox=dict(boxstyle='square,pad=0.12', fc='white', ec='none', alpha=.88))
    if t == 0 and x0r < -20:
        a, b = P(-46, 60); ax.annotate('', xy=(a - 4, b), xytext=(a + 10, b), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'), zorder=9)
        ax.text(a - 5, b + 21, 'тоннель к порталу\n≈ 616 м, уклон 0,3 %\nк выходу', fontsize=6, zorder=9)
    if t == 2 and x1r > 200:                           # комнаты дочерних комплексов (лист 3)
        for x_, m_ in ((158, 0), (192, 1)):
            for a_, b_, w_, h_, n_ in ((0, 0, 13, 7, 1), (0, 7, 13, 8, 2), (0, 15, 13, 9, 3), (0, 24, 13, 8, 5), (0, 32, 13, 12, 6), (17, 0, 13, 7, 12), (17, 7, 13, 11, 8), (17, 18, 13, 6, 9), (17, 26.2, 13, 5, 10), (17, 31.2, 13, 5.8, 11), (17, 37, 6, 7, 7), (23, 37, 7, 7, 13)):
                q_ = x_ + (30 - a_ - w_ if m_ else a_); ax.add_patch(Rectangle(P(q_, 68 + b_), w_ * k, h_ * k, fc='none', ec='k', lw=.8, zorder=3.5)); ax.text(*P(q_ + w_ / 2, 68 + b_ + h_ / 2), str(n_), fontsize=6, ha='center', va='center', zorder=6)
    # линии разрезов
    if detail: cuts = False
    if cuts:
        for xc, nm in ((40, '1'), (73, '2')):
            if not (x0r < xc < x1r): continue
            a, b = P(xc, y0r - 1); c, d = P(xc, y1r + 1)
            ax.plot([a, a], [b - 3, b + 6], lw=1.4, color='k', zorder=9); ax.plot([c, c], [d - 6, d + 3], lw=1.4, color='k', zorder=9)
            ax.annotate('', xy=(a - 5, b - 2), xytext=(a, b - 2), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
            ax.annotate('', xy=(c - 5, d + 2), xytext=(c, d + 2), arrowprops=dict(arrowstyle='-|>', lw=0.8, color='k'))
            ax.text(a - 7, b - 2, nm, fontsize=8, ha='center', va='center', weight='bold')
            ax.text(c - 7, d + 2, nm, fontsize=8, ha='center', va='center', weight='bold')
    # отметка, север, масштабная линейка
    tx, ty = P(x0r, y1r)
    ax.text(tx, ty + 9, f'План яруса {TD.TIERS[t][1]}  ·  отм. пола +{TD.TIERS[t][3]:.3f}', fontsize=10, weight='bold')
    nx, ny = P(x1r, y1r); nx -= 6; ny += 1
    ax.annotate('', xy=(nx, ny + 6), xytext=(nx, ny), arrowprops=dict(arrowstyle='-|>', lw=1.0, color='k'))
    ax.text(nx, ny + 7, 'С', fontsize=8, ha='center', weight='bold')
    sx, sy = tx + 100, ty + 13
    for i in range(5):
        ax.add_patch(Rectangle((sx + i * 10 * k, sy), 10 * k, 1.6, facecolor='k' if i % 2 == 0 else 'white', edgecolor='k', lw=0.4))
        ax.text(sx + i * 10 * k, sy - 3, str(i * 10), fontsize=5.5, ha='center')
    ax.text(sx + 50 * k, sy - 3, '50 м', fontsize=5.5, ha='center')
    # ведомость позиций (только те, что на листе)
    used = sorted({p for (p, _), e in first.items() if x0r <= e['x'] <= x1r and y0r <= e['y'] <= y1r})
    lx = 306
    ly = 262 if t == 0 and not detail else 97
    ax.text(lx, ly, 'Позиции оборудования на листе', fontsize=7, weight='bold')
    dy = 3.6 if len(used) <= 11 else 3.1 if t == 0 and not detail else 45 / len(used)
    for i, p in enumerate(used):
        nm = TD.POS[p] if len(TD.POS[p]) <= 44 else TD.POS[p][:42] + '…'
        ax.text(lx, ly - 5 - i * dy, f'{p:>2}', fontsize=5.6, weight='bold')
        ax.text(lx + 5, ly - 5 - i * dy, nm, fontsize=5.6)
    # помещения на листе — короткий список
    legend(ax, 28, BY - 9, sens=(t == 0))
    rx = 150; ry = BY - 9; col = 13
    if t == 0 and not detail: rx = lx; ry = ly - 5 - len(used) * dy - 6; col = 40
    lst = [r for r, kind in rooms if kind == 'own' and r['kind'] not in ('conn', 'pass') and r['y'] + r['h'] > y0r and r['y'] < y1r and x0r < r['x'] + r['w'] / 2 < x1r]
    lst += [r for r in TD.R if r['kind'] in VERT and (r['tier'] == t or r['tier'] == 0 and r['hgt'] > 10) and x0r < r['x'] < x1r and r not in lst]
    ax.text(rx, ry, 'Помещения на листе (подробно — лист 12)', fontsize=7, weight='bold')
    pr = min(3.6, (ry - 5 - 47) / max(1, min(len(lst), col) - 1))
    for i, r in enumerate(lst[:col * 2]):
        c, rw = divmod(i, col)
        nm = r['name'] if len(r['name']) <= 38 else r['name'][:36] + '…'
        ax.text(rx + c * 78, ry - 5 - rw * pr, r['no'], fontsize=5.4, weight='bold')
        ax.text(rx + c * 78 + 7, ry - 5 - rw * pr, nm, fontsize=5.4)
    if detail:
        n = {l: sum(q['lvl'] == l for q in TD.SENS if not q['room'].startswith('9.')) for l in ('low', 'high', 'tablo')}
        for i, s_ in enumerate(['Газовая безопасность криогенной зоны',
            f"Датчиков у пола — {n['low']}, под потолком — {n['high']}, табло с сиреной — {n['tablo']}. Сигнал — на пульт 31, в операционный зал и на пост охраны.",
            'Ниже 19,5 % O₂: табло «НЕ ВХОДИТЬ», сирена, вытяжка включается сама. Из зоны выходят все.',
            'Вытяжка 32 → шахта В1: 6 объёмов/ч, ≈ 79 тыс. м³/ч на пом. 3, 3.1, 3.2. Забор у пола и под потолком.',
            'Вентиляторы — 100 % рабочий + 100 % резервный, питание от дизелей. Приток — из галереи 0.1.',
            'Двери сбоек в криогенной зоне — газонепроницаемые, самозакрывающиеся. Выходов из пом. 3 — три.']):
            ax.text(28, 38 - i * 4.8, s_, fontsize=6.4, weight='bold' if i == 0 else 'normal')
    pdf.savefig(fig); fig.savefig(f'/home/claude/tsns/s13_{sheet_no}.png', dpi=110); plt.close(fig)

def amphi_sheet(pdf, sheet_no):
    fig, ax = frame('Операционный зал 5: амфитеатр', sheet_no, '1:200')
    k = 5.0; OX, OY = 40, 118; P = lambda x, y: (OX + (x - 24) * k + 14, OY + (y - 32) * k)
    ax.text(OX, OY + 28 * k + 9, 'План на отм. +801.000', fontsize=10, weight='bold')
    ax.add_patch(Rectangle(P(24, 32), 28 * k, 28 * k, fc='white', ec='k', lw=2))
    for s_ in TD.STEPS:
        w, h = (s_['x1'] - s_['x0']) * k, (s_['y1'] - s_['y0']) * k
        if s_['kind'] == 'plat':
            i = round(s_['z'] / TD.STEP); ax.add_patch(Rectangle(P(s_['x0'], s_['y0']), w, h, fc=str(1 - 0.045 * i), ec='k', lw=0.6))
            ax.text(P(27.3, 0)[0], P(0, s_['y1'])[1] - 3.6, f"+{801 + s_['z']:.3f}", fontsize=6.5)
    for s_ in TD.STEPS:
        if s_['kind'] == 'tread': ax.add_patch(Rectangle(P(s_['x0'], s_['y0']), (s_['x1'] - s_['x0']) * k, 0.3 * k, fc='white', ec='k', lw=0.4))
    ax.text(P(27.3, 0)[0], P(0, 55.2)[1], '+801.000', fontsize=6.5)
    for a0, a1 in TD.AISLES:
        xm = (a0 + a1) / 2; ax.annotate('', xy=P(xm, 35.5), xytext=P(xm, 53), arrowprops=dict(arrowstyle='-|>', lw=0.7, color='k')); ax.text(P(xm, 0)[0], P(0, 53.4)[1], 'подъём', fontsize=6, ha='center')
    for e in TD.EQ:
        if e['pos'] == 16:
            ax.add_patch(Rectangle(P(e['x'], e['y']), e['w'] * k, e['h'] * k, fc='white', ec='k', lw=0.7)); n = int(e['w'] / 1.6)
            for q in range(n): ax.add_patch(Circle(P(e['x'] + 0.8 + q * 1.6, e['y'] - 0.5), 0.28 * k, fc='white', ec='k', lw=0.4))
            ax.text(*P(e['x'] + e['w'] / 2, e['y'] + 0.7), f'{n} мест', fontsize=6.5, ha='center', va='center')
        if e['pos'] == 17: ax.add_patch(Rectangle(P(e['x'], e['y']), e['w'] * k, e['h'] * k, fc='k')); ax.text(*P(38, 58.2), 'экран 22 × 7 м', fontsize=7, ha='center')
    for a0, a1 in ((24.6, 26.6), (49.4, 51.4)): ax.plot(*zip(P(a0, 60), P(a1, 60)), lw=3.2, color='white', zorder=5); ax.text(*P((a0 + a1) / 2, 60.6), 'выход 2,0 м', fontsize=6, ha='center')
    ax.plot(*zip(P(24, 38), P(52, 38)), lw=0.7, color='k', ls=(0, (6, 3))); ax.text(*P(38, 36), 'над этой частью — балкон для посетителей 5.1', fontsize=6.5, ha='center')
    for a, b, l in ((24, 27, '3,0'), (27, 49, '22,0'), (49, 52, '3,0')):
        y = OY - 7; ax.annotate('', xy=(P(b, 0)[0], y), xytext=(P(a, 0)[0], y), arrowprops=dict(arrowstyle='<|-|>', lw=0.5, color='k')); ax.text((P(a, 0)[0] + P(b, 0)[0]) / 2, y + 1.5, l, fontsize=6.5, ha='center')
    # разрез вдоль зала
    X0, Y0 = 245, 180; S = lambda y, z: (X0 + (y - 32) * k, Y0 + z * k)
    ax.text(X0, Y0 + 64, 'Разрез вдоль зала (юг — север)', fontsize=10, weight='bold')
    prof = [(32, 0), (32, 1.8)]
    for i, y in enumerate(reversed(TD.EDGES)): z = (4 - i) * TD.STEP; prof += [(y, z), (y, z - 0.15), (y + .3, z - 0.15), (y + .3, z - .3), (y + .6, z - .3), (y + .6, z - .45)]
    prof += [(60, 0)]
    ax.add_patch(Polygon([S(*q) for q in prof], closed=True, fc='#d0cec8', ec='k', lw=0.8)); ax.add_patch(Rectangle(S(32, 0), 28 * k, 11 * k, fill=False, ec='k', lw=1.6))
    ax.add_patch(Rectangle(S(32, 5.55), 6 * k, 0.45 * k, fc='#888', ec='k', lw=0.5)); ax.text(*S(35, 7.6), 'балкон 5.1', fontsize=6.5, ha='center'); ax.plot(*zip(S(38, 6), S(38, 11)), lw=0.8, color='k')
    ax.add_patch(Rectangle(S(59.3, 1), 0.4 * k, 7.0 * k, fc='k')); ax.text(*S(58.8, 9.2), 'экран', fontsize=6.5, ha='right')
    for i in range(4):
        y = 53 - i * 4.5; z = i * TD.STEP; ax.add_patch(Rectangle(S(y, z), 1.4 * k, 1.1 * k, fc='white', ec='k', lw=0.6)); eye = (y - 0.5, z + 1.2)
        ax.add_patch(Circle(S(*eye), 0.8, fc='k')); ax.plot(*zip(S(*eye), S(59.3, 1.0)), lw=0.4, color='#1f5fa8')
    notes = ['Амфитеатр', '1. Четыре ряда пультов, между рядами подъём 0,45 м.', '2. В двух боковых проходах — ступени 0,15 × 0,30 м, ширина 2,0 м, перила.',
             '3. Кромки подсвечены и отмечены жёлтой полосой.', '4. Синие линии — взгляд сидящего на низ экрана: мониторы', '    опущены ниже глаз, экран виден целиком с любого ряда.', '5. Два выхода по 2,0 м — по бокам экрана. Раньше двери', '    открывались за экран, исправлено.',
             '6. Первый ряд — без ступеней, туда можно на коляске.', '7. Ширина 28 м вместо 36: мест 46 вместо 61. По бокам — комнаты', '    инструктажа, журналов и отдыха операторов.']
    for i, s_ in enumerate(notes): ax.text(245, 150 - i * 5, s_, fontsize=6.8, weight='bold' if i == 0 else 'normal')
    pdf.savefig(fig); fig.savefig(f'/home/claude/tsns/s13_{sheet_no}.png', dpi=110); plt.close(fig)

def section_sheet(pdf, sheet_no):
    fig, ax = frame('Разрезы 1-1 и 2-2', sheet_no, '1:500')
    k = 2.0
    def draw(xc, Y0, title, ylo=8, yhi=110):
        OX = 40 - ylo * k; OY = Y0
        P = lambda y, z: (OX + y * k, OY + z * k)
        ax.add_patch(Rectangle(P(ylo, -3), (yhi - ylo) * k, 27 * k, facecolor=ROCK, edgecolor='none'))
        rs = [r for r in TD.R if r['x'] < xc < r['x'] + r['w']]
        for r in rs:
            vert = r['kind'] in VERT
            ax.add_patch(Rectangle(P(r['y'], r['z0']), r['h'] * k, r['hgt'] * k, facecolor='#d6d6d6' if vert else 'white', hatch='////' if vert else None,
                                   edgecolor='k', lw=1.1, zorder=3))
            if r['no'] == '5':
                for s_ in TD.STEPS:
                    if s_['kind'] == 'plat': ax.add_patch(Rectangle(P(s_['y0'], 6), (s_['y1'] - s_['y0']) * k, s_['z'] * k, fc='#bbb', ec='k', lw=0.5, zorder=4))
            if r['kind'] not in ('conn', 'pass'):
                px, py = P(r['y'] + r['h'] / 2, r['z0'] + min(r['hgt'] / 2, 2.2) + (7 if r['no'] in ('1', '2') else 0) + (3.5 if r['no'] == '5' else 0))
                ax.add_patch(Circle((px, py), 2.6, facecolor='white', edgecolor='k', lw=0.5, zorder=7))
                ax.text(px, py, r['no'], fontsize=5.8, ha='center', va='center', zorder=8)
        if xc == 73:  # ствол уходит на поверхность
            r = next(q for q in TD.R if q['no'] == '2'); a, b = P(r['y'], r['z0'] + r['hgt']); c, _ = P(r['y'] + r['h'], 0)
            for xx in (a, c): ax.plot([xx, xx], [b, b + 10], lw=1.1, color='k', ls=(0, (3, 2)))
            ax.text(c + 3, b + 4, 'ствол 2 — на поверхность, в здание\nНаучного совета (108 м от яруса −3),\nполностью — на листе 17', fontsize=5.8, ha='left')
        for ti, nm, zf, ab in TD.TIERS:
            a, b = P(ylo, zf); c, _ = P(yhi, zf)
            ax.plot([a - 6, c + 2], [b, b], lw=0.3, color='#555', ls=(0, (6, 2, 1, 2)), zorder=1)
            ax.plot([a - 14, a - 6], [b, b], lw=0.5, color='k'); ax.add_patch(Polygon([(a - 9, b), (a - 7.5, b + 1.8), (a - 10.5, b + 1.8)], closed=True, fc='k'))
            ax.text(a - 14, b + 2.6, f'+{ab:.3f}', fontsize=5.6); ax.text(a - 14, b - 3.4, f'ярус {nm}', fontsize=5.4, color='#333')
        ax.text(P(ylo, 0)[0], P(0, 25)[1], title, fontsize=9, weight='bold')
        a, _ = P(ylo, 0); c, _ = P(yhi, 0)
        ax.text(a, OY - 10, 'юг', fontsize=6); ax.text(c, OY - 10, 'север', fontsize=6, ha='right')
    draw(40, 215, 'Разрез 1-1 (по оси x = 40 м: машинный зал ВОПР, операционный зал)')
    draw(73, 112, 'Разрез 2-2 (по оси x = 73 м: лифтовой ствол, конференц-зал совета, отсек 1.1)')
    x = 254; y = 270
    notes = ['Примечания к разрезам',
             '1. Высота яруса 6,0 м (от пола до пола): чистая высота',
             '   помещений 3,2–4,5 м, остальное — перекрытие и',
             '   инженерные сети под потолком.',
             '2. Машинный зал 1 занимает три яруса (18 м) — место',
             '   под краны для монтажа криостатов.',
             '3. Операционный зал 5 двухсветный (11 м): пол на ярусе −2,',
             '   галерея для посетителей 5.1 — балкон на ярусе −1',
             '   за стеклянной стеной.',
             '4. С ярусом −2 зал 1 связан только галереей наблюдения',
             '   1.2 за стеклом — входа в зал оттуда нет.',
             '5. Криогенная станция 3 и хранилище 3.1 — 10 м,',
             '   заходят на ярус −2 (над ними помещений нет).',
             '6. Скала между галереей 0.1 и залами 1–4 — 18 м.', '7. От пола яруса −3 до поверхности: под главным',
             '   комплексом больше 100 м, под Д2 — около 90 м.']
    for i, s in enumerate(notes): ax.text(x, y - i * 4.6, s, fontsize=6.4, weight='bold' if i == 0 else 'normal')
    pdf.savefig(fig); fig.savefig(f'/home/claude/tsns/s13_{sheet_no}.png', dpi=110); plt.close(fig)

def table_sheet(pdf, sheet_no):
    fig, ax = frame('Ведомость помещений. Общие указания', sheet_no, '—')
    rows = [r for r in TD.R if r['kind'] not in ('conn', 'pass')]; VR = 3.4
    order = {'2': 0, 'Л1': 1, 'Л2': 2, 'Л3': 3}
    rows.sort(key=lambda r: (-r['tier'] if r['kind'] not in VERT else -9, order.get(r['no'], 9)))
    cols = [(0, 11, '№'), (11, 96, 'Наименование'), (107, 11, 'Ярус'), (118, 15, 'Пл., м²'), (133, 13, 'Выс., м')]
    def table(x0, y0, part):
        ax.plot([x0, x0 + 146], [y0, y0], lw=0.8, color='k')
        for cx, cw, nm in cols: ax.text(x0 + cx + 1, y0 - 3.4, nm, fontsize=6, weight='bold')
        ax.plot([x0, x0 + 146], [y0 - 5, y0 - 5], lw=0.6, color='k')
        for i, r in enumerate(part):
            yy = y0 - 5 - (i + 1) * VR
            nm = r['name'] if len(r['name']) <= 64 else r['name'][:62] + '…'
            tier = ('все' if r['hgt'] > 10 else TD.TIERS[r['tier']][1]) if r['kind'] in VERT else TD.TIERS[r['tier']][1]
            vals = [r['no'], nm, tier, f"{TD.area(r):.0f}", f"{r['hgt']:.1f}".replace('.', ',')]
            for (cx, cw, _), v in zip(cols, vals): ax.text(x0 + cx + 1, yy + 1.0, v, fontsize=5.4)
            ax.plot([x0, x0 + 146], [yy, yy], lw=0.2, color='#888')
        yb = y0 - 5 - len(part) * VR
        for cx, cw, _ in cols + [(146, 0, '')]: ax.plot([x0 + cx] * 2, [y0, yb], lw=0.4, color='k')
    half = (len(rows) + 1) // 2
    table(28, 285, rows[:half]); table(180, 285, rows[half:])
    # итоги
    y = 80; x = 28
    ax.text(x, y + 6, 'Площади по ярусам (без сбоек)', fontsize=7, weight='bold')
    tot = 0
    for t in range(3):
        a = sum(TD.area(r) for r in TD.R if r['tier'] == t and r['kind'] not in VERT)
        if t == 0: a += sum(TD.area(r) for r in TD.R if r['kind'] in VERT and r['hgt'] > 10) * 3 + sum(TD.area(r) for r in TD.R if r['kind'] in VERT and r['hgt'] <= 10)
        tot += a
        ax.text(x, y - t * 4.5, f'Ярус {TD.TIERS[t][1]} (отм. +{TD.TIERS[t][3]:.3f}): {a:,.0f} м²'.replace(',', ' '), fontsize=6.5)
    ax.text(x, y - 3 * 4.5, f'Итого: ≈ {tot:,.0f} м²  (лифты, лестницы и шахта учтены на каждом ярусе)'.replace(',', ' '), fontsize=6.5, weight='bold')
    notes = ['Общие указания',
             '1. Проект вымышленный. Эскиз для обсуждения: размеры и состав помещений уточняются после расчёта ВОПР.',
             '2. Ярусы: −3 — транспорт, вычислительная техника, энергия, инженерия; −2 — операционный зал и охрана;',
             '   −1 — прибытие лифтов с поверхности, офисы, связь, посетители. Тяжёлые грузы — только по ярусу −3 из тоннеля.',
             '3. Эвакуация: семь лестниц до поверхности (Л1–Л4, Л6–Л8), подпор воздуха; расчёт путей — лист 11.',
             '4. Криогеника (пом. 1, 3, 3.1, 3.2): датчики кислорода, вытяжка в шахту В1, вход только вдвоём — лист 9.',
             '5. Энергия: два независимых центра А и Б, каждый тянет весь комплекс — листы 6 и 7.',
             '6. Пожарная защита по каждому помещению — лист 13, двери — листы 14 и 15.',
             '7. Лифты при пожаре и землетрясении опускаются на ближайший ярус и выключаются.']
    for i, s in enumerate(notes): ax.text(180, 86 if i == 0 else 81 - (i - 1) * 4.2, s, fontsize=6.1, weight='bold' if i == 0 else 'normal')
    pdf.savefig(fig); fig.savefig(f'/home/claude/tsns/s13_{sheet_no}.png', dpi=110); plt.close(fig)

exec(open('/home/claude/tsns/sheets13.py').read())
