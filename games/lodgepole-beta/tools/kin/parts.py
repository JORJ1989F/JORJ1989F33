"""Clothes, hair and carried things, made as geometry round one person's own body. Written for Green Hill Beta."""
import numpy as np, mh
from scipy.spatial import cKDTree
BI=mh.BI
SKIN,EYE,TOOTH,HAIR,WOOL,HIDE,KNIT,BARK,METAL,WOOD,STRAW,PAPER,GLOW,PELT,FEATHER,MOSS=range(16)
def lin(h):
    if not isinstance(h,str): return np.array(h,float)
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def nrm(a): return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def tri(Q): Q=np.asarray(Q); return Q if Q.shape[1]==3 else np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]])
def vnorm(P,F):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); N=np.zeros_like(P)
    for i in range(3): np.add.at(N,F[:,i],n)
    return nrm(N)
def noise3(P,s,seed=0): # smooth value noise, -1..1
    q=np.asarray(P)*s+seed*17.13; i=np.floor(q).astype(int); f=q-i; f=f*f*(3-2*f)
    def h(a): n=(a[...,0]*374761393+a[...,1]*668265263+a[...,2]*1274126177+seed*974711)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/32767.5-1
    r=0
    for x in(0,1):
        for y in(0,1):
            for z in(0,1): r=r+h(i+np.array([x,y,z]))*np.where(x,f[...,0],1-f[...,0])*np.where(y,f[...,1],1-f[...,1])*np.where(z,f[...,2],1-f[...,2])
    return r
class M: # one piece
    def __init__(s,P,F,mat,col,W=None,sharp=False,tag=''):
        s.P=np.asarray(P,float); s.F=tri(np.asarray(F,int).reshape(len(F),-1)) if len(F) else np.zeros((0,3),int); s.mat=mat; c=lin(col) if not(isinstance(col,np.ndarray) and col.ndim==2) else col; s.C=np.tile(c,(len(s.P),1)) if c.ndim==1 else c.copy(); s.W=W; s.sharp=sharp; s.tag=tag
    def bind(s,b): # rigid to a bone, or a mix {'head':.7,'neck':.3}
        w=np.zeros(29); 
        for k,v in (b.items() if isinstance(b,dict) else [(b,1.)]): w[BI[k]]=v
        s.W=np.tile(w,(len(s.P),1)); return s
    def vary(s,a=.12,sc=9,seed=1): s.C=np.clip(s.C*(1+a*noise3(s.P,sc,seed))[:,None],0,1); return s
    def warp(s,a,sc,seed=1): s.P=s.P+a*np.stack([noise3(s.P,sc,seed+i) for i in range(3)],1); return s
def clip(P,F,A,f): # keep f>0, cutting triangles where they cross. A: list of per-vertex arrays carried along
    F=tri(F); s=f>0; k=s[F].sum(1); keep=F[k==3]; NP=[P];NA=[[a] for a in A]; n=len(P); E={}; out=[keep]; add=[]
    ei=[];et=[]
    def cut(a,b):
        nonlocal n
        e=(min(a,b),max(a,b))
        if e not in E: E[e]=n; n+=1; t=f[a]/(f[a]-f[b]); ei.append((a,b)); et.append(t)
        return E[e]
    for T in F[(k==1)|(k==2)]:
        g=s[T]; i=int(np.where(g==(g.sum()==1))[0][0]); a,b,c=T[i],T[(i+1)%3],T[(i+2)%3]
        if g.sum()==1: add.append((a,cut(a,b),cut(a,c)))
        else: x=cut(b,a);y=cut(c,a); add+=[(x,b,c),(x,c,y)]
    if ei:
        e=np.array(ei);t=np.array(et)[:,None]; NP.append(P[e[:,0]]*(1-t)+P[e[:,1]]*t)
        for q,a in zip(NA,A): q.append(a[e[:,0]]*(1-t if a.ndim>1 else 1-t[:,0])+a[e[:,1]]*(t if a.ndim>1 else t[:,0]))
    P2=np.concatenate(NP);A2=[np.concatenate(q) for q in NA]; F2=np.concatenate(out+([np.array(add)] if add else [])) if len(keep) or add else np.zeros((0,3),int)
    u=np.unique(F2); m=np.full(len(P2),-1); m[u]=np.arange(len(u)); return P2[u],m[F2],[a[u] for a in A2]
# ------------------------------------------------------------------ plain solids
def rot(axis,a):
    x,y,z=nrm(np.array(axis,float)); c,s=np.cos(a),np.sin(a); return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def frame(up,fwd): u=nrm(np.array(up,float)); f=np.array(fwd,float); f=nrm(f-f@u*u); return np.stack([np.cross(u,f),u,f],1) # columns x,y,z
def box(w,h,d):
    P=np.array([[x,y,z] for x in(-w/2,w/2) for y in(-h/2,h/2) for z in(-d/2,d/2)]); F=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]; return P,F
def tube(path,rad,seg=8,cap=True,oval=1.,twist=0):
    path=np.asarray(path,float); n=len(path); rad=np.broadcast_to(np.asarray(rad,float),(n,)) if np.ndim(rad)<2 else np.asarray(rad)
    T=nrm(np.gradient(path,axis=0)); N=np.array([1.,0,0]) if abs(T[0][0])<.9 else np.array([0,0,1.]); P=[];
    for i in range(n):
        N=nrm(N-T[i]*(N@T[i])); B=np.cross(T[i],N); a=np.arange(seg)/seg*2*np.pi+twist*i; r=rad[i]
        P.append(path[i]+(np.cos(a)[:,None]*N+np.sin(a)[:,None]*B*oval)*np.reshape(r,(-1,1)))
    P=np.concatenate(P); F=[[i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j] for i in range(n-1) for j in range(seg)]; F=tri(np.array(F))
    if cap: k=len(P); P=np.concatenate([P,path[[0,-1]]]); F=np.concatenate([F,[[k,(j+1)%seg,j] for j in range(seg)],[[k+1,(n-1)*seg+j,(n-1)*seg+(j+1)%seg] for j in range(seg)]])
    return P,F
