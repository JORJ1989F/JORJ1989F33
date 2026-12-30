// The hundred. Everybody on the hill has a body file of their own in mdl/kin: nobody shares one. A file is fetched the first time that person is
// about to be seen, so none of this is part of starting the game. NN.kin is the whole person, NN.far is the same person for when they are a long way off.
// Produced by Jack Orville Rose Jr
import * as THREE from 'three';
import { patch } from './gfx.js';
import { V } from './util.js';
import { CAST, SHIFTS } from './cast.js';
export { CAST, SHIFTS };
const pad = i => String(i).padStart(3, '0'), got = new Map();
async function unpack(url) {
  const r = await fetch(url); if (!r.ok) throw new Error('Couldn’t load ' + url); const b = await new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), dv = new DataView(b), hl = dv.getUint32(0, true), m = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, hl))), u = new Uint8Array(b, 4 + hl); let o = 0; const n = m.nv, ni = m.ni;
  const two = k => { const a = u.subarray(o, o + k), c = u.subarray(o + k, o + k * 2); o += k * 2; const r = new Uint16Array(k); for (let i = 0; i < k; i++) r[i] = a[i] | c[i] << 8; return r; }, one = k => { const a = u.subarray(o, o + k); o += k; return a; }, un = v => v >> 1 ^ -(v & 1);
  const p = two(n * 3), x = two(ni), nr = new Int8Array(one(n * 3)), c = one(n * 4), mt = one(n * 2), j = one(n * 4), w = one(n * 4), P = new Float32Array(n * 3), N = new Int8Array(n * 4), C = new Uint8Array(n * 4), K = new Uint8Array(n * 4), J = new Uint8Array(n * 4), W = new Uint8Array(n * 4), I = new Uint16Array(ni);
  for (let k = 0; k < 3; k++) { let q = 0; for (let i = 0; i < n; i++) { q += un(p[k * n + i]); P[i * 3 + k] = m.lo[k] + q / 16383 * m.size; N[i * 4 + k] = nr[k * n + i] * 2; } } for (let k = 0; k < 4; k++) { let q = 0; for (let i = 0; i < n; i++) { q = q + c[k * n + i] & 255; C[i * 4 + k] = q; J[i * 4 + k] = j[k * n + i]; W[i * 4 + k] = w[k * n + i]; } } for (let k = 0; k < 2; k++) for (let i = 0; i < n; i++) K[i * 4 + k] = mt[k * n + i]; { let q = 0; for (let i = 0; i < ni; i++) { q += un(x[i]); I[i] = q; } }
  const g = new THREE.BufferGeometry(), A = (k, a, s, z) => g.setAttribute(k, new THREE.BufferAttribute(a, s, z)); A('position', P, 3); A('normal', N, 4, true); A('aC', C, 4, true); A('aK', K, 4); A('skinIndex', J, 4); A('skinWeight', W, 4, true); g.setIndex(new THREE.BufferAttribute(I, 1));
  const J3 = {}; for (const k in m.J) J3[k] = m.J[k]; g.userData = { ...m, joints: J3 }; return g;
}
export function kin(id, far) { const k = pad(id) + (far ? '.far' : '.kin'); let q = got.get(k); if (!q) { q = { g: null }; q.p = unpack('mdl/kin/' + k).then(g => q.g = g).catch(e => { got.delete(k); q.bad = e; return null; }); got.set(k, q); } return q; }
export const peek = (id, far) => got.get(pad(id) + (far ? '.far' : '.kin'))?.g;
export function forgetKin(id) { const k = pad(id) + '.kin', q = got.get(k); if (q?.g) { q.g.dispose(); got.delete(k); } }
// ------------------------------------------------------------------ one program for all of them. What a thing is made of comes with each point.
// 0 skin 1 eye 2 tooth and bone 3 hair 4 wool 5 hide 6 knit 7 bark 8 metal 9 wood 10 straw 11 paper 12 glow 13 pelt 14 feather 15 moss
const FP = `varying vec4 vC;varying vec2 vK;varying vec3 vR;uniform vec4 uHd,uHe,uMk;uniform vec3 uInk;uniform float uShine,uFade,uDirt,uHt;float gH,gR_,gEy,gMe;
float n3(vec3 p,float s){return texture2D(uNoise,p.xy*s+p.z*s*.7).r*.5+texture2D(uNoise,p.zy*s*1.07+p.x*s*.6+.37).g*.5;}
vec2 sm(vec2 u){float l=log2(max(length(dFdx(u)),length(dFdy(u)))*512.+1e-6);if(l>4.)return textureLod(uNoise,u,l).rg; // the noise with its small grain left out and the rest rounded off, so that a fold is a fold and not a streak
u=u*32.-.5;vec2 i=floor(u),f=u-i,f2=f*f,f3=f2*f,a=(1.-3.*f+3.*f2-f3)/6.,b=(4.-6.*f2+3.*f3)/6.,c=(1.+3.*f+3.*f2-3.*f3)/6.,d=f3/6.,p=a+b,q=c+d,g=(i-.5+b/p)/32.,h=(i+1.5+d/q)/32.;
return p.y*(p.x*textureLod(uNoise,g,4.).rg+q.x*textureLod(uNoise,vec2(h.x,g.y),4.).rg)+q.y*(p.x*textureLod(uNoise,vec2(g.x,h.y),4.).rg+q.x*textureLod(uNoise,h,4.).rg);}
float ln(float x,float w){return 1.-smoothstep(w*.7,w,abs(x));}
vec3 bumpN(vec3 N,float h){vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition),a=cross(dy,N),b=cross(N,dx);float d=dot(dx,a);vec3 g=sign(d)*(dFdx(h)*a+dFdy(h)*b);return normalize(abs(d)*N-g);}
float mark(vec3 r,float b,float c){ // what is painted on them. x and y are measured in half heads from between the eyes
vec2 q=vec2(r.x-uHd.x,r.y-uHd.y)/uHd.w;float w=(b-.5)*.10+(c-.5)*.06,m=0.,s=uMk.z,front=smoothstep(uHe.z-.6*uHd.w,uHe.z-.1*uHd.w,r.z);int t=int(uMk.x+.5);float neck=step(uHe.x-.02,r.y);
if(t==1){vec2 e=q-vec2(0.,.62);float d=length(e);m=ln(d-.24,.055+w*.3)*(1.-step(-.2,e.y)*0.)*smoothstep(-.05,.05,abs(e.x)-.06+max(0.,e.y)*9.);m=max(m,ln(length(e),.05));}
else if(t==2){float k=floor((q.x+.62)/.17),x=fract((q.x+.62)/.17)-.5;m=ln(x+w*.6,.17)*step(abs(q.y+.42+w),.23+.05*sin(k*3.+s))*step(.30,abs(q.x))*step(abs(q.x),.95);}
else if(t==3)m=smoothstep(-.30+w*1.6+.06*sin(q.x*7.+s),-.42+w*1.6+.06*sin(q.x*7.+s),q.y)*neck;
else if(t==4)m=ln(q.y-.01+w,.27+.05*sin(q.x*3.+s));
else if(t==5)m=.92*smoothstep(.30,.42,b*.6+c*.4+.12);
else if(t==6)m=step(w*.7+.03*sin(q.y*9.),q.x*(mod(s,2.)>1.?1.:-1.));
else if(t==7){vec2 e=q-vec2(.18*sin(s),-.15);e=mat2(cos(.3*sin(s)),-sin(.3*sin(s)),sin(.3*sin(s)),cos(.3*sin(s)))*e;m=1.-smoothstep(.9,1.05,length(e/vec2(.42,.40))+w);for(int i=0;i<4;i++){float fi=float(i);vec2 f=e-vec2(-.42+fi*.27,.62+.12*sin(fi*1.4+.4));m=max(m,1.-smoothstep(.85,1.05,length(f/vec2(.10,.42))+w));}vec2 h=e-vec2(-.66,.06);h=mat2(.8,-.6,.6,.8)*h;m=max(m,1.-smoothstep(.85,1.05,length(h/vec2(.10,.30))+w));}
else if(t==8){vec2 g=vec2(q.x/.24,(q.y-.30)/.20);vec2 f=fract(g)-.5;m=(1.-smoothstep(.22,.32,length(f*vec2(1.2,1.))+w))*step(abs(q.y-.30),.40)*step(.35,length(q-vec2(.42*sign(q.x),0.)));}
else if(t==9)m=ln(q.x+w*.6,.085)*step(-1.6,q.y);
else if(t==10){float x=abs(q.x)-.43;m=ln(x+w*.5+.02*sin(q.y*11.),.075*(1.-.4*smoothstep(-.2,-1.2,q.y)))*step(q.y,-.10)*step(-1.05,q.y+.25*c);m=max(m,1.-smoothstep(.8,1.05,length(vec2(x,q.y+.02)/vec2(.27,.17))+w));}
else if(t==11){vec2 e=q-vec2(.52*sign(sin(s)),-.42);float d=length(e),a=atan(e.y,e.x);m=ln(fract(d/.115-a/6.2832)-.5,.20)*step(d,.36);}
else if(t==12){float x=abs(q.x);m=max(ln(x-.16+w*.4,.05),ln(fract(q.y/.21)-.5,.15)*step(x,.17));m*=step(q.y,-1.0)+step(.30,q.y);}
else if(t==13){m=max(ln(q.y-.72+w*.5,.05),max(ln(q.y-.56+w*.5,.05),ln(q.y-.40+w*.5,.05)));}
else if(t==14){float a=atan(q.x,q.y+.02);m=ln(fract(a/6.2832*14.)-.5,.12)*smoothstep(.55,.65,length(q))*step(length(q),1.35);}
else if(t==15){m=ln(abs(q.x)+q.y*.9+.05+w*.4,.10)+ln(abs(q.x)+q.y*.9-.35+w*.4,.08);}
else if(t==16){float x=q.x+.03*sin(q.y*8.);m=ln(q.y+.62+w*.3,.05)*step(abs(x),.62);for(int i=0;i<7;i++)m=max(m,ln(x-(float(i)-3.)*.17,.035)*step(abs(q.y+.62),.13));}
return clamp(m,0.,1.)*front*uMk.y;}`;
const FC = `{if(uFade>.01){float q=fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00584))));if(q<uFade)discard;}int M=int(vK.x+.5);float sd=vK.y,a=n3(vR+sd*.013,1.1),b=n3(vR+sd*.013,4.3),c=n3(vR,15.);vec3 k=vC.rgb*vC.rgb;gH=0.;gR_=.8;gEy=0.;gMe=0.;float fw=1.-smoothstep(.0004,.0014,length(fwidth(vR)));
if(M==0){float v=1.-abs(a-.5)*10.,hands=sd<150.?sd/100.:0.;k*=.80+.40*b;k=mix(k,k*vec3(1.14,.84,.78),smoothstep(.45,.70,b)*.35);k=mix(k,k*vec3(.74,.86,.94),clamp(v,0.,1.)*.28);float p=n3(vR,41.),w=texture2D(uNoise,vec2(vR.x*1.3+vR.z*1.3,vR.y*5.)).g;gH=(c-.5)*.0016+(b-.5)*.0032-smoothstep(.50,.25,w)*.0008;k*=.95+.10*p;k*=1.-.10*smoothstep(.45,.25,w);float d=smoothstep(.52,.82,a*.55+c*.35+.10+.22*uDirt+.15*hands);k=mix(k,vec3(.040,.028,.018),d*.75*uDirt);gR_=mix(.52,.88,d);
float m=0.;if(uMk.x>.5&&sd>150.)m=mark(vR,b,c);if(uMk.w>.5)m=max(m,hands*smoothstep(.30,.44,b*.7+c*.3+hands*.18-.06));m*=.80+.35*c;m=clamp(m,0.,1.);k=mix(k,uInk*(.70+.6*c),m*.93);gR_=mix(gR_,.95,m);}
else if(M==1){gR_=.05;gEy=1.;}
else if(M==2){k*=.55+.75*b;k=mix(k,k*vec3(.45,.34,.22),smoothstep(.55,.35,c)*.6);gR_=.5;gH=(c-.5)*.003;}
else if(M==3){float s=texture2D(uNoise,vec2(vR.x*3.1+vR.z*2.7+sd*.07,vR.y*.55)).r;k*=.45+1.15*s;gR_=.62;gH=s*.004;}
else if(M==4){float w=sin((vR.x+vR.z)*1300.)*sin(vR.y*1300.),an=-abs(vR.x)*1.9+vR.z*1.3+sd*.03,fo=sm(vec2(an,vR.y*.36)).r,f2=sm(vec2(an*1.6,vR.y*.8+.3)).g;k*=(.62+.40*fo+.22*b)*(1.+.25*w*fw);k=mix(k,k*vec3(.52,.46,.38),smoothstep(.50,.80,a*.7+c*.2+(1.-smoothstep(.0,.42,vR.y/uHt))*.34)*.75);k=mix(k,k*1.35+.006,smoothstep(.70,.82,c)*.3);gR_=.97;gH=(fo-.5)*.034+(f2-.5)*.012+(c-.5)*.002+w*.0002*fw;}
else if(M==5){float s=n3(vR,9.);{float an=-abs(vR.x)*1.7+vR.z*1.4+sd*.03,fo=sm(vec2(an,vR.y*.4)).r;k*=.75+.5*fo;gH=(fo-.5)*.030;}k*=.45+.70*b+.35*s;k=mix(k,k*1.6+.01,smoothstep(.62,.80,s)*.5);k=mix(k,k*.35,smoothstep(.55,.80,a)*.6);gR_=.70;gH+=(s-.5)*.003+(c-.5)*.002;}
else if(M==6){float x=(vR.x+vR.z)*62.,y=vR.y*62.;float l=abs(fract(x)-.5)*2.,e=abs(fract(y+l*.6)-.5)*2.;float f2=1.-smoothstep(.002,.006,length(fwidth(vR)));k*=(.50+.6*b+.2*a)*(1.-.45*f2*(1.-l*e));gR_=.98;gH=l*e*.0022*f2+(b-.5)*.010;}
else if(M==7){float s=texture2D(uNoise,vec2((vR.x+vR.z)*2.4+sd*.1,vR.y*.42)).r,t=texture2D(uNoise,vec2((vR.x+vR.z)*6.,vR.y*1.3)).g;k*=.30+1.0*s*.9+.5*t;k=mix(k,vec3(.16,.18,.10),smoothstep(.62,.78,a*.6+c*.4)*.5);gR_=.96;gH=s*.018+t*.008;}
else if(M==8){k*=.45+.9*b;float ru=smoothstep(.40,.66,a*.55+c*.45);k=mix(k,vec3(.115,.045,.018)*(.6+.8*c),ru*.75);gMe=.75*(1.-ru);gR_=mix(.34,.9,ru);gH=(c-.5)*.003;}
else if(M==9){float s=texture2D(uNoise,vec2((vR.x+vR.z)*4.6+sd*.1,vR.y*.35)).r;k*=.45+.95*s*.8+.3*b;gR_=.88;gH=s*.004;}
else if(M==10){float s=sin(vR.x*640.+vR.z*480.+c*9.)*sin(vR.y*420.);k*=(.45+.8*b)*(1.+.4*s*fw);gR_=.92;gH=s*.0006*fw+(c-.5)*.006;}
else if(M==11){k*=.70+.45*b;k=mix(k,k*vec3(.55,.42,.28),smoothstep(.55,.75,a)*.6);gR_=.95;gH=(b-.5)*.006;}
else if(M==12){k*=.8+.4*b;gR_=.5;}
else if(M==13){float s=texture2D(uNoise,vec2((vR.x-vR.z)*5.+sd*.1,vR.y*1.5)).r,t=texture2D(uNoise,vec2((vR.x+vR.z)*13.,vR.y*4.)).g;k*=.22+1.15*s*t*2.2;gR_=.95;gH=(s+t)*.007;}
else if(M==14){float s=sin((vR.x+vR.z)*300.+vR.y*520.);k*=(.55+.6*b)*(1.+.3*s*fw);gR_=.6;gH=s*.0005*fw;}
else{k*=.35+1.2*b*c*2.;gR_=.98;gH=(c+b)*.012;}
aoF=vC.a;diffuseColor.rgb=k;}`;
export function kinMat() {
  const v4 = () => ({ value: new THREE.Vector4() }), u = { uHd: v4(), uHe: v4(), uMk: v4(), uInk: { value: new THREE.Color() }, uShine: { value: 0 }, uFade: { value: 0 }, uDirt: { value: .5 }, uTone: { value: new THREE.Color(1, 1, 1) }, uCl: { value: new THREE.Color() }, uCoat: { value: 0 }, uHt: { value: 2.4 } };
  const m = patch(new THREE.MeshStandardMaterial({ roughness: .8, side: THREE.DoubleSide, shadowSide: THREE.FrontSide }), { key: 'kin', snow: .25, canopy: 1, uniforms: u, vpars: 'attribute vec4 aC,aK;varying vec4 vC;varying vec2 vK;varying vec3 vR;', vmain: 'vC=aC;vK=aK.xy;vR=position;', fpars: FP, fcolor: FC, fnormal: 'normal=bumpN(normal,gH);roughnessFactor=gR_;metalnessFactor=gMe;',
    flight: 'if(int(vK.x+.5)==0){vec3 V_=normalize(vViewPosition);float f_=pow(1.-clamp(dot(normal,V_),0.,1.),2.5);reflectedLight.directDiffuse+=uSunCol*cloudF*diffuseColor.rgb*vec3(.16,.045,.026)*(.2+f_)*aoF;reflectedLight.directSpecular*=.5+.8*n3(vR,22.);}reflectedLight.directDiffuse*=mix(.55,1.,vC.a);if(gEy>.5){float f=pow(clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.);reflectedLight.directDiffuse+=vec3(1.,.86,.52)*uShine*f;}if(int(vK.x+.5)==12)reflectedLight.directDiffuse+=diffuseColor.rgb*.55;' });
  m.userData.u = u; return m;
}
export function kinDress(m, g, who) { const u = m.userData.u, h = g.userData; u.uHd.value.set(h.E[0], h.E[1], h.E[2], h.hw); u.uHe.value.set(h.chin, h.top, h.brow, 0); u.uHt.value = h.H; const p = who.mk || [0, 0, 0, 0]; u.uMk.value.set(p[0], p[1], p[2], p[3]); u.uInk.value.setRGB(...(who.ink || [.5, .48, .42])); u.uDirt.value = who.dirt ?? .5; }
