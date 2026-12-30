"""Body shapes from the MakeHuman base mesh and shape targets (CC0). Positions in metres, feet on y=0, facing +z."""
import numpy as np, os, json, pickle, functools
D=os.path.expanduser('~/w/mh/makehuman/data/'); C='/root/w/gen/cache/'; os.makedirs(C,exist_ok=True)
def _load():
    f=C+'base.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    v=[];g=None;F={}
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '): v.append([float(q) for q in l.split()[1:4]])
        elif l.startswith('g '): g=l.split()[1]
        elif l.startswith('f '): F.setdefault(g,[]).append([int(q.split('/')[0])-1 for q in l.split()[1:]])
    r=(np.array(v)*.1,{k:np.array(q) for k,q in F.items()}); pickle.dump(r,open(f,'wb')); return r
BASE,FACES=_load(); NV=len(BASE)
@functools.lru_cache(None)
def target(n):
    f=C+n.replace('/','__')+'.npz'
    if os.path.exists(f): z=np.load(f); return z['i'],z['d']
    I=[];X=[]
    for l in open(D+'targets/'+n+'.target'):
        q=l.split()
        if len(q)==4 and q[0][0]!='#': I.append(int(q[0])); X.append([float(e) for e in q[1:]])
    i=np.array(I,int);d=np.array(X,np.float64).reshape(-1,3)*.1; np.savez(f,i=i,d=d); return i,d
def has(n): return os.path.exists(D+'targets/'+n+'.target')
_sk=json.load(open(D+'rigs/default.mhskel')); _wt=json.load(open(D+'rigs/default_weights.mhw'))['weights']
def _map(b): # their bones to the game's 29
    s=b[-1] if b[-2:] in('.L','.R') else ''; n=b[:-2] if s else b
    if n in('root','pelvis','spine05'): return 'hips'
    if n in('spine04','spine03'): return 'spine'
    if n in('spine02','spine01','breast'): return 'chest'
    if n.startswith('neck'): return 'neck'
    if n in('clavicle','shoulder01'): return 'cl'+s
    if n.startswith('upperarm'): return 'ua'+s
    if n.startswith('lowerarm'): return 'fa'+s
    if n=='wrist' or n.startswith('metacarpal') : return 'ha'+s
    if n.startswith('finger1'): return 'th'+s
    if n.startswith('finger'): return ('f1' if n.endswith('-1') else 'f2')+s
    if n.startswith('upperleg'): return 'tl'+s
    if n.startswith('lowerleg'): return 'sh'+s
    if n=='foot': return 'ft'+s
    if n.startswith('toe'): return 'to'+s
    if n in('jaw','special04','oris05','oris06','oris07','tongue00') or n.startswith('tongue') or n in('special01',): return 'jaw'
    return 'head'
BN=['hips','spine','chest','neck','head','jaw']+[k+s for s in 'LR' for k in ['cl','ua','fa','ha','th','f1','f2','tl','sh','ft','to']]; BI={b:i for i,b in enumerate(BN)}
W=np.zeros((NV,29))
for b,L in _wt.items():
    a=np.array(L); W[a[:,0].astype(int),BI[_map(b)]]+=a[:,1]
# oris (lips) lower ones go with the jaw; upper stay with the head
W/=np.maximum(W.sum(1,keepdims=True),1e-9)
JV=_sk['joints']; BNS=_sk['bones']
def jt(P,b,end='head'): return P[JV[BNS[b][end]]].mean(0)
def joints(P):
    J={'hips':jt(P,'spine05'),'spine':jt(P,'spine04'),'chest':jt(P,'spine02'),'neck':jt(P,'neck01'),'head':jt(P,'head'),'jaw':jt(P,'jaw')}
    for s in 'LR':
        e='.'+s; J['cl'+s]=jt(P,'clavicle'+e); J['ua'+s]=jt(P,'upperarm01'+e); J['fa'+s]=jt(P,'lowerarm01'+e); J['ha'+s]=jt(P,'wrist'+e)
        J['th'+s]=jt(P,'finger1-1'+e); J['f1'+s]=np.mean([jt(P,f'finger{i}-1'+e) for i in(2,3,4,5)],0); J['f2'+s]=np.mean([jt(P,f'finger{i}-2'+e) for i in(2,3,4,5)],0); J['fe'+s]=np.mean([jt(P,f'finger{i}-3'+e,'tail') for i in(2,3,4,5)],0)
        J['tl'+s]=jt(P,'upperleg01'+e); J['sh'+s]=jt(P,'lowerleg01'+e); J['ft'+s]=jt(P,'foot'+e); J['to'+s]=np.mean([jt(P,f'toe{i}-1'+e) for i in(1,2,3,4,5)],0); J['te'+s]=np.mean([jt(P,f'toe{i}-'+('2' if i==1 else '3')+e,'tail') for i in(1,2,3,4,5)],0); J['eye'+s]=jt(P,'eye'+e)
    J['top']=np.array([J['head'][0],P[:13380,1].max(),J['head'][2]]); return J
AG=['baby','child','young','old']; AK=[0,.1875,.5,1.]
def _tri(v,lo='min',mid='average',hi='max'): # 0..1 to three weights
    return {lo:max(0,1-2*v),mid:1-abs(2*v-1),hi:max(0,2*v-1)}
