from parts import *
import parts as K
PI=np.pi
_ST=lambda g:[[g*.22,-1,.12],[g*.02,-.10,1],[0,.02,1]]
_CR=lambda g:[[g*.32,-1,.22],[-g*.62,-.02,.85],[-g*1,.05,.45]]
HOLDS={'staff':(None,_ST(-1)),'staffL':(_ST(1),None),'cradle':(_CR(1),_CR(-1)),'book':([[.22,-1,.28],[-.30,.25,1],[-.1,.35,1]],None),'bowl':([[.24,-1,.25],[-.25,.05,1],[-.1,.1,1]],[[-.24,-1,.25],[.35,.02,1],[.5,.1,1]]),'bell':(None,[[-.55,-.55,.55],[-.10,.85,.55],[0,.55,.9]]),'horn':(None,[[-.62,-.35,.62],[.55,.80,.10],[.45,.35,.55]])} # the same numbers as HOLD in js/folk.js
def Rx(a): return rot([1,0,0],a)
def Ry(a): return rot([0,1,0],a)
def Rz(a): return rot([0,0,1],a)
class Kin(Ctx):
    # ---------------------------------------------------------------- on the face
    def fp(c,x,y,out=.004): X=c.E[0]+x*c.hw; Y=c.E[1]+y*c.hw; return np.array([X,Y,c.face(X,Y)+out])
    def onface(c,w,h,y=0,out=.012,tilt=0): return np.array([c.E[0],c.E[1]+y,c.nose+out])
    def eyeholes(c,rx=.017,ry=.012,cy=0): k=c.k_(); ex=abs(c.J['eyeL'][0]-c.J['eyeR'][0])/2; ey=c.E[1]-cy; return [(-ex,ey,rx*k,ry*k),(ex,ey,rx*k,ry*k)]
    def mask(c,mat,col,w=1.25,h=1.15,shape=None,curve=None,th=.010,eyes='round',mouth=None,y=-.02,out=.006,extra=(),nose=0,brow=0,wob=.0,bend=.3,bone='head',nx=22,ny=26):
        W=w*c.hw*2; H=h*c.fh; k=c.k_(); auto=curve is None or curve>1; curve=.85*max(.02,c.nose+out-(c.HC[2]+.02*k))/(c.hw*max(.9,min(w,1.15)))**2 if auto else curve/k; bend=.55*(c.nose-c.brow+.01*k)/(c.fh*.45)**2+.6*bend if auto else bend
        cy=(c.chin+c.top)/2+y; ho=[]
        ex=abs(c.J['eyeL'][0]-c.J['eyeR'][0])/2; e=c.E[1]-cy
        if eyes=='round': ho+=[(-ex,e,.016*k,.013*k),(ex,e,.016*k,.013*k)]
        if eyes=='slit': ho+=[(-ex,e,.022*k,.0055*k),(ex,e,.022*k,.0055*k)]
        if eyes=='tall': ho+=[(-ex,e,.010*k,.028*k),(ex,e,.010*k,.028*k)]
        if eyes=='one': ho+=[(ex,e,.018*k,.018*k)]
        if eyes=='big': ho+=[(-ex*1.1,e,.026*k,.024*k),(ex*1.1,e,.026*k,.024*k)]
        if eyes=='slot': ho+=[(0,e,.060*k,.010*k)]
        my=c.chin+(c.E[1]-c.chin)*.36-cy
        if mouth=='o': ho.append((0,my,.014*k,.018*k))
        if mouth=='line': ho.append((0,my,.032*k,.005*k))
        if mouth=='wide': ho.append((0,my,.045*k,.013*k))
        if mouth=='teeth': ho+=[((i-2.5)*.013*k,my,.0045*k,.014*k) for i in range(6)]
        ho+=list(extra); P,F=plate(W,H,th,shape or (lambda u,v:1-(np.abs(u)**2.6+np.abs(v)**3)),curve,nx,ny,bend,ho)
        zc=c.nose+out-0*k; z=P[:,2]; x=P[:,0]; yy=P[:,1]+cy
        if nose: P[:,2]+=nose*k*np.exp(-(x/(.014*k))**2-((yy-(c.E[1]-.032*k))/(.026*k))**2)
        if brow: P[:,2]+=brow*k*np.exp(-((yy-c.E[1]-.022*k)/(.010*k))**2)*(np.abs(x)<W*.42)
        P=P+np.array([c.E[0],cy,zc]); 
        if wob: P[:,2]+=wob*noise3(P,30/k,int(c.r.integers(1e5)))
        c.piece((P,F),mat,col,bone); c.strap(.02*k); return (W,H,cy,zc)
    def strap(c,y=0,col='#2a1e14',w=.008,mat=HIDE,ease=.004): 
        P,F,U,V_,D=c.headgrid(nu=30,nv=30,v1=2.2,ease=ease); f=w-np.abs(P[:,1]-(c.E[1]+y)); f=np.where(D[:,2]>.55,-1,f); P,F,_=clip(P,F,[],f); return c.piece((P,F),mat,col,'head') if len(F) else None
    def blindfold(c,mat,col,h=.030,tails=.18,y=0,both=True): 
        k=c.k_(); P,F,U,V_,D=c.headgrid(nu=40,nv=40,v1=2.3,ease=.006); f=h*k*(1-.25*np.abs(np.sin(U)))-np.abs(P[:,1]-(c.E[1]+y*k)-.004*np.sin(U*3)); P,F,_=clip(P,F,[],f); c.piece((P,F),mat,col,'head').vary(.15,40)
        for i in(-1,1):
            if tails: a=np.array([c.HC[0]+i*.01,c.E[1]+y*k,c.back-.008]); path=[a,a+[i*.012,-tails*.3,-.022],a+[i*.02,-tails*.7,-.02],a+[i*.028,-tails,-.012]]; c.hang(path,.012*k,mat,col)
    def hang(c,path,w,mat,col,bones=None,flat=True): 
        P,F=tube(np.array(path),w,6,oval=.18 if flat else 1.); W=np.zeros((len(P),29)); q=ss(c.chin,c.chin-.2,P[:,1]); W[:,BI['head']]=1-q; W[:,BI['neck']]=.4*q; W[:,BI['chest']]=.6*q; m=M(P,F,mat,col,W); 
        if bones: m.bind(bones)
        return c.add(m)
    def veil(c,mat,col,y1=.03,drop=.3,ease=.02,frontonly=False,rag=.02,flare=.12):
        sd=int(c.r.integers(1e6)); k=c.k_(); n=40; th=np.arange(n)/n*2*PI; top=c.E[1]+y1; ys=np.linspace(top,c.chin-drop,14); D=np.stack([np.sin(th),0*th,np.cos(th)],1); P=[];pr=None
        for i,y in enumerate(ys):
            q=c.HP[np.abs(c.HP[:,1]-y)<.03*k]; r=c.hullr(q,np.array([c.HC[0],y,c.HC[2]]),D)+ease if len(q)>8 else pr*1.0; 
            if y<c.chin: r=np.maximum(r,c.rad(np.array([y]),th,arms=True,cx=np.array([[c.HC[0],c.HC[2]]]))[0]+ease)
            r=r if pr is None else np.maximum(r,pr*.995); pr=r; t=i/13; r=r*(1+flare*t)+.010*t*np.sin(9*th+sd%7)+.006*np.sin(17*th); P.append(np.stack([c.HC[0]+r*np.sin(th),0*th+y,c.HC[2]+r*np.cos(th)],1))
        P=np.concatenate(P); F=np.array([[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(13) for j in range(n)]); f=P[:,1]-(c.chin-drop+.006)-rag*(1+noise3(P,26,sd)); 
        if frontonly: f=np.minimum(f,np.tile(np.cos(th)+.1,14)*.2)
        W=np.zeros((len(P),29)); W[:,BI['head']]=1; P,F,(W,)=clip(P,F,[W],f); return c.add(M(P,F,mat,col,W))
    def goggles(c,col='#2a2622',glass='#0a1a14',r=.024,glow=False):
        k=c.k_()
        for g in 'LR': e=c.J['eye'+g]; p=np.array([e[0],e[1],c.face(e[0],e[1])+.004]); c.piece(at(tube([[0,0,-.012*k],[0,0,.016*k]],r*k,14,cap=False),p),METAL,col,'head'); c.piece(at(ball(r*.95*k,12,6,(1,1,.25)),p+[0,0,.010*k]),GLOW if glow else EYE,glass,'head')
        c.strap(0,'#1c1510',.010*k)
    # ---------------------------------------------------------------- on the head
    def antlers(c,size=.4,tines=4,col='#6b5a40',spread=.6,mat=TOOTH,y=.0,one=0,twist=0,r=.016):
        k=c.k_()
        for g in ([one] if one else [-1,1]):
            b=np.array([c.HC[0]+g*c.hw*.45,c.top-.012*k+y,c.HC[2]+.01]); d=np.array([g*spread,1,-.25]); n=9; path=[b]; v=nrm(d)
            for i in range(n): v=nrm(v+np.array([g*(.10 if i<4 else -.20),.05,.10*(i>3)-.05+twist*.1])); path.append(path[-1]+v*size/n)
            c.piece(tube(path,np.linspace(r*k,.003,n+1),7),mat,col,'head').vary(.2,40)
            for j in range(tines): i=2+int(j*(n-3)/max(1,tines)); p=path[i]; t=nrm(np.array([g*(.15+.5*c.r.random()),.55+.3*c.r.random(),.85-.2*j])); L=size*(.30-.03*j); c.piece(tube([p,p+t*L*.5,p+t*L+[0,.05*L/.3*.6,0]],[r*k*.7,r*k*.5,.002],6),mat,col,'head')
        c.strap(.055*k)
    def branches(c,n=9,L=.35,col='#3c332a',mat=BARK,spread=.9,twigs=2,r=.010,band=True,moss=None,bone='head',base=None,back=.2):
        for i in range(n):
            a=i/n*2*PI+c.r.random()*.5; b=np.array([c.HC[0]+np.sin(a)*c.hw*.8,c.E[1]+.06*c.k_(),c.HC[2]+np.cos(a)*c.hw*.95]) if base is None else base+np.array([np.sin(a)*.05,0,np.cos(a)*.03]); d=nrm(np.array([np.sin(a)*spread,1.1+c.r.random()*.5,np.cos(a)*spread*.7-back])); l=L*(.6+.7*c.r.random()); path=[b]; v=d
            for j in range(6): v=nrm(v+c.r.normal(size=3)*.22); path.append(path[-1]+v*l/6)
            c.piece(tube(path,np.linspace(r*(.8+.5*c.r.random()),.002,7),5),mat,col,bone).vary(.3,30)
            for t in range(twigs): j=2+c.r.integers(4); v=nrm(v*0+nrm(path[j]-path[j-1])+c.r.normal(size=3)*.7); q=path[j]; ln=l*(.2+.25*c.r.random()); e=[q,q+v*ln*.5,q+v*ln+c.r.normal(size=3)*.02]; c.piece(tube(e,[r*.5,r*.35,.0015],4),mat,col,bone)
            if moss and i%2==0: q=path[3]; c.strands(q,.10+.1*c.r.random(),5,.004,MOSS,moss,bone)
        if band and base is None: c.band(.06,.012,mat,col)
    def strands(c,p,L,n,w,mat,col,bone,spread=.02):
        P=[];F=[];k=0
        for i in range(n): a=p+c.r.normal(size=3)*spread*[1,.2,1]; e=c.r.normal(size=3)*.02; T,G=tube([a,a+[e[0],-L*.5,e[2]],a+[e[0]*1.5,-L*(.8+.4*c.r.random()),e[2]*1.5]],[w,w*.8,w*.2],4,cap=False,oval=.5); P.append(T);F.append(G+k);k+=len(T)
        return c.piece((np.concatenate(P),np.concatenate(F)),mat,col,bone).vary(.3,50)
    def band(c,y,h,mat,col,ease=.010,wob=0): k=c.k_(); P,F,U,V_,D=c.headgrid(nu=36,nv=34,v1=1.9,ease=ease); f=h*k-np.abs(P[:,1]-(c.E[1]+y*k)+wob*np.sin(U*4)); P,F,_=clip(P,F,[],f); return c.piece((P,F),mat,col,'head')
    def halo(c,R=.17,r=.006,col='#7a5a28',mat=METAL,gap=.5,y=.0,z=-.05,rays=0,ray=.05,flat=False): # the open ring
        k=c.k_(); ctr=np.array([c.HC[0],c.E[1]+.03*k+y,c.back+z]); T=torus(R*k,r*k,34,6,gap,2*PI-gap); c.piece(at(T,ctr),mat,col,'head'); 
        for i in range(rays): a=gap+.1+(2*PI-2*gap-.2)*i/max(1,rays-1); d=np.array([np.sin(a),np.cos(a),0]); c.piece(tube([ctr+d*R*k,ctr+d*(R+ray*(1 if i%2 else .65))*k],[r*k*.8,r*k*.25],5),mat,col,'head')
        for g in(-1,1): c.piece(tube([ctr+[g*R*k*.86,-R*k*.5,0],[c.HC[0]+g*c.hw*.8,c.E[1],c.HC[2]-.03]],r*k*.7,5),mat,col,'head')
    def feathers(c,n=9,L=.22,col='#2a2622',fan=1.6,back=.4,y=.05,tip=None,w=.018,ctr=None,bone='head',up=1.):
        k=c.k_()
        for i in range(n):
            a=(i/(max(1,n-1))-.5)*fan; b=np.array([c.HC[0]+np.sin(a)*c.hw*.7,c.E[1]+y*k+.03*np.cos(a),c.HC[2]-.02]) if ctr is None else ctr; d=nrm(np.array([np.sin(a),np.cos(a)*up,-back])); l=L*(.8+.35*c.r.random()); s=nrm(np.cross(d,[0,0,1.])); t=np.linspace(0,1,8); wd=w*k*np.sin(np.clip(t*1.05+.06,0,1)*PI)**.6; mid=b+d*l*t[:,None]+np.outer(t**2*l*.18,[0,-.3,-1]); P=np.concatenate([mid-s*wd[:,None],mid+[0,0,.004],mid+s*wd[:,None]]); F=[[j,j+1,8+j+1,8+j] for j in range(7)]+[[8+j,8+j+1,16+j+1,16+j] for j in range(7)]; C=np.tile(lin(col),(24,1)); 
            if tip: C[np.tile(t>.72,3)]=lin(tip)
            c.piece((P,F),FEATHER,C,bone)
    def pot(c,mat=METAL,col='#3a3734',h=.14,taper=.92,y=.03,rim=True,handle=None,lean=0): # a bucket, a pot or a basket worn as a hat
        k=c.k_(); Y=c.E[1]+y*k; c.hatY=Y; c.crown(mat,col,Y,(c.top-Y)+h*k*.35,taper,.97,0,26,lean); 
        if rim: t=np.arange(27)/26*2*PI; D=np.stack([np.sin(t),0*t,np.cos(t)],1); r=c.ringr(Y,D)+.016; c.piece(tube(np.array([c.HC[0],Y,c.HC[2]])+D*r[:,None],.006*k,5),mat,col,'head')
        if handle=='bail': c.piece(tube([[c.HC[0]+np.sin(a)*(c.hw+.015),Y+.01-np.cos(a)*.0+(-.10*k)*np.cos(a),c.HC[2]+.02] for a in np.linspace(-PI/2,PI/2,12)],.003,5),METAL,col,'head')
        if handle=='side': c.piece(tube([[c.HC[0]+c.hw,Y+.05,c.HC[2]],[c.HC[0]+c.hw+.16*k,Y+.07,c.HC[2]+.02]],.008,6),WOOD,'#4a3522','head')
    def candles(c,n=7,y=.075,col='#c8bb98',lit=False):
        k=c.k_()
        for i in range(n): a=i/n*2*PI+.2; p=np.array([c.HC[0]+np.sin(a)*(c.hw+.012),c.E[1]+y*k,c.HC[2]+np.cos(a)*(c.hw+.02)]); h=.05+.05*c.r.random(); c.piece(at(tube([[0,0,0],[0,h*k,0]],.009*k,8),p),TOOTH,col,'head'); c.piece(at(tube([[0,h*k,0],[.002,h*k+.012,0]],.0015,4),p),HAIR,'#0a0908','head')
        c.band(y,.010,METAL,'#4a4238')
    def cage(c,h=.36,w=1.9,col='#5a4c38',n=16,mat=METAL,y=-.02): # a birdcage, worn
        R=c.hw*w; y0=c.chin-.05+y; ctr=np.array([c.HC[0],0,c.HC[2]+.01]); H=h*c.k_()
        def pr(t): return R*(1 if t<.55 else np.sqrt(max(0,1-((t-.55)/.45)**2))),y0+H*t
        for i in range(n): a=i/n*2*PI; c.piece(tube([ctr+[np.sin(a)*pr(t)[0],pr(t)[1],np.cos(a)*pr(t)[0]] for t in np.linspace(0,1,10)],.0026,4),mat,col,'head')
        for t in(0,.28,.55): r,yy=pr(t); c.piece(at((lambda q:(q[0][:,[0,2,1]],q[1]))(torus(r,.004,28,5)),ctr+[0,yy,0]),mat,col,'head')
        c.piece(at(torus(.02,.004,10,5),ctr+[0,y0+H+.018,0]),mat,col,'head')
    def nest(c,col='#5a4a30',eggs=0,R=1.25): 
        for i in range(34): a=c.r.random()*6.28; Y=c.top-.02*c.k_()+c.r.random()*.05; q=c.hw*R*(.8+.35*c.r.random()); path=[[c.HC[0]+np.sin(a+t)*q,Y+c.r.normal()*.008,c.HC[2]+np.cos(a+t)*q] for t in np.linspace(0,1.3,5)]; c.piece(tube(path,.004,4),STRAW,col,'head')
        for i in range(eggs): c.piece(at(ball(.018,10,8,(1,1.25,1)),[c.HC[0]+(i-1)*.03,c.top+.022,c.HC[2]+.01*(i%2)]),TOOTH,'#8fa9a0','head')
    def bonnet(c,mat,col,deep=.10,trim=None): 
        P,F,U,V_,D=c.headgrid(ease=.016,nv=16,v1=2.15,nu=30); f=np.abs(np.arctan2(np.sin(U),np.cos(U))); P=P+D*(.004*np.sin(U*14)*np.sin(V_))[:,None]; g=np.where(D[:,2]>0,np.sqrt(((P[:,0]-c.E[0])/(1.0*c.hw))**2+((P[:,1]-c.E[1]+.01)/(.56*c.fh))**2)-1,1); P,F,_=clip(P,F,[],g); c.piece((P,F),mat,col,'head'); c.cov|=c.hd&(c.B[:,2]<c.HC[2]-.01)
        n=22; a=np.linspace(-2.25,2.25,n); rows=5; Q=[]; 
        for j in range(rows): t=j/(rows-1); r=1.03+.32*t; Q.append(np.stack([c.E[0]+np.sin(a)*c.hw*r,c.E[1]-.005+np.cos(a)*c.fh*.52*r,c.HC[2]+.02+t*deep*c.k_()*(1-.25*np.abs(a)/2.25)+.0*a],1))
        Q=np.concatenate(Q); G=np.array([[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(rows-1) for j in range(n-1)]); c.piece(solid(Q,tri(G),.004),mat,trim or col,'head')
        for s in(-1,1): c.hang([[c.E[0]+s*c.hw*.8,c.chin+.03,c.HC[2]+.04],[c.E[0]+s*.02,c.chin-.03,c.HC[2]+.06],[c.E[0]+s*.03,c.chin-.16,c.HC[2]+.08]],.010,mat,trim or col)
    def kerchief(c,mat,col,ease=.010,tail=.12): 
        P,F,U,V_,D=c.headgrid(ease=ease,nv=16,v1=2.3,nu=30); k=c.k_(); g=P[:,1]-(c.E[1]+.035*k)+np.clip((c.HC[2]+.02-P[:,2])*2.2,0,.13*k); P=P+D*(.003*np.sin(U*9+V_*4))[:,None]; P,F,_=clip(P,F,[],g); c.piece((P,F),mat,col,'head'); c.cov|=c.hd&(c.B[:,1]>c.E[1]+.06*k); a=np.array([c.HC[0],c.E[1]-.04*k,c.back-.012]); 
        for s in(-1,1): c.hang([a,a+[s*.02,-tail*.4,-.02],a+[s*.035,-tail,-.012]],.018*k,mat,col)
    def horns(c,L=.16,col='#2c2620',out=1.,curl=1.,r=.018): 
        k=c.k_()
        for g in(-1,1): b=np.array([c.HC[0]+g*c.hw*.7,c.E[1]+.065*k,c.HC[2]+.01]); path=[b]; v=np.array([g*out,.5,0.]); 
        for g in(-1,1):
            b=np.array([c.HC[0]+g*c.hw*.7,c.E[1]+.065*k,c.HC[2]+.01]); path=[b]; v=nrm(np.array([g*out,.5,0.]))
            for i in range(8): v=nrm(v+curl*np.array([-g*.10,.16,.12])); path.append(path[-1]+v*L/8)
            c.piece(tube(path,np.linspace(r*k,.002,9),8),TOOTH,col,'head').vary(.25,80)
    def helmet(c,col='#3f3a2c',mat=METAL,lamp=True,brim=.03,y=.045): k=c.k_(); Y=c.E[1]+y*k; c.crown(mat,col,Y,c.top-Y+.018*k,1.,.35); c.brim(mat,col,Y,brim*k,droop=.006); 
    def lampfront(c,y=.09,col='#6a5530',glass='#141210',r=.022): k=c.k_(); p=np.array([c.E[0],c.E[1]+y*k,c.face(c.E[0],c.E[1]+min(y,.05)*k)+.012*k]); c.piece(at(tube([[0,0,0],[0,0,.03*k]],[r*k*.7,r*k],14),p),METAL,col,'head'); c.piece(at(ball(r*.85*k,12,5,(1,1,.2)),p+[0,0,.031*k]),EYE,glass,'head')
    # ---------------------------------------------------------------- round the neck and on the chest
    def chest(c,y=.72,x=0.,out=.0,pad=.03): # a point on the clothes over the breastbone: y from hip 0 to neck 1
        Y=c.hipY+y*c.TL; X=c.J['chest'][0]+x*c.TL; q=c.surf(Y,X); q[2]+=out+.004; return q
    def backp(c,y=.6,x=0.):
        Y=c.hipY+y*c.TL; q=c.surf(Y,th=np.pi); q[0]=c.J['chest'][0]+x*c.TL; return q
    def cord(c,y=.70,wide=.5,r=.004,mat=HIDE,col='#2a1c12',n=22): # a necklace line: returns its points
        a=np.linspace(0,2*PI,n+1); pts=[]; Yn=c.hipY+.99*c.TL; Yd=c.hipY+y*c.TL; J=c.J['neck']
        for t in a:
            f=(1+np.cos(t))/2; Y=Yn+.012-(Yn-Yd+.012)*f**1.25; x=np.sin(t)*wide*.42*c.TL*(1-.35*f); 
            if np.cos(t)>-.15: q=c.surf(Y,J[0]+x); q[2]+=.008
            else: q=c.surf(Y,th=np.pi-np.sin(t)*1.2); q[2]-=.006
            pts.append(q)
        pts=np.array(pts); P,F=tube(pts,r,5,cap=False); m=c.add(M(P,F,mat,col,c.softw(P))); return pts
    def softw(c,P): W=np.zeros((len(P),29)); t=ss(c.hipY+.55*c.TL,c.hipY+.3*c.TL,P[:,1]); W[:,BI['chest']]=1-t; W[:,BI['spine']]=t; return W
    def tag(c,y=.72,R=.026,n=None): # the brass check everybody has: round, with a hole and a number. The number is tallies cut in the edge
        k=min(1.4,max(.7,c.k_())); pts=c.cord(y,.45); p=pts[0]+[0,-.024*k,.004]; c.piece(at(tube([[0,0,-.0015],[0,0,.0025]],R*k,18),p),METAL,'#a8842f',{'chest':.85,'spine':.15}); c.piece(at(torus(R*k*.62,.0022,18,4,.45,2*PI-.45),p+[0,0,.004]),METAL,'#3a2c10',{'chest':.85,'spine':.15}); c.piece(at(tube([[0,.004,0],[0,.024*k,-.002]],.002,4),p),HIDE,'#1c130c','chest'); return p
    def charms(c,kind='spoons',y=.66,n=11,wide=.55,col=None,mat=None,size=1.):
        pts=c.cord(y,wide); m=len(pts)-1; k=min(1.5,max(.8,c.k_()))*size; o=[int(round(i)) for i in np.linspace(-m*.27,m*.27,n)]
        for j,i in enumerate(o): c.charm(kind,pts[i%m],k,j,col,mat)
    def charm(c,kind,p,k,j,col=None,mat=None,bone={'chest':.8,'spine':.2}):
        p=p+np.array([0,-.004,.004]); r=c.r
        def A(PF,mt,cl): c.piece(PF,mat if mat is not None else mt,col or cl,bone)
        if kind=='spoons': A(tube([p,p+[0,-.075*k,.002]],[.003*k,.0025*k],5),METAL,'#8a8578'); A(at(ball(.016*k,10,6,(.75,1.15,.3)),p+[0,-.09*k,.004]),METAL,'#8a8578')
        if kind=='buttons': A(at(tube([[0,0,0],[0,0,.004]],(.011+.006*r.random())*k,12),p+[0,-.012*k,0]),TOOTH,['#7a2018','#b8a888','#1c2c44','#2a5a3c','#c49a3a','#d8d0c0'][j%6])
        if kind=='teeth': A(tube([p,p+[0,-.030*k,.003]],[.006*k,.0012],6),TOOTH,'#c2b48e')
        if kind=='bones': A(tube([p,p+[0,-.03*k,.0],p+[0,-.10*k,.004]],[.008*k,.0045*k,.008*k],6),TOOTH,'#b3a47e')
        if kind=='keys': A(at(torus(.010*k,.0025*k,10,5),p+[0,-.012*k,0]),METAL,'#4a3a26'); A(tube([p+[0,-.02*k,0],p+[0,-.065*k,0]],.003*k,5),METAL,'#4a3a26'); A(at(box(.012*k,.014*k,.003),p+[.006*k,-.06*k,0]),METAL,'#4a3a26')
        if kind=='tags': A(at(tube([[0,0,0],[0,0,.003]],.018*k,14),p+[0,-.02*k,.002]),METAL,'#94742c')
        if kind=='bells': A(at(lathe([(.003,.016),(.010,.012),(.013,0),(.018,-.014),(.017,-.015)],12),p+[0,-.016*k,0],s=k),METAL,'#7a5e2a')
        if kind=='cones': A(at(ball(.013*k,8,7,(1,1.9,1)),p+[0,-.026*k,0]),BARK,'#5a4028')
        if kind=='shells': A(at(tube([[0,0,0],[0,-.04,0]],.008,8),p,s=k),METAL,['#7a2a1a','#8a6a24'][j%2])
        if kind=='leaves': A(at(ball(.02*k,8,6,(.6,1.7,.12)),p+[0,-.032*k,0]),MOSS,['#33401c','#4a4a20','#5a3a18'][j%3])
        if kind=='wool': A(at(ball(.018*k,9,7),p+[0,-.014*k,0]),WOOL,['#7a2f22','#24384a','#8a7038','#3a4a2a'][j%4])
    def scarf(c,mat,col,h=.05,ease=.02,tail=.35,bulk=.018): 
        k=c.k_(); y=c.chin-.02*k; c0=(c.J['neck']+c.J['head'])/2; n=24; a=np.linspace(0,2*PI,n+1); Q=np.array([[c0[0]+np.sin(t)*(c.nw()+ease+.01),y-.035*k+.012*np.cos(t+1),c0[2]+.01+np.cos(t)*(c.nw()+ease+.02)] for t in a]); 
        for d in(0,-.030*k): P,F=tube(Q+[0,d,0],bulk*k,8,cap=False); W=np.zeros((len(P),29)); W[:,BI['neck']]=.6;W[:,BI['chest']]=.4; c.add(M(P,F,mat,col,W).vary(.15,30))
        if tail: p=Q[0]+[.03*k,-.02,.02]; z=c.chest(.7,.05)[2]+.012; path=np.array([p,[p[0]+.01,c.hipY+.8*c.TL,max(p[2],z)],[p[0]+.02,c.nekY-tail*.8,z],[p[0]+.02,c.nekY-tail,z]]); P,F=tube(path,.034*k,8,oval=.22); c.add(M(P,F,mat,col,c.softw(P)))
    def nw(c): q=c.B[(np.abs(c.B[:,1]-(c.J['neck'][1]+c.J['head'][1])/2)<.02)&(c.bat<0)]; return np.abs(q[:,0]-c.J['neck'][0]).max() if len(q) else .06
    def ruff(c,mat,col,R=.15,n=16,y=0,th=.0,amp=.018,layers=2): 
        c0=c.J['neck'][0],c.chin-.035*c.k_()+y,(c.J['neck'][2]+c.J['head'][2])/2
        for l in range(layers):
            a=np.arange(n*4)/(n*4)*2*PI; P=[];rows=4
            for i in range(rows): t=i/(rows-1); r=c.nw()+.006+(R*(1-.12*l))*t; P.append(np.stack([c0[0]+np.sin(a)*r,c0[1]-l*.018-.10*t*R+amp*t*np.sin(a*n+l),c0[2]+np.cos(a)*r],1))
            m=n*4; F=np.array([[i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j] for i in range(rows-1) for j in range(m)]); Q=np.concatenate(P); W=np.zeros((len(Q),29)); W[:,BI['neck']]=.5;W[:,BI['chest']]=.5; c.add(M(Q,F,mat,col,W))
    def sign(c,txt=None,w=.34,h=.22,col='#6a5a44',y=.52,ink='#1a120c',strokes=5): # a board hung on the chest
        p=c.chest(y,0,.012,.10); P,F=plate(w,h,.014,None,0,8,6); c.piece(at((P,F),p+[0,0,.014]),WOOD,col,{'chest':.6,'spine':.4},sharp=True); 
        for s in(-1,1): c.piece(tube([p+[s*w*.4,h*.48,.008],[c.J['neck'][0]+s*c.nw()*1.1,c.nekY+.02,c.J['neck'][2]]],.004,5),HIDE,'#1c130c','chest')
        for i in range(strokes): c.piece(at(box(.012,h*.55,.003),p+[(i-(strokes-1)/2)*w*.14,0,.017],Rz(c.r.normal()*.12)),HIDE,ink,{'chest':.6,'spine':.4})
        return p
    def slats(c,n=7,w=.045,h=.34,y=.45,mat=WOOD,col='#5a4a36',spread=.16,back=False): # armour of boards or bark
        for i in range(n): x=(i/(n-1)-.5)*2*spread/c.TL; p=c.chest(y,x,.010,.05) if not back else c.backp(y,x)-[0,0,.012]; hh=h*(.85+.3*c.r.random()); c.piece(at(box(w*(.8+.3*c.r.random()),hh,.012),p,Ry(np.sign(x)*abs(x)*c.TL*1.6*(1 if not back else -1))@Rz(c.r.normal()*.04)),mat,lin(col)*(.8+.4*c.r.random()),{'chest':.5,'spine':.5},sharp=True)
    # ---------------------------------------------------------------- at the waist and on the back
    def dangle(c,kind,a,L=.12,k=1.,col=None): 
        p,d=c.onbelt(a); b={'hips':.65,('tlL' if p[0]>c.J['hips'][0] else 'tlR'):.35}; q=p+d*.018
        def A(PF,mt,cl): c.piece(PF,mt,col or cl,b)
        if kind!='pouch' : A(tube([p,q+[0,-L*.5,0]],.003,4),HIDE,'#1c130c')
        q=q+[0,-L*.5,0]
        if kind=='cup': A(at(lathe([(.001,-.07),(.034,-.07),(.038,0),(.035,0),(.032,-.06)],14),q,s=k),METAL,'#8c8a80')
        if kind=='pan': A(at(lathe([(.001,0),(.08,0),(.092,.025),(.088,.025),(.078,.006)],20),q-[0,.10*k,0],frame([1,0,0],[0,1,0]) if False else Rx(PI/2)@Ry(0),k),METAL,'#24211f'); A(tube([q,q+[0,-.06*k,0]],.008,6),METAL,'#24211f')
        if kind=='boot': c.boot(q+[0,-.02,0],k,b,col or '#2e2016',Ry(a)@Rx(.5))
        if kind=='pouch': A(at(ball(.05*k,12,8,(1,1.1,.6)),p+d*.02+[0,-.05*k,0],Ry(a)),HIDE,'#4a3420')
        if kind=='ladle': A(tube([q,q+[0,-.20*k,.004]],.004,5),METAL,'#6a675e'); A(at(lathe([(.001,-.03),(.022,-.024),(.03,0),(.028,0)],12),q-[0,.215*k,0],s=k),METAL,'#6a675e')
        if kind=='bones': 
            for i in range(4): A(tube([q+[.012*(i-1.5),0,0],q+[.02*(i-1.5),-.12*k*(.8+.3*c.r.random()),0]],[.007,.005],6),TOOTH,'#b3a47e')
        if kind=='herbs': c.strands(q,.14*k,12,.006,STRAW,col or '#5a5c2c',b,.012); A(at(torus(.016,.004,10,5),q,Rx(PI/2)),HIDE,'#2a1c12')
        if kind=='bell': A(at(lathe([(.004,.05),(.022,.045),(.03,.015),(.045,-.02),(.043,-.022)],16),q-[0,.05*k,0],s=k),METAL,'#6a5024')
        if kind=='hammer': A(tube([q,q+[0,-.22*k,0]],.009,6),WOOD,'#5a4026'); A(at(box(.09*k,.03*k,.03*k),q-[0,.22*k,0]),METAL,'#2c2a28')
        if kind=='rope': 
            for i in range(4): A(at(torus((.055+.004*i)*k,.007*k,22,5),q-[0,.05*k,0]+d*.012*(i-1.5),Ry(a)),STRAW,'#8a7446')
        if kind=='doll': c.doll(q-[0,.06*k,0],.8*k,b)
        if kind=='lamp': c.lantern(q-[0,.10*k,0],k*.8,b)
        if kind=='fish': A(at(ball(.05*k,10,8,(.32,1.6,.18)),q-[0,.08*k,0]),METAL,'#6a7478'); A(at(ball(.025*k,6,4,(1,.6,.1)),q-[0,.17*k,0]),METAL,'#566064')
        if kind=='skull': c.critter(q-[0,.05*k,0],k,b)
        if kind=='bottle': A(at(lathe([(.001,-.13),(.028,-.13),(.030,-.05),(.012,-.02),(.011,0),(.001,0)],12),q,s=k),EYE,col or '#123024')
        if kind=='book': A(at(box(.09*k,.12*k,.03*k),q-[0,.06*k,0],Ry(a)),HIDE,'#2a1614')
    def lantern(c,p,k,b,col='#4a3a24',glass='#1a1c18',lit=False,R=None): 
        A=lambda PF,m,cl:c.piece(at(PF,p,R,k),m,cl,b); A(lathe([(.001,-.085),(.055,-.085),(.055,-.06),(.03,-.05)],14),METAL,col); A(lathe([(.034,-.05),(.042,-.01),(.034,.035)],12),GLOW if lit else EYE,glass); A(lathe([(.04,.035),(.03,.055),(.012,.075),(.001,.08)],12),METAL,col); 
        for s in(-1,1): A(tube([[s*.05,-.06,0],[s*.052,0,0],[s*.036,.05,0]],.004,4),METAL,col)
        A(tube([[np.sin(t)*.05,.05+np.cos(t)*.06,0] for t in np.linspace(-1.5,1.5,9)],.003,4),METAL,col)
    def boot(c,p,k,b,col='#2e2016',R=None): 
        R=np.eye(3) if R is None else R; P1=lathe([(.045,0),(.043,-.08),(.040,-.15),(.044,-.20)],10); f=tube([[0,-.185,-.02],[0,-.185,.05],[0,-.195,.12],[0,-.198,.15]],[.042,.044,.040,.022],10,oval=.75); s=at(box(.075,.014,.20),[0,-.225,.055]); 
        for q,cl in((P1,col),(f,col),(s,'#14100c')): c.piece(at(q,p,R,k),HIDE,cl,b)
    def bootsneck(c,k=.8,col='#33241a',n=2): 
        for i in range(n): s=-1 if i%2 else 1; p=c.chest(.62-.10*(i//2),s*.16,.05,.05); c.piece(tube([[c.J['neck'][0]+s*c.nw(),c.nekY+.02,c.J['neck'][2]+.01],p+[0,0,-.02],p],.004,5),HIDE,'#1c130c','chest'); c.boot(p,k,{'chest':.6,'spine':.4},lin(col)*(1 if i<2 else 1.6),Rx(.25)@Ry(s*.4))
    def doll(c,p,k,b,dress='#6a2a22'): A=lambda PF,m,cl:c.piece(at(PF,p,None,k),m,cl,b); A(at(ball(.022,10,8),[0,.075,0]),TOOTH,'#b8a88a'); A(lathe([(.012,.055),(.02,.02),(.045,-.06),(.04,-.06)],12),WOOL,dress); A(tube([[-.05,.03,0],[0,.045,0],[.05,.03,0]],.007,5),STRAW,'#8a7446'); A(tube([[-.012,-.05,0],[-.014,-.10,0]],.007,5),STRAW,'#8a7446'); A(tube([[.012,-.05,0],[.014,-.10,0]],.007,5),STRAW,'#8a7446')
    def critter(c,p,k,b,col='#b7a985'): A=lambda PF,m,cl:c.piece(at(PF,p,None,k),m,cl,b); A(ball(.03,12,8,(.9,.8,1.0)),TOOTH,col); A(at(tube([[0,-.005,.02],[0,-.012,.06],[0,-.016,.085]],[.018,.013,.006],8),[0,0,0]),TOOTH,col); A(at(ball(.009,8,6),[.015,.003,.024]),HAIR,'#0a0806'); A(at(ball(.009,8,6),[-.015,.003,.024]),HAIR,'#0a0806')
    def pack(c,kind,k=1.,y=.62,col=None): 
        p=c.backp(y); b={'chest':.8,'spine':.2}; 
        def A(PF,m,cl,R=None,sharp=False): c.piece(at(PF,p,R,k),m,col or cl,b,sharp=sharp)
        if kind=='sticks':
            for i in range(20): a=c.r.random()*6.28; q=np.sqrt(c.r.random())*.11; o=np.array([0,np.sin(a)*q,-.13+np.cos(a)*q]); L=.38+.2*c.r.random(); c.piece(at(tube([o+[-L,c.r.normal()*.03,0],o+[0,0,c.r.normal()*.02],o+[L,c.r.normal()*.03,0]],.008+.008*c.r.random(),5),p,None,k),BARK,lin('#46392c')*(.7+.6*c.r.random()),b)
        if kind=='frame': 
            for s in(-1,1): A(tube([[s*.15,-.35,-.03],[s*.13,.42,-.05]],.014,6),WOOD,'#5a4630')
            for j in range(5): A(tube([[-.17,-.3+j*.16,-.04],[.17,-.3+j*.16,-.04]],.010,6),WOOD,'#5a4630')
            A(at(box(.34,.26,.18),[0,-.05,-.16]),HIDE,'#4a3826'); A(at(tube([[-.24,.2,-.15],[.24,.2,-.15]],.075,12),[0,0,0]),WOOL,'#3a4438')
        if kind=='chair': 
            for s in(-1,1): A(tube([[s*.19,-.32,-.05],[s*.19,.55,-.05]],.016,6),WOOD,'#6a4e30'); A(tube([[s*.19,-.32,-.42],[s*.19,.10,-.42]],.015,6),WOOD,'#6a4e30'); A(tube([[s*.19,-.14,-.05],[s*.19,-.14,-.42]],.010,5),WOOD,'#6a4e30')
            A(at(box(.44,.03,.42),[0,.10,-.24]),WOOD,'#7a5c38',sharp=True); 
            for j in range(3): A(at(box(.38,.055,.014),[0,.27+j*.11,-.05]),WOOD,'#6a4e30',sharp=True)
        if kind=='clock': A(at(box(.30,.72,.18),[0,.05,-.11]),WOOD,'#3c2415',sharp=True); A(at(box(.36,.08,.22),[0,.44,-.11]),WOOD,'#3c2415',sharp=True); A(at(tube([[0,0,0],[0,0,-.012]],.105,24),[0,.22,-.20]),PAPER,'#c8b890'); A(at(box(.008,.08,.004),[.0,.25,-.216]),METAL,'#141210'); A(at(box(.05,.008,.004),[.02,.22,-.216]),METAL,'#141210'); A(at(box(.18,.30,.006),[0,-.10,-.202]),EYE,'#0c0a08')
        if kind=='crib': 
            A(at(box(.42,.05,.26),[0,-.12,-.18]),WOOD,'#5a4028',sharp=True)
            for i in range(7): 
                for z in(-.06,-.30): A(tube([[-.2+i*.0667,-.12,z],[-.2+i*.0667,.14,z]],.008,5),WOOD,'#6a4e30')
            for z in(-.06,-.30): A(tube([[-.23,.14,z],[.23,.14,z]],.012,6),WOOD,'#5a4028')
            A(at(ball(.12,12,8,(1.4,.5,.8)),[0,-.03,-.18]),WOOL,'#8a8472')
        if kind=='basket': A(at(lathe([(.001,-.30),(.13,-.30),(.17,-.05),(.19,.18),(.175,.18),(.15,-.05)],18),[0,0,-.19]),STRAW,'#7a5e34'); A(at(ball(.16,14,8,(1,.5,1)),[0,.16,-.19]),MOSS,'#33401e')
        if kind=='door': A(at(box(.62,1.25,.045),[0,.02,-.07]),WOOD,'#6a6456',sharp=True); 
        if kind=='door':
            for x in(-.15,.15): 
                for yy,h in((.32,.44),(-.24,.46)): A(at(box(.22,h,.012),[x,yy,-.098]),WOOD,'#544e42',sharp=True)
            A(at(ball(.022,10,8),[.26,-.02,-.115]),METAL,'#6a5024')
        if kind=='wheel': A(at(torus(.34,.022,30,6),[0,.05,-.10]),WOOD,'#5a4630'); [A(tube([[0,.05,-.10],[np.sin(a)*.34,.05+np.cos(a)*.34,-.10]],.012,5),WOOD,'#5a4630') for a in np.arange(10)/10*2*PI]; A(at(tube([[0,0,-.04],[0,0,.04]],.045,12),[0,.05,-.10]),METAL,'#2c2622')
        if kind=='kettle': A(at(lathe([(.001,-.22),(.13,-.20),(.19,-.05),(.17,.10),(.15,.13),(.19,.15),(.17,.15)],20),[0,0,-.20]),METAL,'#1e1c1a')
        if kind=='roll': A(at(tube([[-.32,.12,-.12],[.32,.12,-.12]],.09,14),[0,0,0]),PELT,'#5a4430'); [A(at(torus(.092,.008,16,5),[x,.12,-.12],Ry(PI/2)),HIDE,'#1c130c') for x in(-.18,.18)]
        if kind=='wings': 
            for s in(-1,1):
                for i in range(9): a=.25+i*.17; L=.75-.045*i; A(tube([[s*.05,.12,-.04],[s*np.sin(a)*L*.5,.12+np.cos(a)*L*.5,-.10],[s*np.sin(a)*L,.12+np.cos(a)*L*.95-.05,-.16]],[.012,.009,.003],5),BARK,'#40362b')
        if kind=='antlerrack': 
            for s in(-1,1):
                for i in range(3): b0=np.array([s*.05,.0+i*.14,-.04]); e=b0+[s*(.42-.06*i),.30,-.05]; A(tube([b0,b0+[s*.25,.05,-.06],e],[.018,.014,.004],6),TOOTH,'#8a7852'); A(tube([b0+[s*.25,.05,-.06],b0+[s*.27,.24,.02]],[.011,.002],5),TOOTH,'#8a7852')
        if kind=='school': A(at(box(.52,.03,.36),[0,.10,-.22],Rx(-.12)),WOOD,'#6a4a2c',sharp=True); A(at(box(.48,.12,.32),[0,.02,-.22]),WOOD,'#553a22',sharp=True); [A(tube([[s*.22,.02,-.08],[s*.22,-.40,-.12]],.014,5),METAL,'#1e1c1a') for s in(-1,1)]; [A(tube([[s*.22,.02,-.36],[s*.22,-.40,-.32]],.014,5),METAL,'#1e1c1a') for s in(-1,1)]
        if kind=='window': [A(at(box(.05,.72,.04),[x,.10,-.06]),WOOD,'#8a8674',sharp=True) for x in(-.27,0,.27)]; [A(at(box(.58,.05,.04),[0,y0,-.06]),WOOD,'#8a8674',sharp=True) for y0 in(-.25,.10,.45)]
        for s in(-1,1): # straps go over the shoulder and down the front
            X=c.J['chest'][0]+s*.215*c.TL; v=np.concatenate([m.P for m in c.L if m.W is not None and len(m.P) and m.mat not in(HAIR,GLOW,EYE,TOOTH)and len(m.P)>200]+[c.B]); q=v[(np.abs(v[:,0]-X)<.03)&(v[:,1]<c.nekY+.12)&(v[:,1]>c.nekY-.35*c.TL)]; top=np.array([X,q[:,1].max()+.008,c.J['neck'][2]+.005]); fr=[c.surf(c.hipY+y*c.TL,X)+[0,0,.008] for y in(.86,.76,.66,.56,.48)]; fr=[f for f in fr if f[1]<top[1]-.02]; bk=c.surf(c.hipY+.82*c.TL,th=PI-s*.45); bk[2]-=.006; sdp=c.surf(c.hipY+.42*c.TL,th=s*1.35); c.piece(tube([p+[s*.10,.02,-.01],bk,top]+fr+[sdp],.012*min(k,1.1),6,oval=.4),HIDE,'#2a1c12',b)
    # ---------------------------------------------------------------- in the hand
    def hand(c,s,tool=False): # which way is up for something in this hand, once the arm is where this person keeps it
        J=c.J; g=1 if s=='L' else -1; H=HOLDS.get(c.spec.get('hold'),(None,None))[0 if g>0 else 1]; free=H is None; H=H or [[g*.20,-1,.10],[g*.02,-.95,.26],[-g*.10,-1,.18]]; Q=np.eye(3)
        for (a_,b_),t in zip((('ua','fa'),('fa','ha'),('ha','f1')),H): v=Q@nrm(J[b_+s]-J[a_+s]); t=nrm(np.array(t,float)); ax=np.cross(v,t); sn=np.linalg.norm(ax); Q=(K.rot(ax/sn,np.arctan2(sn,v@t)) if sn>1e-6 else np.eye(3))@Q
        u=Q.T@np.array([0,1.,0]); d=Q.T@np.array([0,0,1.]); gp=J['f1'+s]*.75+J['ha'+s]*.25
        if tool and free: u,d=d,-u
        return gp,d,u,np.cross(u,d)
    def staff(c,s='R',L=1.2,below=.55,mat=BARK,col='#46382a',r=.014,top=None,crook=0,k=1.,topcol=None):
        c.spec.setdefault('hold','staff' if s=='R' else 'staffL'); g,d,u,sd=c.hand(s); lo,hi=g-u*L*below,g+u*L*(1-below); n=8; path=[lo+(hi-lo)*t+sd*.012*np.sin(t*9)+d*.008*np.cos(t*7) for t in np.linspace(0,1,n)]; 
        if crook: path+= [hi+u*crook*.5*np.sin(a)*1.6+sd*crook*(1-np.cos(a)) for a in np.linspace(.3,3.6,9)]
        c.piece(tube(path,r*k,7),mat,col,'ha'+s).vary(.2,20); R=np.stack([sd,u,d],1); b='ha'+s
        A=lambda PF,m,cl:c.piece(at(PF,hi,R,k),m,topcol or cl,b)
        if top=='ring': A(at(torus(.09,.008,26,6,.5,2*PI-.5),[0,.09,0]),METAL,'#a8842f')
        if top=='bell': A(at(lathe([(.004,.05),(.022,.045),(.03,.015),(.05,-.03),(.047,-.032)],16),[.09,-.03,0]),METAL,'#7a5e2a'); A(tube([[0,-.01,0],[.05,.04,0],[.09,.02,0]],.005,5),METAL,'#3a2c1a')
        if top=='lamp': c.piece(tube([hi,hi+sd*.10+u*.03],.007,5),METAL,'#2c2622',b); c.lantern(hi+sd*.10-u*.10,1.*k,b)
        if top=='broom': c.strandsR(hi,R,.34*k,26,b)
        if top=='bird': A(at(ball(.035,10,8,(.8,.9,1.6)),[0,.04,0]),FEATHER,'#14120f'); A(at(ball(.02,8,6),[0,.075,.04]),FEATHER,'#14120f'); A(tube([[0,.075,.055],[0,.07,.085]],[.006,.001],5),TOOTH,'#3a3020')
        if top=='skull': c.critter(hi+u*.03,1.7*k,b)
        if top=='comb': A(at(box(.16,.03,.012),[0,.03,0]),TOOTH,'#b3a47e'); [A(at(box(.007,.09,.008),[-.07+i*.0155,.085,0]),TOOTH,'#b3a47e') for i in range(10)]
        if top=='hook': A(tube([[0,0,0],[0,.10,0],[.05,.15,0],[.10,.11,0],[.10,.06,0]],[.010,.010,.009,.007,.002],7),METAL,'#2c2622')
        if top=='rake': A(tube([[-.16,0,0],[.16,0,0]],.012,6),WOOD,'#5a4630'); [A(tube([[-.14+i*.056,0,0],[-.14+i*.056,-.01,.08]],[.006,.002],5),METAL,'#2c2622') for i in range(6)]
        if top=='pick': A(tube([[-.24,-.05,0],[-.1,.012,0],[.1,.012,0],[.24,-.05,0]],[.003,.016,.016,.003],7),METAL,'#2e2a27')
        if top=='shovel': A(at(plate(.16,.24,.008,lambda u,v:1-np.maximum(np.abs(u)**3,np.where(v>0,(np.abs(u)**2+v**2),0)),1.2,8,10),[0,.12,0]),METAL,'#3a3430')
        if top=='spoon': A(at(ball(.09,16,10,(.72,1.15,.28)),[0,.09,0]),WOOD,'#7a5c38')
        if top=='paddle': A(at(plate(.14,.42,.016,lambda u,v:1-(np.abs(u)**4+np.abs(v)**4),0,8,14),[0,.18,0]),WOOD,'#7a6242')
        if top=='rags': c.strandsR(hi-u*.05,R,.26*k,12,b,WOOL,'#5a2a20',down=True)
        if top=='mirror': A(at(torus(.08,.010,22,6),[0,.09,0]),WOOD,'#4a3018'); A(at(tube([[0,0,-.002],[0,0,.004]],.078,22),[0,.09,0]),METAL,'#c0c4c4')
        if top=='fork': [A(tube([[0,0,0],[x,.05,0],[x*1.1,.26,0]],[.009,.008,.002],6),METAL,'#2e2a27') for x in(-.06,0,.06)]
    def strandsR(c,p,R,L,n,b,mat=STRAW,col='#8a7040',down=False): 
        for i in range(n): a=c.r.random()*6.28; q=c.r.random()*.07; e=np.array([np.sin(a)*q*1.2,L*(.8+.3*c.r.random())*(-1 if down else 1),np.cos(a)*q]); c.piece(tube([p,p+R@(e*.5*[.9,1,.9]),p+R@e],[.006,.005,.002],4),mat,lin(col)*(.7+.6*c.r.random()),b)
        c.piece(at(torus(.02,.008,12,5),p,R@Rx(PI/2)),HIDE,'#2a1c12',b)
    def held(c,kind,s='L',k=1.,col=None): 
        if kind in('umbrella','pinwheel'): c.spec.setdefault('hold','staff' if s=='R' else 'staffL')
        g,d,u,sd=c.hand(s,kind not in('lantern','bucket','scale','tin','slate','umbrella','pinwheel','hoop','doll','book','bowl')); b='ha'+s; R=np.stack([sd,u,d],1); A=lambda PF,m,cl,o=(0,0,0),sharp=False:c.piece(at(at(PF,o),g,R,k),m,col or cl,b,sharp=sharp)
        if kind=='lantern': c.piece(tube([g,g-u*.08*k],.003,4),METAL,'#2c2622',b); c.lantern(g-u*.20*k,1.25*k,b,R=R)
        if kind=='bucket': c.piece(tube([g-u*.02,g-u*.14*k+sd*.11*k],.003,4),METAL,'#2c2622',b); c.piece(tube([g-u*.02,g-u*.14*k-sd*.11*k],.003,4),METAL,'#2c2622',b); c.piece(at(lathe([(.001,-.24),(.09,-.24),(.12,0),(.113,0),(.085,-.22)],18),g-u*.14*k,R,k),METAL if col is None else WOOD,col or '#5a5850',b)
        if kind=='bell': A(lathe([(.012,.10),(.014,.02),(.03,.0),(.045,-.05),(.07,-.10),(.066,-.10)],18),METAL,'#7a5e2a',(0,-.03,0))
        if kind=='book': A(box(.15,.21,.045),HIDE,'#1e1412',(0,.03,.03),True); A(box(.14,.20,.034),PAPER,'#b8a880',(.008,.03,.03))
        if kind=='bowl': A(lathe([(.001,-.05),(.05,-.045),(.09,0),(.085,0),(.05,-.035)],18),WOOD,'#6a4e30',(0,.03,.07)); A(lathe([(.001,0),(.08,0)],18),GLOW,'#1c4a34',(0,.022,.07))
        if kind=='doll': c.doll(g-u*.02,1.7*k,b,col or '#6a2a22')
        if kind=='hornT': A(tube([[0,0,-.02],[0,.02,.12],[0,.06,.26],[0,.12,.36]],[.008,.018,.036,.062],14,cap=False),TOOTH,'#5a4a34')
        if kind=='spoon': A(tube([[0,-.10,0],[0,.24,0]],.009,6),WOOD,'#7a5c38'); A(ball(.045,12,8,(.8,1.2,.3)),WOOD,'#7a5c38',(0,.28,0))
        if kind=='hoop': A(torus(.24,.008,34,5),WOOD,'#6a4e30',(0,-.24,0))
        if kind=='slate': A(box(.24,.17,.010),METAL,'#1a1c1e',(0,.02,.04),True); [A(box(.006,.06,.003),PAPER,'#c8c4b8',(-.07+i*.03,.03,.047)) for i in range(5)]
        if kind=='sickle': A(tube([[0,-.07,0],[0,.06,0]],.012,7),WOOD,'#5a4026'); A(tube([[0,.06,0]]+[[.12-.12*np.cos(a),.06+.14*np.sin(a),0] for a in np.linspace(.3,2.7,9)],[.008]+[.010]*7+[.006,.001],6,oval=.25),METAL,'#4a4846')
        if kind=='mallet': A(tube([[0,-.18,0],[0,.22,0]],.012,7),WOOD,'#6a4e30'); A(tube([[-.09,.24,0],[.09,.24,0]],.055,12),WOOD,'#5a4026')
        if kind=='branch': 
            for i in range(9): v=nrm(np.array([c.r.normal()*.5,1,c.r.normal()*.4])); A(tube([[0,-.05,0],v*.18,v*.42+c.r.normal(size=3)*.03],[.007,.005,.0015],4),BARK,'#3e3328'); A(ball(.03,6,5,(1,.6,1)),MOSS,'#2f3c1c',v*.36)
        if kind=='rattle': A(tube([[0,-.10,0],[0,.10,0]],.008,6),BARK,'#4a3a28'); A(ball(.055,12,9),HIDE,'#7a5a34',(0,.15,0))
        if kind=='pinwheel': A(tube([[0,-.10,0],[0,.24,0]],.006,5),WOOD,'#7a5c38'); [A(at(plate(.05,.12,.003),np.array([np.sin(a),np.cos(a),0])*.07+[0,.26,.01],Rz(-a)@Ry(.5)),PAPER,['#8a2f22','#c8b890'][i%2]) for i,a in enumerate(np.arange(6)/6*2*PI)]
        if kind=='umbrella': A(tube([[0,-.25,0],[0,.75,0]],.007,6),WOOD,'#2a1c12'); [A(tube([[0,.75,0]]+[[np.sin(a)*q,.75-.32*(q/.42)**2,np.cos(a)*q] for q in(.14,.28,.42)],.003,4),METAL,'#2c2622') for a in np.arange(8)/8*2*PI]; A(at(lathe([(.001,0),(.14,-.036),(.28,-.142),(.42,-.32)],24,.3,4.2),[0,.755,0]),WOOL,'#181619')
        if kind=='scale': A(tube([[-.16,.1,0],[.16,.1,0]],.005,5),METAL,'#8a6a2a'); [ (A(tube([[x,.1,0],[x,-.04,0]],.0015,3),METAL,'#8a6a2a'),A(lathe([(.001,-.015),(.05,0),(.048,0)],14),METAL,'#8a6a2a',(x,-.04,0))) for x in(-.15,.15)]
        if kind=='tin': A(tube([[0,-.06,0],[0,.08,0]],.045,14),METAL,'#8a4a2a',(0,0,.04))
        if kind=='net': A(torus(.13,.006,22,5),WOOD,'#6a4e30',(0,.20,0)); A(tube([[0,-.2,0],[0,.08,0]],.009,6),WOOD,'#6a4e30'); A(lathe([(.13,0),(.12,-.1),(.06,-.24),(.001,-.28)],16),STRAW,'#7a7258',(0,.20,0)) 
    def cradled(c,kind,y=.42,k=1.,col=None): # held against the front of the body with both arms
        p=c.chest(y,0,.02,.07); b={'chest':.45,'spine':.55}; A=lambda PF,m,cl,o=(0,0,0),R=None,sharp=False:c.piece(at(at(PF,o,R),p,None,k),m,col or cl,b,sharp=sharp)
        if kind=='bundle': A(tube([[-.17,-.02,.05],[-.06,0,.08],[.06,.01,.08],[.17,.05,.06]],[.055,.08,.085,.06],14),WOOL,'#8a8270'); A(ball(.055,12,10),WOOL,'#9a917c',(.19,.07,.07))
        if kind=='book': A(box(.24,.32,.07),HIDE,'#1a100e',(0,0,.04),Rz(.15),True); A(torus(.05,.005,20,5,.5,2*PI-.5),METAL,'#a8842f',(0,.02,.078),Rz(.15))
        if kind=='clock': A(box(.22,.28,.10),WOOD,'#4a2c18',(0,0,.06),None,True); A(tube([[0,0,0],[0,0,.008]],.08,22),PAPER,'#cdbf9a',(0,.02,.11)); A(box(.006,.055,.004),METAL,'#0c0a08',(0,.045,.121)); A(box(.04,.006,.004),METAL,'#0c0a08',(.018,.02,.121))
        if kind=='log': A(tube([[-.28,0,.07],[.28,.03,.07]],.075,12),BARK,'#4a3c2e')
        if kind=='pumpkin': A(ball(.13,16,10,(1,.8,1)),HIDE,'#7a4418',(0,0,.12))
        if kind=='bird': A(ball(.08,14,10,(.9,.9,1.4)),FEATHER,'#6a3a20',(0,0,.08)); A(ball(.035,10,8),FEATHER,'#7a4a28',(.07,.09,.10)); A(ball(.012,6,5,(.4,1,1)),HIDE,'#8a1c12',(.075,.13,.105)); A(tube([[.09,.09,.125],[.105,.085,.15]],[.007,.001],5),TOOTH,'#9a7a30')
        if kind=='jar': A(lathe([(.001,-.11),(.075,-.11),(.08,.05),(.06,.08),(.062,.11),(.001,.11)],18),EYE,'#1c3428',(0,0,.09)); A(ball(.05,10,8),GLOW,'#2c7a55',(0,-.03,.09))
        if kind=='drum': A(tube([[0,0,.02],[0,0,.16]],.17,24),WOOD,'#5a3c22'); A(tube([[0,0,.16],[0,0,.165]],.172,24),HIDE,'#a89470'); A(torus(.17,.008,28,5),STRAW,'#8a7446',(0,0,.155))
        if kind=='photo': A(box(.30,.24,.02),WOOD,'#3a2414',(0,0,.03),None,True); A(box(.25,.19,.006),PAPER,'#a89c84',(0,0,.043)); [A(ball(.016,8,6,(1,1.2,.2)),PAPER,'#3a342c',(-.09+i%5*.045,-.02+(i//5)*.05,.047)) for i in range(10)]
        if kind=='skull': c.critter(p+[0,0,.07],3.2*k,b); 
        if kind=='kettle': A(lathe([(.001,-.12),(.10,-.11),(.13,0),(.10,.08),(.03,.10),(.001,.11)],18),METAL,'#24211f',(0,0,.13)); A(tube([[.11,.0,.13],[.18,.05,.13],[.21,.10,.13]],[.022,.016,.012],8),METAL,'#24211f')
        if kind=='lamb': A(ball(.11,14,10,(1.5,.9,.9)),PELT,'#b0a890',(0,0,.09)); A(ball(.05,10,8,(.8,.9,1.2)),PELT,'#8a806a',(.17,.06,.10)); [A(tube([[x,-.06,.10],[x+.02,-.17,.09]],[.018,.012],6),PELT,'#7a705c') for x in(-.10,-.05,.07,.12)]
    # ---------------------------------------------------------------- big things made of many small ones
    def fringe(c,m,L=.10,n=70,w=.006,mat=None,col=None,step=1): # threads off the lower edge of a piece
        F=m.F; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); s={}; 
        for a,b in e: s[(min(a,b),max(a,b))]=s.get((min(a,b),max(a,b)),0)+1
        E=np.array([k for k,v in s.items() if v==1]); 
        if not len(E): return
        mid=m.P[E].mean(1); E=E[mid[:,1]<np.percentile(mid[:,1],60)]; i=c.r.choice(len(E),min(n,len(E)),replace=False); P=[];G=[];W=[];k=0
        for a,b in E[i]: p=(m.P[a]+m.P[b])/2; l=L*(.6+.7*c.r.random()); T,H=tube([p+[0,.01,0],p+[c.r.normal()*.01,-l*.5,c.r.normal()*.01],p+[c.r.normal()*.015,-l,c.r.normal()*.015]],[w,w*.8,w*.3],3,cap=False); P.append(T);G.append(H+k);k+=len(T);W.append(np.repeat(m.W[a:a+1],len(T),0))
        c.add(M(np.concatenate(P),np.concatenate(G),mat if mat is not None else m.mat,col if col is not None else m.C[0],np.concatenate(W)))
    def stud(c,m,kind,n,k=1.,zmin=None,ymin=-9,ymax=9): # sew things all over a piece of clothing
        N=vnorm(m.P,m.F); q=np.where((m.P[:,1]>ymin)&(m.P[:,1]<ymax)&((m.P[:,2]>zmin) if zmin is not None else True))[0]
        if not len(q): return
        pick=[];tr=c.r.permutation(q); d=.35*np.sqrt(max(1,len(q))/n)*.03
        for i in tr:
            if all(np.linalg.norm(m.P[i]-m.P[j])>.035*k for j in pick): pick.append(i)
            if len(pick)>=n: break
        for j,i in enumerate(pick):
            nn=N[i]; o=np.array([m.P[i][0]-c.J['chest'][0],0,m.P[i][2]-c.J['chest'][2]]); nn=nn if nn@o>=0 else -nn; R=frame([0,1,0],nn); p=m.P[i]+nn*.006; w=m.W[i:i+1]
            def A(PF,mt,cl): P,F=at(PF,p,R,k); c.add(M(P,F,mt,cl,np.repeat(w,len(P),0)))
            if kind=='buttons': A(tube([[0,0,0],[0,0,.004]],.010+.006*c.r.random(),10),TOOTH,['#7a2018','#b8a888','#1c2c44','#2a5a3c','#c49a3a','#d8d0c0','#141210'][j%7])
            if kind=='spoons': a=c.r.normal()*.5; A(at(tube([[0,.05,0],[0,-.03,.003]],.003,4),(0,0,0),Rz(a)),METAL,'#8a8578'); A(at(at(ball(.017,9,6,(.75,1.15,.3)),(0,-.045,.004)),(0,0,0),Rz(a)),METAL,'#9a958a')
            if kind=='lids': A(tube([[0,0,0],[0,0,.003]],.030+.012*c.r.random(),14),METAL,['#8a8578','#7a5e2a','#5a6a70'][j%3])
            if kind=='bark': A(at(box(.05+.03*c.r.random(),.11+.06*c.r.random(),.008),(0,0,.004),Rx(-.15)@Rz(c.r.normal()*.12)),BARK,lin('#5a4a38')*(.6+.7*c.r.random()))
            if kind=='feathers': A(at(ball(.022,6,5,(.75,2.3,.12)),(0,-.02,.006),Rx(-.2)),FEATHER,lin(['#1c1a18','#3a2a1c','#5a4a38'][j%3]))
            if kind=='moss': A(at(ball(.035,7,5,(1,.8,.35)),(0,0,.004)),MOSS,lin('#3a4420')*(.6+.8*c.r.random()))
            if kind=='bones': a=c.r.normal()*.25; A(at(tube([[-.045,0,0],[0,0,.002],[.045,0,0]],[.007,.004,.007],5),(0,0,.004),Rz(a)),TOOTH,'#b3a47e')
            if kind=='patch': A(at(plate(.07+.05*c.r.random(),.07+.05*c.r.random(),.003,None,1.5,3,3),(0,0,.003),Rz(c.r.normal()*.2)),WOOL,['#5a2a20','#24384a','#6a5a2c','#3a4a34','#6a6454','#40304a'][j%6])
            if kind=='shells': A(tube([[0,.02,.004],[0,-.02,.004]],.008,7),METAL,['#7a2a1a','#8a6a24'][j%2])
            if kind=='leaves': A(at(ball(.026,6,5,(.7,1.4,.12)),(0,-.01,.006),Rz(c.r.normal()*.5)@Rx(-.3)),MOSS,['#3a4a1c','#5a5420','#6a3e18'][j%3])
            if kind=='tags': A(tube([[0,0,0],[0,0,.003]],.018,12),METAL,'#94742c')
            if kind=='straw': 
                for t in range(3): A(at(tube([[0,.04,.004],[0,-.06,.008]],[.006,.002],4),(.012*(t-1),0,0),Rz(c.r.normal()*.2)),STRAW,lin('#8a7040')*(.6+.7*c.r.random()))
    def boots(c,mat=HIDE,col='#2a1d14',top=.62,ease=.012,rag=.004): 
        q=np.where(c.WB[:,[BI[k+s] for s in 'LR' for k in('sh','ft','to')]].sum(1)>.5)[0]; f=np.where((c.blt>top)|(c.WB[:,[BI[k+s] for s in 'LR' for k in('ft','to')]].sum(1)>.5),1.,-1.); f=np.where(c.WB[:,[BI[k+s] for s in 'LR' for k in('sh','ft','to')]].sum(1)>.4,f*np.abs(c.blt-top+.02)*.4,-1); f=np.where(c.WB[:,[BI[k+s] for s in 'LR' for k in('ft','to')]].sum(1)>.5,.1,f)
        P=c.B+c.N*ease; toe=c.WB[:,[BI['toL'],BI['toR']]].sum(1); 
        for _ in range(5): # close the toes into one shape
            T=tri(c.BF); Q=np.zeros_like(P);n=np.zeros(len(P)); 
            for i,j in((0,1),(1,2),(2,0)): np.add.at(Q,T[:,i],P[T[:,j]]);np.add.at(Q,T[:,j],P[T[:,i]]);np.add.at(n,T[:,i],1);np.add.at(n,T[:,j],1)
            P=np.where((toe>.25)[:,None],Q/np.maximum(n,1)[:,None],P)
        P=P+c.N*np.where(toe>.25,.010,0)[:,None]; P[:,1]=np.maximum(P[:,1],-.004); P2,F2,(W2,)=clip(P,tri(c.BF),[c.WB],f); c.add(M(P2,F2,mat,col,W2)); c.cov|=f>.004
    def footrags(c,mat,col): c.boots(mat,col,.7,.010)
