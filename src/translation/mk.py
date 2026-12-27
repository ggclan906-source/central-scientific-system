import json,sys
for n in sys.argv[1:]:
    L=json.load(open(f'l_{n}.json')); E=[l.rstrip('\n').replace('\\n','\n') for l in open(f'e_{n}.txt')]
    if len(L)!=len(E):
        print(n,'НЕ СОВПАЛО',len(L),len(E))
        import re
        for i,(a,b) in enumerate(zip(L,E)):
            if set(re.findall(r'\d+',a))!=set(re.findall(r'\d+',b)): print(i,a[:70],'|',b[:70]); break
        continue
    json.dump(dict(zip(L,E)),open(f't_{n}.json','w'),ensure_ascii=False)
    import re
    for i,(a,b) in enumerate(zip(L,E)):
        if sorted(re.findall(r'\d+',a))!=sorted(re.findall(r'\d+',b)): print(n,i,a[:90],'|',b[:90])
    print(n,'ok',len(L))
