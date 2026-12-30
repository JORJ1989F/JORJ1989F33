import numpy as np, json, struct, os, sys, gzip
import mh, parts as K
from parts import lin,ss,noise3,vnorm,tri,nrm,BI
OUT='/root/w/gen/raw/'; os.makedirs(OUT,exist_ok=True)
def skincol(c,tone,s):
    B=c.B;J=c.J;k=c.k_();tn=lin(tone); tn=(tn*.80+tn.mean()*.20)*1.05; C=np.tile(tn,(13380,1)); E=c.E; x=np.abs(B[:,0]-E[0]); y=B[:,1]; z=B[:,2]; hd=c.hd
    my=c.chin+(E[1]-c.chin)*.36; red=lin(s.get('blush','#a8503c')); lum=lin(tone).mean(); 
    def mix(m,col,a): nonlocal C; C=C*(1-(m*a)[:,None])+np.asarray(col)*(m*a)[:,None]
    fr=hd&(z>c.HC[2]); rel=np.clip(lum/.25,.25,1)
    mix(fr*np.exp(-((x/(.032*k))**2+((y-my)/(.0095*k))**2)**2),red*.55*rel,.62*s.get('lips',1))
    mix(fr*np.exp(-((x-.045*k)/(.022*k))**2-((y-E[1]+.045*k)/(.022*k))**2),red*rel,.35*s.get('ruddy',1)); mix(fr*np.exp(-(x/(.016*k))**2-((y-E[1]+.045*k)/(.018*k))**2),red*rel,.45*s.get('ruddy',1)); mix(c.ear()*1.,red*rel,.35)
    ex=min(abs(J['eyeL'][0]-E[0]),abs(J['eyeR'][0]-E[0])); mix(fr*np.exp(-((x-ex)/(.024*k))**2-((y-E[1]+.004*k)/(.017*k))**2),lin(tone)*[.42,.30,.30],s.get('sock',.75))
    for g in 'LR':
        w=c.WB[:,[BI[a+g] for a in('ha','th','f1','f2')]].sum(1); mix(ss(.4,.9,w),lin(tone)*[.62,.50,.42],.55); f=c.WB[:,BI['f2'+g]]; d=np.linalg.norm(B-J['fe'+g],axis=1); mix((f>.6)*ss(.035*k,.012*k,d),lin('#8a7452')*.8,.7); w=c.WB[:,[BI['ft'+g],BI['to'+g]]].sum(1); mix(ss(.4,.9,w),lin('#2c2118'),.62)
    return np.clip(C,0,1)
def ao(P,N,F,rays=20,step=9): # how closed in each point is, from a coarse grid of the whole figure
    vs=.018; lo=P.min(0)-vs*3; dim=((P.max(0)-lo)/vs+4).astype(int); G=np.zeros(dim,bool); a,b,c=(P[F[:,i]] for i in range(3))
    for u,v in [(0,0),(1,0),(0,1),(.5,.5),(.5,0),(0,.5),(.33,.33),(.25,.25),(.25,.6),(.6,.25)]: q=((a*(1-u-v)+b*u+c*v-lo)/vs).astype(int); G[q[:,0],q[:,1],q[:,2]]=True
    rng=np.random.default_rng(3); D=nrm(rng.normal(size=(rays,3))); occ=np.zeros(len(P)); wt=np.zeros(len(P))
    for d in D:
        s=N@d; dd=np.where(s[:,None]<0,-d,d); s=np.abs(s); hit=np.zeros(len(P)); 
        for k in range(1,step+1): q=((P+N*vs*1.6+dd*vs*1.25*k-lo)/vs).astype(int); q=np.clip(q,0,dim-1); h=G[q[:,0],q[:,1],q[:,2]]; hit=np.maximum(hit,h*(1-(k-1)/step))
        occ+=hit*s;wt+=s
    return np.clip(1-occ/wt*.95,0.12,1)
