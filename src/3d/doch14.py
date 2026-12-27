# ярус −1: дочерние комплексы Д1 и Д2 (30 × 44 м) по листу 3 ред. 13; Д2 зеркально. Лестница Л4 между ними
def lowt(x,y,w=1.0,d=.6): box(x-w/2,y-d/2,.38,x+w/2,y+d/2,.43,'oak',.01); [box(u-.03,v-.03,0,u+.03,v+.03,.38,'oak') for u in (x-w/2+.08,x+w/2-.08) for v in (y-d/2+.08,y+d/2-.08)]; lathe(x+.2,y,.43,((.035,0),(.045,.09)),'marblew',14); box(x-.3,y-.12,.43,x-.08,y+.18,.436,'paper')
DL14=[(0,'Охрана, приём',0,7),(1,'Гардероб, санузлы',7,15),(2,'Закупки и доставка',15,24),(4,'Видеосвязь с заводами',24,32),(5,'Архив образцов',32,44)]; DRr=[(11,'Приёмная',0,7),(7,'Юристы, договоры',7,18),(8,'Бухгалтерия',18,24),(9,'Серверная',26.2,31.1),(10,'Кухня, отдых',31.1,37)]; HD=3.4
def dfurn(k,X,y,mir,h):                                  # локальные x 0…30 (вход снизу), y — от южной стены комнаты
    R=lambda a: -a if mir else a; D_=lambda x,v,a,n=2,key=('scr_log','scr_card','scr_map'): xdesk(X(x),y+v,0,R(a),n,key); SH=lambda x,v,a,w: shelf_(X(x),y+v,0,R(a),w); P=lambda x,v,q=1.5: pot(X(x),y+v,q)
    def B(x0,y0,z0,x1,y1,z1,m,bev=0): box(min(X(x0),X(x1)),y+y0,z0,max(X(x0),X(x1)),y+y1,z1,m,bev)
    def RG(x0,y0,x1,y1): rug(min(X(x0),X(x1)),y+y0,max(X(x0),X(x1)),y+y1,0)
    def OT(x0,y0,x1,y1,st=.95,ends=False): otab(min(X(x0),X(x1)),y+y0,max(X(x0),X(x1)),y+y1,0,st,ends)
    def PC(side,u,z,w,key):                              # картина: S/N — вдоль x, O — на наружной стене
        if side=='S': pic('x',y+.15,1,X(u),z,w,key)
        elif side=='N': pic('x',y+h-.15,-1,X(u),z,w,key)
        else: out=X(.15) if side=='L' else X(29.85); pic('y',out,1 if out<X(15) else -1,y+u,z,w,key)
    if k==0:
        B(6.0,1.4,0,6.6,5.6,1.05,'oak',.02); B(5.92,1.3,1.05,6.72,5.7,1.10,'marbleb',.01); D_(4.2,2.3,90,2,('scr_cam','scr_card')); D_(4.2,4.7,90,2,('scr_cam','scr_map')); SH(.17,3.5,90,3.0); lockers(X(2.4),y+6.83,0,0,6); soft(X(10.0),y+.62,0,180,3); lowt(X(10.0),y+1.75); P(12.3,.75); P(7.5,.75,1.3); P(12.3,6.3); emb(X(9.6),y+h-.185,2.15,3.0,1.0,0)
        [(B(8.5,v,0,9.1,v+.14,2.2,'consgrey',.02),B(8.49,v+.04,1.5,8.50,v+.10,1.9,'glow_green'),B(9.10,v+.04,1.5,9.11,v+.10,1.9,'glow_green')) for v in (2.86,4.02)]; B(8.5,2.86,2.2,9.1,4.16,2.38,'consgrey',.02); rug(min(X(8.0),X(9.6)),y+3.02,max(X(8.0),X(9.6)),y+4.0,Z1) if False else None
    elif k==1:
        B(6.4,.16,0,6.5,5.2,2.6,'oak'); [lockers(X(9.6),y+v,0,a,12) for v,a in ((2.9,0),(2.9,180))]; bench(X(9.4),y+.6,0,0,3.4); wcrow(min(X(.4),X(5.9)),y+.16,0,5,1,w=1.08); sinks(min(X(.6),X(3.6)),y+h-.16,0,3,-1); coat(X(12.2),y+7.3,0); P(6.0,7.2,1.3); PC('N',9.8,1.9,2.2,'alps3')
    elif k==2:
        [D_(x,1.95,180) for x in (2.2,5.0,7.8)]; [D_(x,7.05,0) for x in (2.2,5.0,7.8)]; RG(2.6,3.2,9.2,5.8); OT(3.8,3.9,8.0,5.1); SH(.17,4.5,90,2.8); lowcab(X(11.6),y+8.83,0,0,2.0,.9,.42,'oak'); [B(10.2+i*.62,.3,j*.42,10.75+i*.62,.85,.40+j*.42,('creamtop','consgrey')[(i+j)%2],.01) for i in range(3) for j in range(3-i)]; P(12.3,7.2,1.2); board(X(5.0),y+.20,1.95,180,3.0,1.2,'map1',.35)
    elif k==4:
        [tv(X(1.9+i*2.5),y+.21,1.85,180,2.2,1.24,('centres','map1','scr_cam','scr_map')[i],.9) for i in range(4)]; RG(1.6,3.2,10.4,6.6); B(2.4,4.0,.70,9.6,5.2,.75,'oak',.015); [B(x-.06,4.25,0,x+.06,4.95,.70,'oak',.01) for x in (3.0,6.0,9.0)]; [ochair(X(3.0+i*1.0),y+5.65,0,0,'leather') for i in range(7)]; [B(2.8+i*1.0,4.6,.751,3.02+i*1.0,4.9,.757,'paper') for i in range(7)]
        lowcab(X(6.0),y+h-.17,0,0,5.0,.9,.42,'oak'); cups(X(5.0),y+h-.4,.9,6); P(12.3,7.3); P(12.3,.7); P(.7,7.3); PC('L',4.6,1.9,2.2,'alps2')
    elif k==5:
        for i in range(5): [shelf_(X(1.5+i*1.85+s*.012),y+7.4,0,R(90*s),5.6) for s in (-1,1)]
        D_(10.6,1.95,180); lowcab(X(4.2),y+.17,0,180,5.0,.9,.42,'oak'); OT(10.2,9.6,12.2,10.7,.95); P(12.3,8.0,1.3); P(.75,.75); PC('S',4.2,1.95,2.8,'alps4')
    elif k==11:
        RG(24.6,1.6,28.4,5.4); D_(26.3,3.5,-90); lowcab(X(29.83),y+3.5,0,R(-90),3.0,.9,.42,'oak'); [ochair(X(24.7),y+v,0,R(90),'leather') for v in (2.9,4.1)]; soft(X(20.6),y+.62,0,180,3); lowt(X(20.6),y+1.75); arm(X(18.7),y+6.3,0) ; arm(X(20.9),y+6.3,0); stol(X(19.8),y+6.35); coat(X(17.7),y+.7,0); P(29.2,.75); P(29.2,6.3,1.3); PC('R',3.5,1.95,2.6,'alps3'); emb(X(22.4),y+h-.185,2.15,3.0,1.0,0)
    elif k==7:
        [D_(x,2.1,180,1) for x in (20.2,23.0,25.8,28.4)]; [D_(x,8.9,0,1) for x in (20.2,23.0,25.8,28.4)]; SH(24.2,.17,180,9.6); SH(24.2,10.83,0,9.6); RG(20.4,3.9,27.6,7.1); OT(21.6,4.9,26.4,6.1); P(17.75,.8); P(17.75,10.2); PC('R',5.5,1.95,2.4,'alps2')
    elif k==8:
        [D_(x,1.95,180) for x in (20.2,23.0,25.8)]; SH(22.6,5.83,0,6.8); [B(28.9,1.0+i*.95,0,29.83,1.8+i*.95,1.3,'armor',.02) for i in range(2)]; lowcab(X(27.6),y+5.83,0,0,2.2,.9,.42,'oak'); P(29.2,.65,1.2); P(17.75,.75,1.2); PC('R',4.2,1.95,1.8,'alps4')
    elif k==9:
        for i in range(12): x_=X(20.2)+(-1 if mir else 1)*i*.62; rackcab(x_,y+1.15,0,180,i); rackcab(x_,y+3.75,0,0,i+1)
        B(28.6,1.2,0,29.8,3.7,2.1,'consgrey',.015); tray((min(X(20),X(28)),y+2.45),(max(X(20),X(28)),y+2.45),2.6,.5); [cyl(X(29.4),y+.45+q*.4,0,.14,1.4,'red',24,bev=.03) for q in range(2)]
    elif k==10:
        kitchen(X(24.0),y+5.73,0,0,5.4); fridge(X(27.3),y+5.73,0,0); vending(X(28.7),y+5.73,0,0); dtable(min(X(19.0),X(22.2)),y+1.5,max(X(19.0),X(22.2)),y+2.4,4); soft(X(26.4),y+.62,0,180,3); lowt(X(26.4),y+1.8); P(29.3,.7,1.4); PC('S',20.6,1.95,2.4,'alps2'); PC('R',2.9,1.95,1.8,'alps3')
    elif k==6:
        OT(19.1,2.9,22.0,4.1,1.0); lowcab(X(20.0),y+.17,0,180,2.6,.9,.42,'oak'); P(17.8,6.3,1.4); P(22.2,.8,1.2); tv(X(20.5),y+h-.21,1.95,0,2.2,1.24,'centres',.8)
    elif k==12:
        RG(24.6,.8,29.3,4.8); bossdesk(X(27.4),y+2.7,0,R(-90)); shelf_(X(29.83),y+2.7,0,R(-90),4.2); soft(X(26.6),y+h-.62,0,0,3); lowt(X(26.6),y+h-1.75); P(23.8,6.3,1.3); P(23.8,.8,1.3); PC('S',26.0,1.95,2.6,'alps4')
