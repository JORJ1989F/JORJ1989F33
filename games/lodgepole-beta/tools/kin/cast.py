import sys,os,json,zlib; sys.path.insert(0,'/root/w/gen')
import numpy as np, mh, bake
from cast3 import *
FACEM=['nose/nose-scale-horiz','nose/nose-scale-vert','nose/nose-scale-depth','nose/nose-hump','nose/nose-curve','nose/nose-point','nose/nose-base','nose/nose-flaring','mouth/mouth-scale-horiz','mouth/mouth-scale-vert','mouth/mouth-upperlip-volume','mouth/mouth-lowerlip-volume','mouth/mouth-angles','mouth/mouth-trans-up' if False else 'mouth/mouth-scale-depth','chin/chin-width','chin/chin-height','chin/chin-prominent','chin/chin-bones','chin/chin-prognathism','cheek/l-cheek-bones','cheek/l-cheek-volume','cheek/l-cheek-inner','eyes/l-eye-scale','eyes/l-eye-height2','eyes/l-eye-bag','eyes/l-eye-corner1','eyes/l-eye-corner2','eyes/l-eye-trans','forehead/forehead-scale-vert','forehead/forehead-temple','forehead/forehead-nubian','head/head-scale-horiz','head/head-scale-vert','head/head-scale-depth','head/head-angle','ears/l-ear-scale','ears/l-ear-wing','ears/l-ear-lobe','eyebrows/eyebrows-angle','eyebrows/eyebrows-trans','neck/neck-scale-horiz']
SHAPES=['head/head-oval','head/head-round','head/head-rectangular','head/head-square','head/head-triangular','head/head-invertedtriangular','head/head-diamond']
IRIS=['#5a4326','#3a2a18','#6a7a80','#7a8a5a','#8a6a2a','#4a5a6a','#2a1c12','#94885a']
def tryn(P,n,v):
    try: mh.mod(P,n,v)
    except KeyError: BAD.add(n)
