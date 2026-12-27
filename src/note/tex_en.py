import re
exec(open('tex.py').read().replace("open('CSS_zapiska.tex','w').write(doc)","pass").replace("for k,v in r.items(): doc=doc.replace(f'@{k}@',v)","RU_TEXT=doc"))
X=[l.rstrip('\n').split('|') for l in open('cells_en.txt') if '|' in l]; X.sort(key=lambda q:-len(q[0]))
def tr(v):
    v=v.replace('\u2212','$-$')
    for a,b in X: v=v.replace(a.replace('\u2212','$-$'),b)
    return re.sub(r'(?<=\d),(?=\d)','.',v)
E_=open('doc_en.tex').read()
for k,v in r.items(): E_=E_.replace(f'@{k}@',tr(v))
E_=re.sub(r'§(\w+)\|([^|§]*)\|([^§]*)§',lambda m:fig('en_'+m[1],m[2],m[3] or '\\linewidth'),E_).replace(' × ',' $\\times$ ').replace('−','$-$')
open('CSS_explanatory_note.tex','w').write(E_); print('кириллица:',set(re.findall(r'[А-Яа-яё][^&\n\\]*',E_)))
a=sorted(re.findall(r'\d+',re.sub(r'\\\w+\{[^}]*\}|(?<=\d)(\{,\}|\\,|[.,])(?=\d)','',E_))); 