for no,ox,mir in (('Д1',158,False),('Д2',192,True)):
    X=(lambda v,o=ox: o+30-v) if mir else (lambda v,o=ox: o+v); Y0=68.0; D='D%d'%(1+mir); xs=lambda a,b: (min(X(a),X(b)),max(X(a),X(b))); cl,cr=('E','W') if not mir else ('W','E')
    G=D+'c'; a,b=xs(13,17); pshell(a,Y0,b,Y0+44,HD,'terrazzo'); AREAS.append([a,Y0,Z1,b,Y0+44,no+' — Дочерний комплекс, коридор']); [lampop(X(15),Y0+2.6+q*4.85,Z1+HD,.26,1.4,7,sh=False) for q in range(9)]
    opl=[(Y0+(p+q)/2-.55,Y0+(p+q)/2+.55,2.15) for _,_,p,q in DL14]; opr=[(Y0+(p+q)/2-.55,Y0+(p+q)/2+.55,2.15) for _,_,p,q in DRr]+[(Y0+24.5,Y0+25.7,2.2),(Y0+40.0,Y0+41.1,2.15)]; opr.sort()
    wl('y',X(13),Y0,Y0+44,opl); wl('y',X(17),Y0,Y0+44,opr); wl('x',Y0,ox-.15,ox+30.15,[(ox+14.2,ox+15.8,2.15)],mn='concrete'); wl('x',Y0+44,ox-.15,ox+30.15,mp='concrete'); wl('y',X(0),Y0,Y0+44,mn='plaster' if mir else 'concrete',mp='concrete' if mir else 'plaster'); wl('y',X(30),Y0,Y0+44,[(Y0+24.5,Y0+25.7,2.2)],mn='concrete' if mir else 'plaster',mp='plaster' if mir else 'concrete')
    finish(a+.15,Y0+.15,b-.15,Y0+43.85,HD,[('W' if not mir else 'E',*o) for o in opl]+[('E' if not mir else 'W',*o) for o in opr]+[('S',ox+14.2,ox+15.8,2.15)])
    odoor(no+'v','y' if False else 'x',Y0,ox+14.2,ox+15.8,-1,no+' Дочерний комплекс')
    with up(): [pot(X(13.6),Y0+v,1.2) for v in (13.2,29.6)]; pic('x',Y0+43.85,-1,X(15),1.9,2.4,'alps2')
    for side,LL in ((0,DL14),(1,DRr)):
        xa,xb=(0,13) if side==0 else (17,30); a,b=xs(xa,xb); cw=X(13 if side==0 else 17); ccs=cl if side==0 else ('W' if not mir else 'E')
        for k,nm,p,q in LL:
            G=f'{D}_{k}'; pshell(a,Y0+p,b,Y0+q,HD,'terrazzo' if k in(1,9,10) else 'parquet'); wl('x',Y0+q,a,b) if q<44 else None; m=Y0+(p+q)/2; finish(a+.15,Y0+p+.15,b-.15,Y0+q-.15,HD,[(ccs,m-.55,m+.55,2.15)])
            G=D+'c'; odoor(f'{no}_{k}','y',cw,m-.55,m+.55,(-1 if side==0 else 1)*(-1 if mir else 1),f'{no}.{k+1} {nm}'); cs=1 if cw<X(15) else -1; sign(cw+cs*.17,m+.95,Z1+1.55,.52,.3,90 if cs>0 else 270,f'dd{k}'); G=f'{D}_{k}'
            AREAS.append([a,Y0+p,Z1,b,Y0+q,f'{no}.{k+1} — {nm}']); n=2 if q-p<7.5 else 3 if q-p<10 else 4
            for u in (3.4,9.6):
                for j in range(1 if q-p<7.5 else 2): lampop(a+u,Y0+p+(q-p)*(j+.5)/(1 if q-p<7.5 else 2),Z1+HD,.28,1.5,7,sh=False)
            with up(): dfurn(k,X,Y0+p,mir,q-p)
    # проход к лестнице Л4
    G=D+'p'; a,b=xs(17,30); pshell(a,Y0+24,b,Y0+26.2,HD,'terrazzo'); wl('x',Y0+26.2,a,b); wd,ed=('W','E') if not mir else ('E','W'); finish(a+.15,Y0+24.15,b-.15,Y0+26.05,HD,[(wd,Y0+24.5,Y0+25.7,2.2),(ed,Y0+24.5,Y0+25.7,2.2)]); AREAS.append([a,Y0+24,Z1,b,Y0+26.2,no+' — Проход к лестнице Л4']); [lampop(X(v),Y0+25.1,Z1+HD,.24,1.2,6,sh=False) for v in (20,27)]
    G=D+'c'; odoor(no+'p','y',X(17),Y0+24.5,Y0+25.7,(-1 if not mir else 1),no+' К лестнице Л4',h=2.2); G=D+'p'; frame('y',X(30),Y0+24.5,Y0+25.7,Z1,Z1+2.2,'steelpaint'); door(no+'s','y',X(30),Y0+24.5,Y0+25.7,Z1,2.2,'steel',(1 if not mir else -1),'a',txt='Лестница Л4',off=.06)
    # 7 и 13: переговорная и кабинет директора
    G=D+'_6'; a,b=xs(17,23); pshell(a,Y0+37,b,Y0+44,HD,'parquet'); wl('y',X(23),Y0+37.15,Y0+43.85,[(Y0+40.8,Y0+41.9,2.15)]); finish(a+.15,Y0+37.15,b-.15,Y0+43.85,HD,[('W' if not mir else 'E',Y0+40.0,Y0+41.1,2.15),('E' if not mir else 'W',Y0+40.8,Y0+41.9,2.15)]); G=D+'c'; odoor(no+'_6','y',X(17),Y0+40.0,Y0+41.1,1 if not mir else -1,no+'.7 Переговорная'); AREAS.append([a,Y0+37,Z1,b,Y0+44,no+'.7 — Переговорная']); cs=-1 if not mir else 1; sign(X(17)+cs*.17,Y0+41.5,Z1+1.55,.52,.3,270 if cs<0 else 90,'dd6'); G=D+'_6'; lampop(X(20),Y0+40.5,Z1+HD,.28,1.5,7,sh=False)
    with up(): dfurn(6,X,Y0+37,mir,7)
    G=D+'_12'; a,b=xs(23,30); pshell(a,Y0+37,b,Y0+44,HD,'parquet'); finish(a+.15,Y0+37.15,b-.15,Y0+43.85,HD,[('W' if not mir else 'E',Y0+40.8,Y0+41.9,2.15)]); G=D+'_6'; odoor(no+'_12','y',X(23),Y0+40.8,Y0+41.9,1 if not mir else -1,no+'.13 Кабинет директора'); G=D+'_12'; AREAS.append([a,Y0+37,Z1,b,Y0+44,no+'.13 — Кабинет директора']); [lampop(X(26.5),Y0+v,Z1+HD,.26,1.4,6.5,sh=False) for v in (38.9,42.2)]
    with up(): dfurn(12,X,Y0+37,mir,7)
    # вход из К1
    G=D+'v'; vx=ox+13; pshell(vx,64,vx+4,68,3.2,'terrazzo'); wl('y',vx,64,68,mn='concrete'); wl('y',vx+4,64,68,mp='concrete'); finish(vx+.15,64.15,vx+3.85,67.85,3.2,[('S',vx+1.2,vx+2.8,2.15),('N',vx+1.2,vx+2.8,2.15)]); AREAS.append([vx,64,Z1,vx+4,68,no+' — Вход']); lampop(vx+2,66,Z1+3.2,.26,1.3,6,sh=False); odoor(no+'k','x',64,vx+1.2,vx+2.8,1,no+' Дочерний комплекс'); sign(vx+3.6,63.83,Z1+1.55,.52,.3,0,'q'+no)
