import re
U=[('м³/ч','m³/h'),('м³/с','m³/s'),('л/мин','L/min'),('л/с','L/s'),('л/ч','L/h'),('кВт·ч','kWh'),('Вт/м²','W/m²'),('кВт','kW'),('МВт','MW'),('кВА','kVA'),('МВА','MVA'),('А·ч','Ah'),('кВ','kV'),('мм²','mm²'),('мм','mm'),('см','cm'),('км','km'),('м²','m²'),('м³','m³'),('м/с','m/s'),('дБ','dB'),('°С','°C'),('кг','kg'),('кА','kA'),('бар','bar'),('Па','Pa'),('чел.','people'),('чел','people'),('шт.','pcs'),('га','ha'),('Вт','W'),('м','m'),('А','A'),('В','V'),('л','L'),('с','s'),('т','t'),('ч','h')]
TR=dict(zip('АБВГДЕЖЗИКЛМНОПРСТУФХЦШЭЮЯабвгдежзиклмнопрстуфцчшэюя',['A','B','V','G','D','E','Zh','Z','I','K','L','M','N','O','P','R','S','T','U','F','Kh','Ts','Sh','E','Yu','Ya','a','b','v','g','d','e','zh','z','i','k','l','m','n','o','p','r','s','t','u','f','ts','ch','sh','e','yu','ya']))
tr=lambda s:''.join(TR.get(c,c) for c in s)
PAN={'ГРЩ':'MSB','ЩЭ':'DB','ЩД':'DB-D','ЩС':'DB-S','ЩВ':'DB-V','ЩК':'DB-K','ЩХ':'DB-Kh','ЩН':'DB-N','ЩП':'DB-P'}
def code(w):
    for k,v in PAN.items():
        if w.startswith(k):
            r=w[len(k):]; return v+r.replace('З','W').replace('В','E').replace('А','A').replace('Б','B')
    if w in('КС-З','КС-В'): return {'КС-З':'CS-W','КС-В':'CS-E'}[w]
    return tr(w)
CODE=re.compile(r'^(?:ГРЩ-[АБ]|Щ[ЭДСВКХНП][\-\d]*[ЗВ]?|КС-[ЗВ]|[А-Яа-я]{1,3}\d{1,2}[а-я]?(?:\.\d+)?[а-я]?|[СПФД]\d?\.\d+[а-я]?|\d+\.\d+[а-я])$')
def auto(s):
    if CODE.match(s.strip()): return code(s)
    if re.fullmatch(r'[А-Я]',s.strip()): return tr(s)
    r=s
    for a,b in U: r=re.sub(r'(?<=[\d\s×·\-–/])'+re.escape(a)+r'(?![А-Яа-я])',b,r)
    r=re.sub(r'(?<=\d),(?=\d)','.',r)
    r=re.sub(r'(?<![А-Яа-я])(?:[А-Яа-я]{1,3}\d{1,2}[а-я]?(?:\.\d+)?|\d+\.\d+[а-я]|[СФ]\.\d+)(?![А-Яа-я\d])',lambda m:code(m.group()),r)
    return r
