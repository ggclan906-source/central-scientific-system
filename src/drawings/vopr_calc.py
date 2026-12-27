"""ЦНС — расчёт ВОПР (вариант А: сверхпроводящее ядро). Все числа доклада берутся отсюда."""
import json, math

R = {}
# ---------------- цель
R['ops_target'] = 4.0e16        # операций/с, фаза 1 («сорок тысяч триллионов»)
R['f'] = 30e9                   # тактовая частота ядра, Гц
R['pe_ops_per_clk'] = 1         # 64-битных операций на ВЭ за такт
R['N_pe'] = R['ops_target'] / (R['f'] * R['pe_ops_per_clk'])

# ---------------- переходы и кристаллы
R['jj_logic'] = 1.0e5           # переходов в логике одного ВЭ (64-бит АЛУ + умножитель + регистры)
R['loc_mem_kB'] = 16            # локальная память ВЭ, КБ (Джозефсоновская SRAM)
R['jj_per_bit'] = 8
R['jj_mem'] = R['loc_mem_kB'] * 1024 * 8 * R['jj_per_bit']
R['jj_pe'] = R['jj_logic'] + R['jj_mem']
R['jj_total'] = R['N_pe'] * R['jj_pe']
R['density'] = 1.0e8            # переходов/см², принято для проекта (сегодня 3,8e6 показано, 4e8 — цель)
R['chip_cm2'] = 4.0             # кристалл 2 × 2 см
R['jj_chip'] = R['density'] * R['chip_cm2'] * 0.85   # 85 % площади под ВЭ
R['pe_chip_total'] = math.floor(R['jj_chip'] / R['jj_pe'])
R['pe_spare'] = 8               # запасных ВЭ на кристалл (обход неисправностей)
R['pe_chip'] = R['pe_chip_total'] - R['pe_spare']   # рабочих
R['chips'] = math.ceil(R['N_pe'] / R['pe_chip'])
R['chips_board'] = 100          # кристаллов на плате-интерпозере 30 × 30 см
R['boards'] = math.ceil(R['chips'] / R['chips_board'])
R['boards_cryo'] = 8            # плат в одном криостате
R['cryo_work'] = math.ceil(R['boards'] / R['boards_cryo'])
R['cryo_install'] = R['cryo_work'] + 1
R['cryo_max'] = 12
R['ops_per_cryo'] = R['boards_cryo'] * R['chips_board'] * R['pe_chip'] * R['f']
R['ops_max'] = (R['cryo_max'] - 1) * R['ops_per_cryo']
R['onchip_mem_TB'] = R['N_pe'] * R['loc_mem_kB'] * 1024 / 1e12

# ---------------- тепло на 4 К
R['E_sw'] = 1.0e-19             # Дж на переключение перехода
for case, act in (('cons', 1.0), ('targ', 0.1)):   # доля переключающихся за такт переходов логики
    P = R['N_pe'] * R['jj_logic'] * act * R['f'] * R['E_sw']
    R[f'P_logic_{case}'] = P
    R[f'E_op_{case}'] = P / R['ops_target']
R['mem_access_frac'] = 0.02     # доля переходов памяти, работающих за такт
R['P_mem4'] = R['N_pe'] * R['jj_mem'] * R['mem_access_frac'] * R['f'] * R['E_sw']
R['bytes_per_op'] = 0.05        # обмен с оперативной памятью на 77 К, байт на операцию
R['link_rate'] = 50e9           # бит/с на линию
R['links'] = math.ceil(R['ops_target'] * R['bytes_per_op'] * 8 / R['link_rate'])
R['W_link4'] = 0.5e-3           # тепло на линию на 4 К (выходной каскад + утечка по кабелю), Вт
R['P_links4'] = R['links'] * R['W_link4']
R['W_static_cryo'] = 10.0       # излучение и опоры на 4 К на криостат, Вт
R['P_static4'] = R['cryo_install'] * R['W_static_cryo']
R['margin'] = 1.5
for case in ('cons', 'targ'):
    s = R[f'P_logic_{case}'] + R['P_mem4'] + R['P_links4'] + R['P_static4']
    R[f'Q4_{case}'] = s; R[f'Q4d_{case}'] = s * R['margin']

# ---------------- холодильник 4,5 К
T0, T4, T77 = 300.0, 4.5, 77.0
R['carnot4'] = (T0 - T4) / T4
R['eta4'] = 0.30                # доля от Карно для крупной установки
R['wpw4'] = R['carnot4'] / R['eta4']
R['wpw4_real'] = 315.0          # по паспорту установки 1 кВт @4,5 К → 315 кВт
for case in ('cons', 'targ'):
    R[f'Pel4_{case}'] = R[f'Q4d_{case}'] * R['wpw4_real']