def lathe(prof,seg=20,a0=0,a1=2*np.pi): # prof: (r,y)
    full=abs(a1-a0-2*np.pi)<1e-6; m=seg if full else seg+1; a=a0+(a1-a0)*np.arange(m)/seg; prof=np.asarray(prof,float)
    P=np.concatenate([np.stack([r*np.sin(a),np.full(m,y),r*np.cos(a)],1) for r,y in prof]); F=[[i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j] for i in range(len(prof)-1) for j in range(m if full else seg)]; return P,tri(np.array(F))
def ball(r=1,seg=12,rows=8,sq=(1,1,1)): t=np.linspace(0,np.pi,rows+1); P,F=lathe(np.stack([np.sin(t)*r,np.cos(t)*r],1),seg); return P*np.array(sq),F
def torus(R,r,seg=20,s2=6,a0=0,a1=2*np.pi): a=np.linspace(a0,a1,seg+1); return tube(np.stack([np.sin(a)*R,np.cos(a)*R,a*0],1),r,s2,cap=abs(a1-a0-2*np.pi)>1e-6)
def at(PF,pos=(0,0,0),R=None,s=1.): P,F=PF; P=P*s; P=P@R.T if R is not None else P; return P+np.asarray(pos),F
def plate(w,h,th,shape=None,curve=0,nx=14,ny=18,bend=0,holes=()): # a board standing in x,y facing +z. shape(u,v)->inside if >0, u,v in -1..1. holes: (x,y,rx,ry)
    x=np.linspace(-1,1,nx+1);y=np.linspace(-1,1,ny+1); X,Y=np.meshgrid(x,y); u=X.ravel();v=Y.ravel(); f=np.ones(len(u))
    if shape: f=np.minimum(f,shape(u,v))
    for hx,hy,rx,ry in holes: f=np.minimum(f,np.sqrt(((u*w/2-hx)/rx)**2+((v*h/2-hy)/ry)**2)-1)
    P=np.stack([u*w/2,v*h/2,-curve*(u*w/2)**2-bend*(v*h/2)**2],1); F=np.array([[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)])
    P,F,_=clip(P,F,[],f); return solid(P,F,th)
def solid(P,F,th): # give a sheet a back and an edge
    N=vnorm(P,F); n=len(P); Q=np.concatenate([P,P-N*th]); G=[F,F[:,::-1]+n]; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); s=set(map(tuple,e)); b=[(a,c) for a,c in s if (c,a) not in s]
    if b: b=np.array(b); G.append(np.stack([b[:,1],b[:,0],b[:,0]+n],1)); G.append(np.stack([b[:,1],b[:,0]+n,b[:,1]+n],1))
    return Q,np.concatenate(G)