BAD=set()
def build(w):
    b=w['body'];fc=w['face'];r=np.random.default_rng(fc['seed']*7919+w['id']); P=mh.macro(b.get('sex',.5),b.get('age',.5),b.get('mus',.5),b.get('wt',.5),.5+.3*(r.random()-.5),.2+.6*r.random(),b.get('race',(1,0,0)))
    amp=1.0
    for n in FACEM: tryn(P,n,float(np.clip(r.normal()*.55*amp,-1.3,1.3)))
    P[:]=P; s=SHAPES[int(r.integers(len(SHAPES)))]; i,d=mh.target(s); P[i]+=d*(.5+.6*r.random())
    asy=[f for f in sorted(os.listdir(mh.D+'targets/asym')) if f.endswith('.target') and 'breast' not in f and 'trunk' not in f]
    for f in r.choice(asy,7,replace=False): i,d=mh.target('asym/'+f[:-7]); P[i]+=d*(.25+.55*r.random())
    for k,L_ in dict(nose=[('nose/nose-scale-depth',1),('nose/nose-hump',1),('nose/nose-scale-vert',.8)],long=[('head/head-scale-vert',1.2),('chin/chin-height',1),('head/head-scale-horiz',-.5)],round=[('cheek/l-cheek-volume',1.2),('head/head-fat',1.),('neck/neck-double',.6)],gaunt=[('cheek/l-cheek-volume',-1.3),('cheek/l-cheek-inner',-1),('head/head-fat',-1),('eyes/l-eye-bag',.8)],bones=[('cheek/l-cheek-bones',1.4)],jaw=[('chin/chin-width',1.2),('chin/chin-bones',1.2),('chin/chin-prognathism',.6)],brow=[('forehead/forehead-nubian',-1),('eyebrows/eyebrows-trans',-.8)],ears=[('ears/l-ear-scale',1.5),('ears/l-ear-wing',1.4)],mouth=[('mouth/mouth-scale-horiz',1.5),('mouth/mouth-scale-vert',.5)]).items():
        if k in fc:
            for n,v in L_: tryn(P,n,v*fc[k])
    J=mh.joints(P); th=b.get('thick',1.); S={}; A=b.get('arm',1.);G=b.get('leg',1.);hd=b.get('head',1.);hn=b.get('hand',1.);ft=b.get('foot',1.); j=lambda s=.04:1+r.normal()*s
    # first the proportions, then the height they are meant to be
    for s in 'LR': S.update({'ua'+s:(A*j(.015),th),'fa'+s:(A*j(.015),th),'ha'+s:(hn,hn*(.5+.5*th)),'f1'+s:(hn,hn),'f2'+s:(hn*1.05,hn),'th'+s:(hn,hn),'tl'+s:(G,th),'sh'+s:(G*j(.02),th),'ft'+s:(ft,ft),'to'+s:(ft,ft),'cl'+s:(max(.8,th)*j(.03),1)})
    S.update({'hips':(1,th),'spine':(j(),th),'chest':(j(),th),'neck':(b.get('neck',1.),.5+.5*th)}); big=b.get('H',1.8)/1.75
    hs=(1/big**.45 if big>1 else 1/big**.38)*hd*(1.06 if w['kind']=='little' else 1.); S['head']=(hs,hs); S['jaw']=(hs,hs)
    R={}; 
    if w['hab'].get('lean'): R['spine']=K.rot([0,0,1],-w['hab']['lean']*.6)
    R['neck']=K.rot([0,0,1],r.normal()*.05)@K.rot([1,0,0],r.normal()*.05); R['chest']=K.rot([0,0,1],r.normal()*.03)
    P=mh.limbs(P,J,S,R); P=mh.ground(P); top=P[:13380,1].max(); P*=b.get('H',1.8)/top; P[:,0]-=mh.joints(P)['hips'][0]; J=mh.joints(P)
    c=Kin(P,J,np.random.default_rng(w['id']*31+5),w); c.eyes(IRIS[int(r.integers(8))],'#cfc4ae' if b.get('age',.5)<.8 else '#c4b48a'); c.teeth('#a8966c'); w['fn'](c)
    if getattr(c,'hatY',None): # no hair through the hat
        for m in c.L:
            if m.mat in(HAIR,) and len(m.P)>30 and m.P[:,1].max()>c.hatY: m.P,m.F,(m.C,m.W)=clip(m.P,m.F,[m.C,m.W],c.hatY-m.P[:,1])
    if BAD: pass
    if not any(m.mat==METAL and abs(len(m.P)-1)>=0 and getattr(m,'istag',0) for m in c.L) : pass
    mk=w['mk']; m={'id':w['id']}
    return bake.assemble(w['id'],c,w['tone'],{'sock':.55+.35*r.random(),'ruddy':.6+.7*r.random()},m)
def js():
    out=[]
    for w in L:
        if not w.get('hold'):
            import inspect; q=inspect.getsource(w['fn']); m=__import__('re').search(r"(?:staff|held\('umbrella',|held\('pinwheel',)\(?'([LR])'",q); w['hold']=('staff' if m.group(1)=='R' else 'staffL') if m else None
        t,a,s,h,ink=w['mk']; out.append(dict(id=w['id'],n=w['name'],k=w['kind'],l=w['line'],mk=[t,a,s,h],ink=list(ink),dirt=round(.25+.5*((w['id']*37)%100)/100,2),h={**w['hab'],**({'hold':w['hold']} if w.get('hold') else {})}))
    S=['the front pew','the dark shift','the snags','the callers','the tea shift','the spoon shift','the shoe shift','the powder shift','the cradle shift','the back row']
    s="// Who they are. One line for each of the hundred: name, what sort (which decides how they behave), what is painted on them, how they hold themselves, and what you notice.\n// Written for this game. Their bodies are in mdl/kin.\n// Produced by Jack Orville Rose Jr\nexport const SHIFTS = "+json.dumps(S,ensure_ascii=False)+";\nexport const CAST = [\n"+",\n".join("  "+json.dumps(o,ensure_ascii=False,separators=(',',':')) for o in out)+"\n];\n"
    open('/root/w/JORJ1989F33/games/lodgepole-beta/js/cast.js','w').write(s)
if __name__=='__main__':
    import traceback; assert len(L)==100,len(L); a=[int(x) for x in sys.argv[1:]] or [w['id'] for w in L]
    if len(a)>10: js()
    for i in a:
        try: r_=build(L[i-1])
        except Exception as e: print('FAIL',i,L[i-1]['name'],traceback.format_exc().splitlines()[-3:])
    if BAD: print('no such target',BAD)