# ---------------- ступень 77 К
R['dram_TB'] = 128
R['dimm_GB'] = 64
R['dimms'] = R['dram_TB'] * 1000 // R['dimm_GB']
R['W_dimm77'] = 3.0
R['P_dram77'] = R['dimms'] * R['W_dimm77']
R['W_link77'] = 0.02            # приёмник/передатчик линии на 77 К
R['P_links77'] = R['links'] * R['W_link77']
R['W_shield'] = 200.0           # тепловой экран криостата
R['P_shield77'] = R['cryo_install'] * R['W_shield']
R['Q77'] = R['P_dram77'] + R['P_links77'] + R['P_shield77']
R['Q77d'] = R['Q77'] * R['margin']
R['carnot77'] = (T0 - T77) / T77
R['wpw77'] = 12.0               # реальная установка (машины Брайтона/Стирлинга)
R['Pel77'] = R['Q77d'] * R['wpw77']
R['LN2_kgday_if_bought'] = R['Q77d'] / 199e3 * 86400   # если покупать азот: теплота испарения 199 кДж/кг

# ---------------- хранилище
R['hdd_TB'] = 40
R['online_PB'] = 120            # полезно
R['ec_k'], R['ec_m'] = 8, 3     # кодирование стиранием 8+3
R['raw_PB'] = R['online_PB'] * (R['ec_k'] + R['ec_m']) / R['ec_k']
R['drives'] = math.ceil(R['raw_PB'] * 1000 / R['hdd_TB'] * 1.03)   # +3 % горячий резерв
R['jbod_bays'] = 60
R['jbods'] = math.ceil(R['drives'] / R['jbod_bays'])
R['jbod_per_rack'] = 9
R['racks_hdd'] = math.ceil(R['jbods'] / R['jbod_per_rack'])
R['W_hdd'] = 8.0
R['P_hdd'] = R['drives'] * R['W_hdd'] + R['jbods'] * 140 + R['racks_hdd'] * 2 * 800   # диски + корпуса + 2 сервера на стойку
R['hdd_MBs'] = 280
R['rebuild_h'] = R['hdd_TB'] * 1e6 / R['hdd_MBs'] / 3600
R['tape_TB'] = 40
R['tape_PB'] = 400
R['carts'] = math.ceil(R['tape_PB'] * 1000 / R['tape_TB'])
R['tape_drives'] = 24
R['tape_rate_GBs'] = R['tape_drives'] * 0.4
R['tape_fill_days'] = R['online_PB'] * 1e6 / R['tape_rate_GBs'] / 86400

# ---------------- остальная нагрузка
R['P_front'] = 150e3            # внешние серверы, сеть, шифрование
R['analog_cards'] = 2000
R['P_analog'] = R['analog_cards'] * 5.0
R['P_rest'] = 250e3             # офисы, свет, связь, охрана, лифты
for case in ('cons', 'targ'):
    it = R[f'Pel4_{case}'] + R['Pel77'] + R['P_hdd'] + R['P_front'] + R['P_analog']
    R[f'P_it_{case}'] = it
    R[f'P_cool_{case}'] = it / 4.0          # отвод тепла: холодильные машины, COP 4
    R[f'P_vent_{case}'] = 150e3
    R[f'P_site_{case}'] = it + R[f'P_cool_{case}'] + R[f'P_vent_{case}'] + R['P_rest']
    R[f'gops_w_{case}'] = R['ops_target'] / (R[f'Pel4_{case}'] + R['Pel77']) / 1e9
R['diesel_N1'] = 2 * 2.0e6

# ---------------- кислород при аварийном испарении
R['V_hall'] = 48 * 24 * 18
R['LHe_spill_L'] = 1000         # авария одного криостата
R['exp_He'] = 757
R['V_gas'] = R['LHe_spill_L'] * R['exp_He'] / 1000
R['O2_after'] = 20.9 * R['V_hall'] / (R['V_hall'] + R['V_gas'])
R['V_cryo3'] = 40 * 24 * 10       # криостанция ред. 5
R['LN2_spill_L'] = 2000
R['exp_N2'] = 694
R['V_gas3'] = R['LN2_spill_L'] * R['exp_N2'] / 1000
R['O2_after3'] = 20.9 * R['V_cryo3'] / (R['V_cryo3'] + R['V_gas3'])
R['vent_ach'] = 6               # аварийная вытяжка, объёмов в час
R['t_recover_min'] = 60 / R['vent_ach'] * math.log((20.9 - R['O2_after3']) / 0.4)   # до отклонения 0,4 % (≥ 20,5 %)

json.dump(R, open('/home/claude/tsns/vopr_calc.json', 'w'), indent=1, ensure_ascii=False)
for k, v in R.items(): print(f'{k:20s} {v:.4g}' if isinstance(v, float) else f'{k:20s} {v}')