def macro(sex=.5,age=.5,mus=.5,wt=.5,ht=.5,pr=.5,race=(1,0,0)):
    P=BASE.copy(); aw=dict.fromkeys(AG,0.)
    for i in range(3):
        if AK[i]<=age<=AK[i+1]: t=(age-AK[i])/(AK[i+1]-AK[i]); aw=dict.fromkeys(AG,0.); aw[AG[i]]=1-t; aw[AG[i+1]]=t; break
    gw={'female':1-sex,'male':sex}; mw=_tri(mus); ww=_tri(wt); hw={'minheight':max(0,1-2*ht),'maxheight':max(0,2*ht-1)}; pw={'uncommonproportions':max(0,1-2*pr),'idealproportions':max(0,2*pr-1)}
    def add(n,w):
        if abs(w)>1e-4 and has(n): i,d=target(n); P[i]+=d*w
    for g,a in gw.items():
        for ag,b in aw.items():
            if a*b<1e-4: continue
            for r,c in zip(('caucasian','asian','african'),race): add(f'macrodetails/{r}-{g}-{ag}',a*b*c)
            for m,c in mw.items():
                for w,d in ww.items():
                    k=a*b*c*d
                    if k<1e-4: continue
                    add(f'macrodetails/universal-{g}-{ag}-{m}muscle-{w}weight',k)
                    for h,e in hw.items(): add(f'macrodetails/height/{g}-{ag}-{m}muscle-{w}weight-{h}',k*e)
                    for p,e in pw.items(): add(f'macrodetails/proportions/{g}-{ag}-{m}muscle-{w}weight-{p}',k*e)
    return P
PAIR=[('-decr','-incr'),('-down','-up'),('-in','-out'),('-backward','-forward'),('-concave','-convex'),('-compress','-uncompress')]
def mod(P,name,v): # name 'nose/nose-scale-horiz' with v from -1 to 1 (beyond is allowed); 'l-' names do both sides
    if abs(v)<1e-4: return
    for nm in ([name,name.replace('/l-','/r-')] if '/l-' in name else [name]):
        if has(nm): i,d=target(nm); P[i]+=d*v; continue
        for a,b in PAIR:
            n=nm+(b if v>0 else a)
            if has(n): i,d=target(n); P[i]+=d*abs(v); break
        else: raise KeyError(nm)
PARENT={'spine':'hips','chest':'spine','neck':'chest','head':'neck','jaw':'head'}
for s in 'LR':
    for a,b in [('cl','chest'),('ua','cl'),('fa','ua'),('ha','fa'),('th','ha'),('f1','ha'),('f2','f1'),('tl','hips'),('sh','tl'),('ft','sh'),('to','ft')]: PARENT[a+s]=b+s if b not in('chest','hips') else b
AXIS={'hips':'spine','spine':'chest','chest':'neck','neck':'head','head':'top'}
for s in 'LR': AXIS.update({'cl'+s:'ua'+s,'ua'+s:'fa'+s,'fa'+s:'ha'+s,'ha'+s:'f1'+s,'f1'+s:'f2'+s,'f2'+s:'fe'+s,'th'+s:'f1'+s,'tl'+s:'sh'+s,'sh'+s:'ft'+s,'ft'+s:'to'+s,'to'+s:'te'+s})
def limbs(P,J,S,rot=None):
    """S: bone -> (along, across). Lengthens and thickens bones, with everything further out carried along. rot: bone -> 3x3 applied about its own joint (rest posture: crooked spine, wry neck)."""
    A={};O={};rot=rot or {}
    for b in BN:
        p=PARENT.get(b); 
        if p is None: O[b]=J[b].copy(); R=np.eye(3)
        else: O[b]=O[p]+A[p][0]@(J[b]-J[p]); R=A[p][1]
        if b in rot: R=R@rot[b]
        la,ac=S.get(b,(1,1)); k=AXIS.get(b)
        if b=='head' or b=='jaw': M=R*ac if b=='head' else A['head'][0]
        elif b=='hips' or k is None: M=R*1.0 if b!='hips' else R@np.diag([ac,la,ac])
        else:
            a=J[k]-J[b]; a=a/np.linalg.norm(a); M=R@(ac*np.eye(3)+(la-ac)*np.outer(a,a))
        A[b]=(M,R)
    Q=np.zeros_like(P)
    for i,b in enumerate(BN):
        w=WX[:,i:i+1]; q=w[:,0]>0
        Q[q]+=w[q]*((P[q]-J[b])@A[b][0].T+O[b])
    return Q
# joint cubes and helpers that carry no weight follow the nearest body vertices
from scipy.spatial import cKDTree
_t=cKDTree(BASE[:13380]); WX=W.copy(); _z=np.where(W.sum(1)<.5)[0]
if len(_z): _,_i=_t.query(BASE[_z],k=4); WX[_z]=W[_i].mean(1); WX/=WX.sum(1,keepdims=True)
# a joint's own cube should ride with its parent bone's far end; body weights near a joint already do that
def ground(P): Q=P.copy(); Q[:,1]-=Q[:13380,1].min(); return Q