# ------------------------------------------------------------------ the person being dressed
class Ctx:
    def __init__(c,P,J,rng,spec):
        c.P=P;c.J=J;c.r=rng;c.spec=spec;c.L=[];c.cov=np.zeros(13380,bool); c.B=P[:13380]; c.BF=mh.FACES['body']; c.N=vnorm(P[:13380],tri(c.BF)); c.WB=mh.WX[:13380]; c.tree=cKDTree(c.B)
        c.hipY=(J['tlL'][1]+J['tlR'][1])/2; c.nekY=J['neck'][1]; c.TL=c.nekY-c.hipY; c.armL=np.linalg.norm(J['faL']-J['uaL'])+np.linalg.norm(J['haL']-J['faL'])
        T=mh.FACES['helper-tights']; u=np.unique(T); m=np.full(len(P),-1); m[u]=np.arange(len(u)); c.ti=u; c.TF=tri(m[T]); c.TP=P[u]; c.TW=mh.WX[u]; c.TN=vnorm(c.TP,c.TF)
        c.at_,c.lt_,c.ty_=c.reg(c.TP,c.TW); c.bat,c.blt,c.bty=c.reg(c.B,c.WB)
        # the head
        hd=c.WB[:,[BI['head'],BI['jaw']]].sum(1)>.6; c.hd=hd; c.HP=c.B[hd]; c.E=(J['eyeL']+J['eyeR'])/2; c.hx=J['head'][0]; e=c.E[1]; q=c.HP[np.abs(c.HP[:,1]-e)<.02*c.k_()]; c.top=c.HP[:,1].max(); c.hh=c.top-J['head'][1]
        fr=c.HP[np.abs(c.HP[:,0]-c.E[0])<.03*c.k_()]; c.chin=fr[(fr[:,2]>c.E[2]-.03*c.k_())][:,1].min(); up=c.HP[c.HP[:,1]>e+.02*c.k_()]; c.hw=np.abs(up[:,0]-c.E[0]).max(); c.brow=c.HP[(np.abs(c.HP[:,1]-e-.03*c.k_())<.012*c.k_())][:,2].max(); c.back=c.HP[:,2].min(); c.nose=fr[:,2].max(); c.fh=c.top-c.chin
        c.HC=np.array([c.E[0],(c.top+e)/2-.01,(c.brow+c.back)/2]); c.fz=lambda x,y:c.face(x,y)
    def k_(c): return max(.55,min(1.7,(c.J['top'][1]-c.J['head'][1])/.17))
    def reg(c,P,W):
        J=c.J; arm=sum(W[:,BI[k+s]] for s in 'LR' for k in('ua','fa','ha','th','f1','f2')); leg=sum(W[:,BI[k+s]] for s in 'LR' for k in('tl','sh','ft','to')); at=np.full(len(P),-1.); lt=np.full(len(P),-1.)
        for s,g in(('L',1),('R',-1)):
            a,b,d=J['ua'+s],J['fa'+s],J['ha'+s]; l1,l2=np.linalg.norm(b-a),np.linalg.norm(d-b); t1=(P-a)@(b-a)/l1**2; t2=(P-b)@(d-b)/l2**2; t=np.where(t2>0,.5+.5*t2,.5*np.minimum(t1,1)); q=(arm>.5)&(P[:,0]*g>0); at[q]=t[q]
            a,b,d=J['tl'+s],J['sh'+s],J['ft'+s]; t=np.where(P[:,1]>b[1],.5*(a[1]-P[:,1])/(a[1]-b[1]),.5+.5*(b[1]-P[:,1])/(b[1]-d[1])); q=(leg>.5)&(P[:,0]*g>0); lt[q]=t[q]
        return at,lt,(P[:,1]-c.hipY)/c.TL
    def face(c,x,y): # how far forward the face is at x,y
        p=c.HP; d=(p[:,0]-x)**2+(p[:,1]-y)**2; q=p[:,2]>c.HC[2]; i=np.where(q)[0]; j=i[np.argsort(d[i])[:6]]; return p[j,2].max()
    def add(c,m): c.L.append(m); return m
    def piece(c,PF,mat,col,bone,sharp=False,**k): return c.add(M(PF[0],PF[1],mat,col,sharp=sharp,**k).bind(bone))
    def near(c,P,k=6): # weights from the closest skin
        d,i=c.tree.query(P,k=k); w=1/np.maximum(d,1e-4); return (c.WB[i]*w[...,None]).sum(1)/w.sum(1)[:,None]
    # -------------------------------------------------------------- close clothes, cut out of a shell round the body
    def shell(c,f,fb,mat,col,ease=.018,arm=0,leg=0,wob=.008,sm=3,cov=.03,seed=None,belly=0,hang=0.):
        """f(at,lt,ty,P)->metres inside the garment. arm/leg: extra room at the cuff"""
        sd=seed if seed is not None else c.r.integers(1e6); fld=f(c.at_,c.lt_,c.ty_,c.TP); a=np.clip(c.at_,0,1); l=np.clip(c.lt_,0,1); k=c.k_()
        e=ease+arm*np.where(c.at_>=0,a**1.5,0)+leg*np.where(c.lt_>=0,l**1.5,0)+wob*noise3(c.TP,14,sd)+wob*.8*np.sin(c.TP[:,1]*70+9*noise3(c.TP,5,sd))*np.where(c.at_>=0,1,.5); P=c.TP+c.TN*e[:,None]
        for _ in range(sm):
            Q=np.zeros_like(P);n=np.zeros(len(P))
            for i,j in((0,1),(1,2),(2,0)): np.add.at(Q,c.TF[:,i],P[c.TF[:,j]]);np.add.at(Q,c.TF[:,j],P[c.TF[:,i]]);np.add.at(n,c.TF[:,i],1);np.add.at(n,c.TF[:,j],1)
            P=np.where((c.at_<.95)[:,None],P*.5+.5*Q/n[:,None],P)
        d=((P-c.TP)*c.TN).sum(1); P+=c.TN*np.maximum(0,.005-d)[:,None]
        if hang: # below the chest it falls straight instead of following the body in
            ys=np.linspace(Yc:=c.hipY+.80*c.TL,c.hipY-.75*c.TL,24); th=np.arange(48)/48*2*np.pi; cx=c.axis(ys); R=c.rad(ys,th,cx=cx,legs=False)+ease; cur=R[0].copy()
            for i in range(1,24): cur=np.maximum(R[i],cur*.985); R[i]=cur*(1+.0)+hang*.05*(i/23)
            q=(c.at_<0)&(P[:,1]<Yc)&(c.TW[:,[BI[a+g] for g in 'LR' for a in('sh','ft','to')]].sum(1)<.3); y=P[q,1]; fi=np.clip((ys[0]-y)/(ys[0]-ys[-1])*23,0,22.999); i0=fi.astype(int); ft=fi-i0; ax=cx[i0]*(1-ft)[:,None]+cx[i0+1]*ft[:,None]; dx=P[q,0]-ax[:,0];dz=P[q,2]-ax[:,1]; an=np.arctan2(dx,dz)%(2*np.pi); k_=an/(2*np.pi)*48; a0=k_.astype(int)%48; af=k_-np.floor(k_); Rr=(R[i0,a0]*(1-af)+R[i0,(a0+1)%48]*af)*(1-ft)+(R[i0+1,a0]*(1-af)+R[i0+1,(a0+1)%48]*af)*ft
            Rr=Rr+.010*ss(c.hipY+.75*c.TL,c.hipY,y)*(np.sin(an*9+sd%7+2*noise3(P[q],5,sd))+.4*np.sin(an*19+sd%5)); r0=np.hypot(dx,dz); w=hang*ss(c.hipY+.80*c.TL,c.hipY+.55*c.TL,y)*np.clip((c.at_[q]<0)*1.,0,1); r1=np.maximum(r0,Rr); k2=1+(r1/np.maximum(r0,1e-4)-1)*w; P[q,0]=ax[:,0]+dx*k2; P[q,2]=ax[:,1]+dz*k2
        P2,F2,(W2,)=clip(P,c.TF,[c.TW],fld); m=c.add(M(P2,F2,mat,col,W2))
        fv=f(c.bat,c.blt,c.bty,c.B); c.cov|=(fv>cov)&(c.WB[:,[BI[x+s] for s in 'LR' for x in('ha','th','f1','f2')]].sum(1)<.3); return m
    def top_(c,hem=0.,sleeve=.95,neck=.99,rag=.02,vee=0,open_=0,sd=0,scoop=None):
        TL,AL=c.TL,c.armL; nx=c.J['neck'][0]; nz=c.J['neck'][2]
        def f(at,lt,ty,P):
            r=rag*(noise3(P,22,sd)+.6*noise3(P,60,sd+3)); body=np.minimum((ty-hem)*TL+r,(neck-ty)*TL+r*.3); 
            if scoop: body=np.minimum(body,np.hypot(P[:,0]-nx,P[:,2]-nz)-scoop) if False else body
            if vee: body=np.where(P[:,2]>nz,np.minimum(body,(neck-ty)*TL-(vee-np.abs(P[:,0]-nx)*2.2)),body)
            if open_: body=np.where(P[:,2]>nz,np.minimum(body,np.abs(P[:,0]-nx)-open_*(1.2-ty)),body)
            sl=(sleeve-at)*AL+r; return np.where(at>=0,np.where(at<.12,np.minimum(sl,np.maximum(body,0)+.0+at*AL),sl),np.where(lt>=0,np.minimum(body,(ty-hem)*TL+r),body))
        return f
    def legs_(c,waist=.12,length=.95,rag=.02,sd=0):
        TL=c.TL; LL=c.J['tlL'][1]-c.J['ftL'][1]
        def f(at,lt,ty,P): r=rag*(noise3(P,22,sd)+.6*noise3(P,60,sd+3)); return np.where(at>=0,-1,np.where(lt>=0,np.minimum((length-lt)*LL+r,(waist-ty)*TL),(waist-ty)*TL))
        return f
    def shirt(c,mat,col,hem=0.,sleeve=.95,neck=.99,rag=.015,vee=0,open_=0,**k): sd=int(c.r.integers(1e6)); return c.shell(c.top_(hem,sleeve,neck,rag,vee,open_,sd),None,mat,col,**{'hang':.9,'arm':.016,**k})
    def pants(c,mat,col,waist=.12,length=.95,rag=.015,**k): sd=int(c.r.integers(1e6)); return c.shell(c.legs_(waist,length,rag,sd),None,mat,col,**{'leg':.020,'ease':.014,'wob':.010,**k})
    def wrap(c,part,a,b,mat,col,turns=7,**k): # bandage: 'faL','shR'...
        s=part[-1]; J=c.J; t={'ua':'fa','fa':'ha','sh':'ft','tl':'sh'}[part[:2]]+s; A,B=J[part],J[t]; L=np.linalg.norm(B-A); d=(B-A)/L; q=c.WB[:,BI[part]]>.5; V=c.B[q]-A; u=V@d/L; rr=np.linalg.norm(V-(u*L)[:,None]*d,axis=1); n=turns*8; th=np.arange(n+1)/8*2*np.pi; tt=a+(b-a)*np.arange(n+1)/n; rad=np.array([rr[np.abs(u-x)<.08].max() if (np.abs(u-x)<.08).any() else .04 for x in tt])+.004; N=nrm(np.cross(d,[0,0,1.])); Bn=np.cross(d,N); h=(b-a)*L/turns*.62; P=[];F=[]
        for i in range(n+1):
            o=N*np.cos(th[i])+Bn*np.sin(th[i]); p=A+d*L*tt[i]+o*(rad[i]+.002*(i%3)); P+=[p-d*h,p+d*h]
        for i in range(n): F.append([2*i,2*i+1,2*i+3,2*i+2])
        P=np.array(P); return c.add(M(P,F,mat,col,c.near(P)).vary(.2,30))
    # -------------------------------------------------------------- hanging clothes: a lathe that finds the body and falls from it
    def rad(c,ys,ths,arms=False,legs=True,cx=None,win=.30,hy=.05):
        W=c.WB; ex=[k+s for s in 'LR' for k in((['fa','ha','th','f1','f2'] if arms else ['ua','fa','ha','th','f1','f2']))]; q=W[:,[BI[e] for e in ex]].sum(1)<.35
        if not legs: q&=W[:,[BI[k+s] for s in 'LR' for k in('sh','ft','to')]].sum(1)<.5
        ai=[BI[e] for e in ex]; V=np.concatenate([c.B[q]]+[m.P[(m.W[:,ai].sum(1)<.35)] for m in c.L if m.W is not None and len(m.P) and m.mat not in(HAIR,GLOW,EYE,TOOTH) and m.tag!='no']); cx=cx if cx is not None else c.axis(ys); R=np.zeros((len(ys),len(ths)))
        for i,y in enumerate(ys):
            v=V[np.abs(V[:,1]-y)<hy]-np.array([cx[i,0],0,cx[i,1]]); 
            if len(v)==0: continue
            D=np.stack([np.sin(ths),np.cos(ths)],1); h=(v[:,[0,2]]@D.T).max(0); # support function, then the hull radius from it
            co=np.cos(ths[:,None]-ths[None]); R[i]=np.where(co>.2,h[None]/np.maximum(co,.2),9).min(1)
        return R
    def surf(c,y,x=None,th=None,arms=False): # the outside of everything worn, at a height
        T=np.arange(72)/72*2*np.pi; key=(round(y,3),len(c.L),arms); c._s=getattr(c,'_s',{}); 
        if key not in c._s: c._s[key]=(c.rad(np.array([y]),T,arms=arms,hy=.035)[0],c.axis(np.array([y]))[0])
        R,cx=c._s[key]
        if th is not None: r=np.interp(th%(2*np.pi),np.append(T,2*np.pi),np.append(R,R[0])); return np.array([cx[0]+r*np.sin(th),y,cx[1]+r*np.cos(th)])
        X=cx[0]+R*np.sin(T); q=np.cos(T)>.05; i=np.where(q)[0][np.argmin(np.abs(X[q]-x))]; return np.array([x,y,cx[1]+R[i]*np.cos(T[i])])
    def ringr(c,y,D): # a smooth oval round the head at a height
        k=c.k_(); q=c.HP[(np.abs(c.HP[:,1]-min(y,c.top-.035*k))<.022*k)&(np.abs(c.HP[:,0]-c.E[0])<c.hw*1.02)]; 
        if len(q)<6: q=c.HP[np.abs(c.HP[:,1]-(c.top-.05*k))<.04*k]
        a=max(np.abs(q[:,0]-c.HC[0]).max(),c.hw*.80); zf,zb=q[:,2].max()-c.HC[2],c.HC[2]-q[:,2].min(); b=np.where(D[:,2]>0,max(zf,c.hw*.8),max(zb,c.hw*.8)); return 1/np.sqrt((D[:,0]/a)**2+(D[:,2]/b)**2)
    def axis(c,ys):
        J=c.J; K=[(J['ftL'][1],0,(J['ftL'][2]+J['ftR'][2])/2+.03),(J['shL'][1],0,(J['shL'][2]+J['shR'][2])/2),(J['hips'][1],J['hips'][0],J['tlL'][2]+.01),(J['chest'][1],J['chest'][0],J['chest'][2]+.05),(J['neck'][1],J['neck'][0],J['neck'][2]),(J['head'][1],J['head'][0],J['head'][2])]; K=np.array(sorted(K)); return np.stack([np.interp(ys,K[:,0],K[:,1]),np.interp(ys,K[:,0],K[:,2])],1)
    def skw(c,P): # skirts: the hips hold the top, each leg pulls its own side lower down
        J=c.J; y=P[:,1]; w=np.zeros((len(P),29)); hY=c.hipY; kY=J['shL'][1]; fY=J['ftL'][1]; a=ss(hY+.05,kY,y); b=ss(kY+.1*(hY-kY),(kY+fY)/2,y); x=P[:,0]-J['hips'][0]; s=np.clip(.5+x/(2.2*abs(J['tlL'][0])+1e-6),0,1); s=s*s*(3-2*s); up=ss(hY+.02,J['spine'][1]+.06,y)
        leg=.72*a; w[:,BI['tlL']]=leg*(1-.55*b)*s; w[:,BI['tlR']]=leg*(1-.55*b)*(1-s); w[:,BI['shL']]=leg*.55*b*s; w[:,BI['shR']]=leg*.55*b*(1-s); r=1-leg; w[:,BI['hips']]=r*(1-up); w[:,BI['spine']]=r*up; return w
    def drape(c,y1,y0,mat,col,ease=.02,flare=.10,fold=.015,nf=9,rag=.03,seg=52,rows=16,open_=0,arms=False,gap=(0,0),wt=None,fall=.94,cover=True,front=1.,back=1.,neckr=None,asym=0,side=0):
        """from y1 down to y0 (metres). open_: half angle left open in front. arms: go over the upper arms too"""
        sd=int(c.r.integers(1e6)); ys=np.linspace(y1,y0,rows+1); th=np.linspace(open_,2*np.pi-open_,seg+1) if open_ else np.arange(seg)/seg*2*np.pi; cx=c.axis(ys); R=c.rad(ys,th,arms=arms,cx=cx); L=max(1e-6,y1-y0); 
        if neckr is not None: R[0]=np.minimum(R[0],neckr)
        t=(y1-ys)/L; ph=c.r.random()*6; prev=None; out=[]; 
        for i in range(len(ys)):
            r=R[i]+ease*(1 if neckr is None else min(1,.3+t[i]*4)); 
            if prev is not None: r=np.maximum(r,prev*(1-(1-fall)*(1.2 if t[i]<.3 else .5)))
            prev=r.copy(); r=r+flare*t[i]**1.4*L*(1+.15*(front-1)*np.cos(th)); amp=fold*(.25+1.3*t[i]); r=r+amp*(np.sin(nf*th+ph+2*noise3(np.stack([np.sin(th),np.cos(th),th*0+ys[i]*1.5],1),1.7,sd))+.5*np.sin((nf*2+1)*th+ph*2+3*t[i])); out.append(r)
        R=np.array(out); P=np.stack([cx[:,0:1]+R*np.sin(th),np.repeat(ys[:,None],len(th),1),cx[:,1:2]+R*np.cos(th)],-1); m=len(th)
        if asym or side: P[...,1]+=(t[:,None])*(asym*np.cos(th)+side*np.sin(th))
        P=P.reshape(-1,3); F=np.array([[i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j] for i in range(rows) for j in range(seg)]); f=P[:,1]-(y0+.012)-rag*(1+noise3(P*[1,.3,1],19,sd)+.7*noise3(P*[1,.3,1],47,sd+1)) if not(asym or side) else np.repeat(1-t,m)*L-.012-rag*(1+noise3(P*[1,.3,1],19,sd)+.7*noise3(P*[1,.3,1],47,sd+1))
        W=c.skw(P) if wt is None else wt(P); up=ss(c.hipY+.10*c.TL,c.hipY+.35*c.TL,P[:,1])[:,None]; 
        if wt is None and y1>c.hipY+.1*c.TL: Wn=c.near(P,10); a=[BI[k+s] for s in 'LR' for k in('ua','fa','ha','th','f1','f2')]; Wn[:,a]*=.0 if not arms else .5; Wn/=np.maximum(Wn.sum(1,keepdims=True),1e-9); W=W*(1-up)+Wn*up
        P2,F2,(W2,)=clip(P,F,[W],f); 
        if cover and not open_: c.cov|=(c.B[:,1]<y1-.05)&(c.B[:,1]>y0+max(.05,rag*2.2+.03)+abs(asym)+abs(side))&(c.bat<0)
        return c.add(M(P2,F2,mat,col,W2))
    def sleeves(c,mat,col,a=.0,b=1.0,r0=.02,r1=.09,rag=.02,seg=16,rows=9,fold=.006,which='LR'): # wide hanging sleeves
        for s in which:
            J=c.J; A,B,D=J['ua'+s],J['fa'+s],J['ha'+s]; q=c.WB[:,[BI['ua'+s],BI['fa'+s]]].sum(1)>.6; V=c.B[q]; P=[];sd=int(c.r.integers(1e6)); T=np.linspace(a,b,rows+1)
            def cp(t): return A+(B-A)*t*2 if t<.5 else B+(D-B)*(t-.5)*2
            pts=np.array([cp(t) for t in T]); pts=np.array([pts[max(0,i-1):i+2].mean(0) for i in range(len(pts))]); Tn=nrm(np.gradient(pts,axis=0)); N=nrm(np.cross(Tn[0],[0,0,1.]))
            for i,t in enumerate(T):
                d=Tn[i]; N=nrm(N-d*(N@d)); Bn=np.cross(d,N); rel=V-pts[i]; near=np.abs(rel@d)<.04; rb=np.linalg.norm(rel[near]-(rel[near]@d)[:,None]*d,axis=1).max() if near.any() else .04; k=(t-a)/(b-a); r=min(rb,.16)+r0+(r1-r0)*k**2; an=np.arange(seg)/seg*2*np.pi; o=np.cos(an)[:,None]*N+np.sin(an)[:,None]*Bn; dn=np.maximum(0,-o[:,1])*r1*k**2*1.1; P.append(pts[i]+o*(r+dn+fold*np.sin(an*5+i*.7))[:,None])
            P=np.concatenate(P); F=np.array([[i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j] for i in range(rows) for j in range(seg)]); u=np.repeat((1-(T-a)/(b-a))*c.armL*(b-a),seg)-rag*(1+noise3(P,25,sd)); W=c.near(P,10); P2,F2,(W2,)=clip(P,F,[W],u); c.add(M(P2,F2,mat,col,W2))
    def belt(c,mat,col,y=.12,w=.05,ease=.03,sag=0): 
        Y=c.hipY+y*c.TL; th=np.arange(40)/40*2*np.pi; ys=np.array([Y+w/2,Y-w/2]); base=[m for m in c.L if m.W is not None]; V=np.concatenate([m.P[(np.abs(m.P[:,1]-Y)<.04)&(m.W[:,[BI[k+s] for s in 'LR' for k in('fa','ha','ua')]].sum(1)<.3)] for m in base]+[c.B[(np.abs(c.B[:,1]-Y)<.04)&(c.bat<0)]]); cx=c.axis(np.array([Y]))[0]; D=np.stack([np.sin(th),np.cos(th)],1); h=((V[:,[0,2]]-cx)@D.T).max(0); co=np.cos(th[:,None]-th[None]); R=np.where(co>.2,h[None]/np.maximum(co,.2),9).min(1)+.006
        P=np.concatenate([np.stack([cx[0]+R*np.sin(th),np.full(40,q)-sag*(1+np.cos(th)),cx[1]+R*np.cos(th)],1) for q in ys]); F=np.array([[j,(j+1)%40,40+(j+1)%40,40+j] for j in range(40)]); c.beltR=(cx,R,Y); return c.add(M(P,F,mat,col,c.skw(P)))
    def onbelt(c,a): cx,R,Y=c.beltR; i=int(a/(2*np.pi)*40)%40; return np.array([cx[0]+(R[i]+.01)*np.sin(a),Y,cx[1]+(R[i]+.01)*np.cos(a)]),np.array([np.sin(a),0,np.cos(a)])
    # -------------------------------------------------------------- the head
    def hullr(c,pts,ctr,D,win=.42): # reach of the points in each direction, softened
        v=pts-ctr; h=(v@D.T).max(0); co=D@D.T; return np.where(co>.35,h[None]/np.maximum(co,.35),9).min(1)
    def headgrid(c,nu=26,nv=16,v1=2.5,ease=.012,extra=None,ctr=None): # u round from the front, v down from the crown
        u=np.arange(nu)/nu*2*np.pi; v=np.linspace(0,v1,nv+1); U,V_=np.meshgrid(u,v); D=np.stack([np.sin(V_)*np.sin(U),np.cos(V_),np.sin(V_)*np.cos(U)],-1).reshape(-1,3); pts=c.HP if extra is None else np.concatenate([c.HP,extra]); ctr=c.HC if ctr is None else ctr; r=c.hullr(pts,ctr,D)+ease; F=np.array([[i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j] for i in range(nv) for j in range(nu)]); return ctr+D*r[:,None],F,U.ravel(),V_.ravel(),D
    def hood(c,mat,col,ease=.022,op=.85,drop=.10,peak=0,rag=.01,deep=0,cape=.10):
        P,F,U,V_,D=c.headgrid(ease=ease,nv=15,v1=2.35); k=c.k_(); f=np.abs(np.arctan2(np.sin(U),np.cos(U))); sd=int(c.r.integers(1e6)); P=P+D*(.006*noise3(P,16,sd))[:,None]
        P[:,2]+=deep*ss(1.5,.6,f)*np.sin(V_); P+=np.outer(peak*ss(.9,0,V_),[0,1,-.7])
        a=f*np.sin(V_); fr=c.E[1]; g=np.sqrt((P[:,0]-c.E[0])**2/(op*c.hw)**2+((P[:,1]-(c.E[1]-.02*k))/(op*c.fh*.52))**2)-1; g=np.where(D[:,2]>.0,g,1); P2,F2,_=clip(P,F,[],g); w=np.zeros((len(P2),29)); t=ss(c.chin,c.chin-.06,P2[:,1]); w[:,BI['head']]=1-t; w[:,BI['neck']]=t; m=c.add(M(P2,F2,mat,col,w)); q=(c.HP[:,1]>c.E[1]); hf=np.sqrt((c.B[:,0]-c.E[0])**2/(op*c.hw*1.25)**2+((c.B[:,1]-(c.E[1]-.02*k))/(op*c.fh*.65))**2); c.cov|=c.hd&((c.B[:,2]<c.HC[2]-.01)|(hf>1)&(c.B[:,1]>c.E[1]))
        if cape: # it goes on down over the shoulders
            y1=c.chin+.015; ys=np.linspace(y1,c.nekY-cape,8); th=np.arange(36)/36*2*np.pi; cx=c.axis(ys); R=c.rad(ys,th,arms=True,cx=cx)+.018; R[0]=np.maximum(R[0],c.hw*.85); 
            for i in range(1,8): R[i]=np.maximum(R[i],R[i-1]*.98)
            Q=np.stack([cx[:,0:1]+R*np.sin(th),np.repeat(ys[:,None],36,1),cx[:,1:2]+R*np.cos(th)],-1).reshape(-1,3); G=np.array([[i*36+j,i*36+(j+1)%36,(i+1)*36+(j+1)%36,(i+1)*36+j] for i in range(7) for j in range(36)]); W=c.near(Q,12); t=ss(c.nekY+.02,c.chin,Q[:,1])[:,None]; hw=np.zeros((1,29)); hw[0,BI['neck']]=1; W=W*(1-t)+hw*t; f=Q[:,1]-(c.nekY-cape+.01)-(rag+.01)*(1+noise3(Q,24,sd)); Q,G,(W,)=clip(Q,G,[W],f); c.add(M(Q,G,mat,col,W))
        return m
    def cap(c,mat,col,v0=1.35,ease=.008,front=None,wob=0): # anything that sits close on the skull. v0: how far down, radians from the crown
        P,F,U,V_,D=c.headgrid(nv=10,v1=1.9,ease=ease); f=np.cos(U); lim=(v0-V_+(.0 if front is None else (front*np.maximum(0,f)))); P=P+D*(wob*noise3(P,20,5))[:,None]; P2,F2,_=clip(P,F,[],lim); c.cov|=c.hd&(c.B[:,1]>c.HC[1]+c.hw*.9); return c.piece((P2,F2),mat,col,'head')
    def brim(c,mat,col,y,w,seg=28,droop=.0,th=.006,oval=1.,wob=0,curl=0): # a hat brim at height y
        t=np.arange(seg)/seg*2*np.pi; D=np.stack([np.sin(t),t*0,np.cos(t)],1); ctr=np.array([c.HC[0],y,c.HC[2]]); r0=c.ringr(y,D)+.012; P=[]
        for i in range(5): k=i/4; r=r0+w*k*(1+oval*0); P.append(ctr+D*r[:,None]+np.outer(-droop*k**1.6+curl*np.abs(np.sin(t))*k**2+wob*np.sin(3*t+1)*k,[0,1,0]))
        P=np.concatenate(P); F=np.array([[i*seg+j,(i+1)*seg+j,(i+1)*seg+(j+1)%seg,i*seg+(j+1)%seg] for i in range(4) for j in range(seg)]); c.hatr=r0; return c.piece(solid(P,tri(F),th),mat,col,'head')
    def crown(c,mat,col,y,h,taper=.9,topk=.6,dent=0,seg=28,lean=0): # hat crown above y
        c.hatY=y+.004
        t=np.arange(seg)/seg*2*np.pi; D=np.stack([np.sin(t),t*0,np.cos(t)],1); ctr=np.array([c.HC[0],y,c.HC[2]]); r0=c.ringr(y,D)+.012; P=[]; rows=8
        for i in range(rows+1): k=i/rows; r=r0*(1+(taper-1)*k); e=(1-k)/(1-topk) if k>topk else 1; r=r*np.sqrt(max(0,1-(1-min(1,e))**2)) if topk<1 else r*(1 if i<rows else .02); yy=h*min(k*1.0,1); P.append(ctr+D*r[:,None]+[lean*k,yy-(dent*(1-min(1,e)) if k>topk else 0),0])
        P=np.concatenate(P); F=np.array([[i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j] for i in range(rows) for j in range(seg)]); c.cov|=c.hd&(c.B[:,1]>y+.012); return c.piece((P,F),mat,col,'head')
    def scalp(c,lo=0.,wid=1.): # vertices hair grows from
        N=c.N; y=(c.B[:,1]-c.E[1])/(c.top-c.E[1]); z=c.B[:,2]; line=.62+.10*np.cos((c.B[:,0]-c.E[0])/c.hw*2.2); fr=ss(c.HC[2]+.0,c.brow,z); need=np.where(z>c.HC[2]+.01,line*fr+(1-fr)*(.1),-.55); return np.where(c.hd&(y>need+lo)&(np.abs(N).sum(1)>0)&~c.ear())[0]
    def ear(c): return c.hd&(np.abs(c.B[:,0]-c.E[0])>c.hw*.97)&(np.abs(c.B[:,1]-c.E[1]+.01)<.045*c.k_())
    def locks(c,roots,dirs,L,wid,mat,col,seg=6,grav=1.,curl=0,stick=.5,cj=.18,sides=3,lift=.004,part=0,keep=None): # tapered strands that lie on the head and then fall
        r=c.r; P=[];F=[];C=[];W=[]; col=lin(col); n=0; k=c.k_(); body=np.concatenate([c.HP]); ctr=c.HC; 
        sh=c.J['neck'][1]
        for p,d in zip(roots,dirs):
            ln=L*(.75+.5*r.random()); st=ln/seg; q=p.copy(); v=nrm(d+r.normal(size=3)*.12); path=[q-d*.004]; ph=r.random()*6
            for i in range(seg):
                v=nrm(v+np.array([0,-grav*.78,0])+curl*np.array([np.sin(i*1.7+ph),0,np.cos(i*1.7+ph)])); q=q+v*st
                # stay outside the head and the shoulders
                e=(q-ctr)/np.array([c.hw*1.04,(c.top-c.chin)*.60,(c.brow-c.back)/2*1.06]); l=np.linalg.norm(e)
                if l<1 and q[1]>c.chin-.02: o=nrm(q-ctr); q=ctr+(q-ctr)/max(l,.2)+o*lift
                if q[1]<sh+.05: dd,j=c.tree.query(q); nn=c.N[j]; h=(q-c.B[j])@nn; q=q+nn*max(0,.02+lift-h)
                path.append(q.copy())
            path=np.array(path); w=wid*(.75+.7*r.random())*np.array([.55,1,1.05,1,.85,.6,.12][:seg+1] if seg==6 else np.linspace(1,.12,seg+1)); Tn=nrm(np.gradient(path,axis=0)); out=nrm(path-ctr*[1,0,1]-np.array([0,1,0])*np.minimum(path[:,1:2],ctr[1])); sd=nrm(np.cross(Tn,out)); up=np.cross(sd,Tn); up*=np.sign((up*out).sum(1)+1e-9)[:,None]
            T=np.concatenate([path-sd*w[:,None],path+up*w[:,None]*.45,path+sd*w[:,None]]); m_=seg+1; G=np.array([[j+o*m_,j+1+o*m_,m_*(o+1)+j+1,m_*(o+1)+j] for o in(0,1) for j in range(seg)]); G=tri(G)[:,::-1]
            cc=col*(1+cj*r.normal()); cc=np.clip(cc,.004,1)*np.linspace(.62,1.08,seg+1)[:,None]; P.append(T);F.append(G+n);n+=len(T);C.append(np.concatenate([cc*.8,cc*1.12,cc*.8])); t=ss(c.chin-.02,c.chin-.22*k,T[:,1]); g=np.zeros((len(T),29)); g[:,BI['head']]=1-t; g[:,BI['neck']]=t*.45; g[:,BI['chest']]=t*.55; W.append(g)
        if not P: return None
        return c.add(M(np.concatenate(P),np.concatenate(F),mat,np.concatenate(C),np.concatenate(W)))
    def hair(c,col,L=.2,n=90,wid=.0125,curl=.1,grav=1.,back=1.,mat=HAIR,lo=0,base=True,up=0,wild=0,seg=6,tex=None):
        S=c.scalp(lo); k=c.k_(); 
        if base: f=np.zeros(13380); f[S]=1; T=tri(c.BF); T=T[f[T].sum(1)==3]; 
        if base and len(T): u=np.unique(T); m=np.full(13380,-1); m[u]=np.arange(len(u)); w=np.zeros((len(u),29)); w[:,BI['head']]=1; c.add(M(c.B[u]+c.N[u]*.005*k,m[T],mat,lin(col)*.6,w))
        n=int(n*1.9); i=c.r.choice(S,min(n,len(S)),replace=False); R=c.B[i]; N=c.N[i]; sx=np.sign(R[:,0]-c.E[0]+1e-6); g=np.outer(sx,[.9,0,0])+np.outer(np.where(R[:,2]>c.HC[2],-.55*back,-.45),[0,0,1.])+np.array([0,-.55+up*2.2,0]); g=g-N*(g*N).sum(1)[:,None]*(1 if up==0 else .2); d=nrm(g)+N*(.06+wild); return c.locks(R,nrm(d),L,wid*k,mat,col,grav=grav,curl=curl,seg=seg)
    def beard(c,col,L=.1,n=60,wid=.0095,curl=.1,stache=True,area=1.,mat=HAIR):
        k=c.k_(); y=c.B[:,1]; x=np.abs(c.B[:,0]-c.E[0]); my=c.chin+(c.E[1]-c.chin)*.36; q=c.hd&(c.N[:,2]>-.2)&(y<my+(x/c.hw)**2*.05*k)&(y>c.chin-.02*k)&(x<c.hw*.95*area)&(c.B[:,2]>c.HC[2]-.0)&((np.abs(y-my)>.012*k)|(x>.026*k)); 
        if stache: q|=c.hd&(np.abs(y-my-.016*k)<.006*k)&(x<.03*k)&(c.N[:,2]>.3)
        S=np.where(q)[0]; 
        if len(S)<4: return
        n=int(n*1.7); i=c.r.choice(S,min(n,len(S)),replace=n>len(S)); return c.locks(c.B[i]+c.r.normal(size=(len(i),3))*.002,nrm(c.N[i]*.55+[0,-.6,.1]),L,wid*k,mat,col,curl=curl,seg=5,lift=.002)
    def braid(c,start,end,r,col,mat=HAIR,n=14,sag=.0,bone=None,tie='#3a2a1c'):
        a,b=np.array(start,float),np.array(end,float); t=np.linspace(0,1,n*2+1); path=a+(b-a)*t[:,None]; path[:,2]+=sag*np.sin(t*np.pi); path[:,0]+=.25*r*np.sin(t*n*np.pi); rr=r*(1-.45*t)*(1+.28*np.abs(np.sin(t*n*np.pi))); P,F=tube(path,rr,7,oval=.8); W=np.zeros((len(P),29)); q=ss(c.chin,c.chin-.2,P[:,1]); W[:,BI['head']]=1-q; W[:,BI['neck']]=.4*q; W[:,BI['chest']]=.6*q; c.add(M(P,F,mat,col,W).vary(.25,60)); T,G=at(torus(r*.62,r*.22,10,5),path[-3],rot([1,0,0],np.pi/2)); w=np.repeat(W[-3:-2],len(T),0); c.add(M(T,G,HIDE,tie,w))
    def eyes(c,iris='#5a4326',white='#cfc4ae',pupil=1.,blind=(),r=None,glow=False):
        for s,g in(('l','L'),('r','R')):
            h=np.unique(mh.FACES[f'helper-{s}-eye']); V=c.P[h]; ctr=(V.max(0)+V.min(0))/2; R=(V[:,0].max()-V[:,0].min())/2*1.0
            t=np.array([0,.11*pupil,.12*pupil,.2,.37,.40,.47,.8,1.3,1.75]); seg=14; q,F=lathe(np.stack([np.sin(t),np.cos(t)],1),seg); q=np.stack([q[:,0],-q[:,2],q[:,1]],1); ir=lin(iris);wh=lin(white); cols=[[.004]*3,[.004]*3,ir*.6,ir*1.15,ir*.7,ir*.28,wh,wh*.95,wh*[.85,.6,.55],wh*[.6,.35,.3]]
            if g in blind: cols=[wh*.8]*4+[wh*.7]*2+[wh]*4
            C=np.repeat(np.array(cols),seg,0); m=M(q*R+ctr,F,GLOW if glow else EYE,C); c.add(m.bind('head'))
    def teeth(c,col='#b9a77f'):
        for n,b in(('upper','head'),('lower','jaw')): T=mh.FACES[f'helper-{n}-teeth']; u=np.unique(T); m=np.full(len(c.P),-1); m[u]=np.arange(len(u)); c.add(M(c.P[u],m[T],TOOTH,col).bind(b))
