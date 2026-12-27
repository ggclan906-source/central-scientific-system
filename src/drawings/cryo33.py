"""Криооператорская 3.3: числа для книги рабочих мест и для живой модели (один источник)."""
import json, math
C = {}
# гелий: плотность жидкости 0,125 кг/л, теплота испарения 20,7 кДж/кг, газ ~750 объёмов
rho_he, L_he = 0.125, 20.7; rho_n2, L_n2 = 0.807, 199.0; X_he, X_n2 = 750, 700
C['Q4'] = 531.0                              # Вт на 4,2 К, с запасом 1,5 (расчёт ВОПР, цель)
C['Q4_max'] = 1071.0                         # осторожная оценка
C['n_work'] = 6; C['Q_cryo'] = C['Q4'] / 6; C['V_cryo'] = 1000.0; C['ozh'] = 1000.0
C['boil_he'] = 3600 / (rho_he * L_he * 1000)  # л/ч на 1 Вт
C['use_he'] = C['Q_cryo'] * C['boil_he']      # л/ч на криостат, если холода нет
C['lvl_norm'], C['lvl_warn'], C['lvl_stop'] = 85, 60, 30
C['t_warn'] = (C['lvl_norm'] - C['lvl_warn']) / 100 * C['V_cryo'] / C['use_he']; C['t_stop'] = (C['lvl_norm'] - C['lvl_stop']) / 100 * C['V_cryo'] / C['use_he']
C['load2'] = C['Q4'] / 2000 * 100; C['load1'] = C['Q4'] / 1000 * 100; C['load1_max'] = C['Q4_max'] / 1000 * 100
C['Q77'] = 13800.0; C['Q77d'] = 20700.0; C['az'] = 12000.0; C['use_n2'] = C['Q77'] * 3600 / (rho_n2 * L_n2 * 1000)
C['n2_tank'] = 20000.0; C['n2_store'] = 3 * C['n2_tank'] * .8; C['t_n2'] = C['n2_store'] / C['use_n2']; C['aload2'] = C['Q77'] / 24000 * 100; C['aload1'] = C['Q77'] / 12000 * 100
C['V3'] = 960 * 10.0; C['spill'] = 2000.0; C['Vgas'] = C['spill'] * X_n2 / 1000; C['o2_mix'] = 20.9 * C['V3'] / (C['V3'] + C['Vgas']); C['ach'] = 6; C['fan'] = C['V3'] * C['ach']
C['o2_floor'] = 20.9 - 1.6 * (20.9 - C['o2_mix'])                    # у пола хуже: азот тяжелее, принято ×1,6
def rec(o0, lim): return math.log((20.9 - o0) / (20.9 - lim)) / C['ach'] * 60
C['t195'] = rec(C['o2_floor'], 19.5); C['t18'] = rec(C['o2_floor'], 18.0) if C['o2_floor'] < 18 else 0; C['t205'] = rec(C['o2_floor'], 20.5)
C['hours'] = 365 * 24 * 3; C['h_person'] = C['hours'] / 15; C['h_week'] = 24 * 7 / 5
C['V1'] = 1152 * 18.0; C['o2_hall'] = 20.9 * C['V1'] / (C['V1'] + 1000 * X_he / 1000)
if __name__ == '__main__':
    for k, v in C.items(): print(f'{k:10s} {v:.4g}')
    json.dump(C, open('/home/claude/css3d/godot/cryo.json', 'w'))
