import json,sys
P=json.load(open('godot/pvs.json')); g=P['groups']
for x,y in ((173,90),(207,90),(205,62),(180,62)):
    S={}
    for ox in(-.5,0,.5):
        for oy in(-.5,0,.5):
            k='%d_%d_%d'%((x+ox)//4,(y+oy)//4,12.5//3)
            for a,b in P['cells'].get(k,{}).items(): S.setdefault(a,[]).extend(b)
    print(x,y,sorted(g[int(a)] for a,b in S.items() if [] in b and not g[int(a)].startswith('DOOR')))