def assemble(pid,c,tone,s,meta):
    BF=tri(c.BF); keep=~(c.cov[BF].all(1)); BF=BF[keep]; u=np.unique(BF); m=np.full(13380,-1); m[u]=np.arange(len(u)); body=K.M(c.B[u],m[BF],K.SKIN,skincol(c,tone,s)[u],c.WB[u]); Ps=[];Fs=[];Cs=[];Ws=[];Ms=[];Ns=[];n=0
    for i,p in enumerate([body]+c.L):
        if p is None or len(p.F)==0: continue
        P,F,C,W=p.P,p.F,p.C,p.W
        if i and p.mat not in(K.EYE,K.GLOW,K.TOOTH): g=C.mean(1,keepdims=True); C=np.clip((g+(C-g)*.80)*(1.35 if p.mat in(K.METAL,K.HAIR) else 1.65)+.004,0,1)
        if p.sharp: # hard edges: split by face direction
            idx=F.ravel(); P=P[idx];C=C[idx];W=W[idx];F=np.arange(len(idx)).reshape(-1,3); fn=nrm(np.cross(P[1::3]-P[0::3],P[2::3]-P[0::3])); key=np.round(np.concatenate([P,np.repeat(fn,3,0)*50],1),4); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); P=P[ix];C=C[ix];W=W[ix];F=inv.ravel()[F]
        N=vnorm(P,F)
        if i==0: N=c.N[u]
        Ps.append(P);Fs.append(F+n);Cs.append(C);Ws.append(W);Ns.append(N);sd=(i*37+pid*11)%251; hand=0
        if i==0: hw=c.WB[u][:,[BI[a+g] for g in 'LR' for a in('ha','th','f1','f2')]].sum(1); fw=c.WB[u][:,[BI[a+g] for g in 'LR' for a in('ft','to')]].sum(1); hdw=c.WB[u][:,[BI['head'],BI['jaw']]].sum(1); sdv=np.where(hdw>.4,200+55*np.minimum(hdw,1),np.where(hw>.02,100*np.minimum(hw,1),0)); sdv=np.where(hdw>.4,255,np.where(hw>.02,np.minimum(hw,1)*100,0))
        else: sdv=np.full(len(P),sd)
        Ms.append(np.stack([np.full(len(P),p.mat),sdv],1)); n+=len(P)
    P=np.concatenate(Ps);F=np.concatenate(Fs);C=np.concatenate(Cs);W=np.concatenate(Ws);Mt=np.concatenate(Ms);N=np.concatenate(Ns)
    z=W.sum(1)<1e-6
    if z.any(): W=W.copy(); W[z]=c.near(P[z])
    A=ao(P,N,F); hd=(Mt[:,0]==0)&(Mt[:,1]==255); A[hd]=.45+.55*A[hd]; o=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,o,1); w=w/w.sum(1,keepdims=True); wq=np.round(w*255).astype(int); wq[:,0]+=255-wq.sum(1)
    J={k:[round(float(e),4) for e in v] for k,v in c.J.items()}; meta=dict(meta,J=J,H=round(float(c.J['top'][1]),3),E=[round(float(e),4) for e in c.E],hw=round(float(c.hw),4),chin=round(float(c.chin),4),top=round(float(c.top),4),brow=round(float(c.brow),4))
    with open(OUT+f'{pid:03d}.raw','wb') as f:
        h=json.dumps(meta).encode(); f.write(struct.pack('<III',len(h),len(P),F.size)); f.write(h); f.write(P.astype('<f4').tobytes()); f.write(N.astype('<f4').tobytes()); f.write(np.sqrt(np.clip(C,0,1)).astype('<f4').tobytes()); f.write(A.astype('<f4').tobytes()); f.write(Mt.astype('u1').tobytes()); f.write(o.astype('u1').tobytes()); f.write(wq.astype('u1').tobytes()); f.write(F.astype('<u4').tobytes())
    return len(P),len(F)
