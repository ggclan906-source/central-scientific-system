# версия 1.2: электрика на поверхности — щит совета ЩС, щит портала, розетки
OUT26=True; exec(open('elek26f.py').read())
G='sov10'; shkaf(72.85,56.19,108.0,180,'ЩС',klass=True,d=.26,w=1.9,h=2.36)
exec(open('portal26.py').read())
AR26=AREAS_T+AREAS9; exec(open('elek26r.py').read())
exec(open('seti26o.py').read())
print('розеток наверху',nr,'пропущено',nskip); json.dump(ELS,open('el_signs_o.json','w'),ensure_ascii=False)
