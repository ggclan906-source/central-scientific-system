"""Перевод чертежей: перехватывает весь текст matplotlib и подставляет английский. python3 hook.py script.py outname [collect]"""
import sys,os,re,json,textwrap
SCR,NAME=sys.argv[1],sys.argv[2]; COL=len(sys.argv)>3
CY=re.compile('[А-Яа-яЁё]')
D={}
import glob
RU=os.environ.get('RUFIX')
for f in ([RU] if RU else sorted(glob.glob('/home/claude/en/t_*.json'))): D.update(json.load(open(f)))
if NAME=='v2': D['В']='C'
if NAME=='ventilation': D['Очистка']='Purifying'
MISS={}
SEEN=[]
try:
    from auto import auto
except ImportError: auto=lambda s:s
def T(s):
    if not isinstance(s,str) or not CY.search(s): 
        return re.sub(r'(?<=\d),(?=\d)','.',s) if isinstance(s,str) and not COL and not RU and re.fullmatch(r'[−\-+≈ \d,]+%?',s.strip()) and s.count(',')==1 else s
    if COL: SEEN.append(s); return s
    if s in D: return D[s]
    k=s.replace('\u00a0',' ')
    if k in D: return D[k]
    if RU: return s
    r=auto(s)
    if CY.search(r): MISS[s]=r
    return r
_w=textwrap.wrap
def wrap(t,width=70,**k):
    if COL and CY.search(t): SEEN.append('¶'+t); return [q if not CY.search(q) else '\u2060'+q for q in _w(t,width,**k)]
    return _w(T(t),width,**k)
textwrap.wrap=wrap
import matplotlib; matplotlib.use('Agg'); import matplotlib.text as mt
_s=mt.Text.set_text
def st(self,s):
    if COL and isinstance(s,str) and '\u2060' in s: return _s(self,s.replace('\u2060',''))
    return _s(self,T(s))
mt.Text.set_text=st
_g=mt.Text.get_text
_st=mt.Text.set_text
def st2(self,s): self._orig=s; return _st(self,s)
mt.Text.set_text=st2
def gt(self):
    f=sys._getframe(1).f_code.co_filename
    return _g(self) if 'matplotlib' in f else getattr(self,'_orig',_g(self))
mt.Text.get_text=gt
from matplotlib.backends import backend_pdf as bp
_i=bp.PdfPages.__init__
OUT=f'/home/claude/en/out/{NAME}.pdf'
def pi(self,fn,*a,**k): _i(self,OUT if not COL else '/tmp/en_c.pdf',*a,**k)
bp.PdfPages.__init__=pi
from matplotlib.figure import Figure
_sf=Figure.savefig
def sf(self,fn,*a,**k):
    if isinstance(fn,str): fn='/home/claude/en/out/tmp_'+os.path.basename(fn)
    return _sf(self,fn,*a,**k)
Figure.savefig=sf
os.chdir(os.path.dirname(os.path.abspath(SCR))); sys.path.insert(0,os.getcwd()); sys.argv=[SCR]
g={'__name__':'__main__','__file__':SCR}
import builtins; builtins.TR=T
try: exec(compile(open(SCR).read(),SCR,'exec'),g)
except SystemExit: pass
if COL:
    seen=list(dict.fromkeys(SEEN)); json.dump(seen,open(f'/home/claude/en/s_{NAME}.json','w'),ensure_ascii=False,indent=0); print(NAME,len(seen),sum(map(len,seen)))
else: json.dump(MISS,open(f'/home/claude/en/miss_{NAME}.json','w'),ensure_ascii=False,indent=0); print(NAME,'осталось',len(MISS))