# ---------- лестница Л4: от яруса −1 до поверхности, тамбур и комната ожидания
G='l4t'; pshell(188,90,192,99.5,3.0,'terrazzo'); H4=3.55
wall('y',188,84,90.15,Z1,Z1+H4,'concrete','concrete'); wall('y',192,84,90.15,Z1,Z1+H4,'concrete','concrete'); wall('x',84,188,192,Z1,Z1+H4,'concrete','concrete'); wall('x',90,187.85,192.15,Z1,Z1+H4,'concrete','cream',[(189.4,190.6,Z1+2.2)]); wall('x',99.5,188,192,Z1,Z1+3.4,'cream','concrete'); wall('x',95,188.15,191.85,Z1,Z1+3.0,'cream','cream',[(189.4,190.6,Z1+2.2)])
for i,y,a,b,sw in (('l4a',90,189.4,190.6,1),('l4b',95,189.4,190.6,-1)): frame('x',y,a,b,Z1,Z1+2.2,'steelpaint'); door(i,'x',y,a,b,Z1,2.2,'steel',sw,'a',txt='Л4 Лестница' if y==90 else 'Ж4 Комната ожидания',off=.06)
AREAS+=[[188,90,Z1,192,95,'с21 — Тамбур лестницы Л4'],[188,95,Z1,192,99.5,'Ж4 — Защищённая комната ожидания']]; lamptube(190,92.5,Z1+3.0,1.2,'x',1.2,6,'neutral',False); lamptube(190,97.3,Z1+3.0,1.2,'x',1.2,6,'neutral',False); exitsign(190,90.20,Z1+2.46,180)
bench(190.0,99.05,Z1,0,2.4)
