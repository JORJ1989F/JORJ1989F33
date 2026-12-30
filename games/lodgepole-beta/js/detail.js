// The small things that make a surface look used: worn edges, rain streaks, dust, mud splashed up from the ground, moss, rust and weave.
// Everything is worked out from where a point is on its own object, so it stays put when the object moves.
// Produced by Jack Orville Rose Jr
import * as THREE from 'three';
import { Q } from './quality.js';

// ------------------------------------------------------------------ boards and boxes with real edges
// Same corners and faces as a plain box, but the edges are planed off and long pieces bow a little. a: longest side, n: pieces along it.
export function cbox(w, h, d, o = {}) {
  const m = Math.min(w, h, d); if (!Q.bevel || m < .010) return new THREE.BoxGeometry(w, h, d);
  const S = [w, h, d], a = o.ax ?? (w >= h && w >= d ? 0 : h >= d ? 1 : 2), b = (a + 1) % 3, c = (a + 2) % 3, L = S[a], n = L > 1.1 && m > .012 ? Math.min(5, Math.ceil(L / .7)) : 1, bv = Math.min(o.bv ?? .011, m * .24), hb = S[b] / 2, hc = S[c] / 2;
  const P = [], N = [], I = [], s0 = Math.abs(Math.sin((w * 91.7 + h * 57.3 + d * 13.1 + (o.seed || 0)) * 43.7)) * 9, bow = n > 1 ? Math.min(.007, L * .0022) * (o.bow ?? 1) : 0;
  const put = (u, v, q, nb, nc, na) => { const p = [0, 0, 0], k = [0, 0, 0], t = u / L; p[a] = u; p[b] = v + bow * Math.sin(t * 5.1 + s0) * (1 - 4 * t * t); p[c] = q + bow * Math.cos(t * 4.3 + s0 * 2) * (1 - 4 * t * t); k[a] = na; k[b] = nb; k[c] = nc; P.push(...p); N.push(...k); return P.length / 3 - 1; };
  // around the piece: four sides, two points each, pulled in from the corners
  const side = [[hb, -hc + bv, hb, hc - bv, 1, 0], [hb - bv, hc, -hb + bv, hc, 0, 1], [-hb, hc - bv, -hb, -hc + bv, -1, 0], [-hb + bv, -hc, hb - bv, -hc, 0, -1]], rows = [];
  for (let i = 0; i <= n; i++) { const u = (-.5 + i / n) * (L - 2 * bv), r = []; for (const [y0, z0, y1, z1, nb, nc] of side) r.push(put(u, y0, z0, nb, nc, 0), put(u, y1, z1, nb, nc, 0)); rows.push(r); }
  const quad = (p, q, r, s) => I.push(p, q, r, p, r, s);
  for (let i = 0; i < n; i++) for (let k = 0; k < 8; k++) quad(rows[i][k], rows[i][(k + 1) % 8], rows[i + 1][(k + 1) % 8], rows[i + 1][k]);
  for (const e of [0, 1]) { const R = rows[e ? n : 0], u = (e ? .5 : -.5) * L, q = [[hb - bv, -hc + bv], [hb - bv, hc - bv], [-hb + bv, hc - bv], [-hb + bv, -hc + bv]].map(([y, z]) => put(u, y, z, 0, 0, e ? 1 : -1)); if (e) quad(q[0], q[1], q[2], q[3]); else quad(q[3], q[2], q[1], q[0]);
    for (let k = 0; k < 4; k++) { const s = R[k * 2], t = R[k * 2 + 1], x = q[k], y = q[(k + 1) % 4], nx = R[(k * 2 + 2) % 8]; if (e) { quad(s, t, y, x); I.push(t, nx, y); } else { quad(x, y, t, s); I.push(y, nx, t); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(I); return g;
}

// ------------------------------------------------------------------ the shader pieces
// kinds: wood, car (painted sheet metal and window glass, left outside), paint (paint, tin, bone and everything else with a plain color), metal, cloth, stone
export const wearPars = `varying vec3 vOP,vON;uniform highp sampler2D uHgt;
float hgW(vec2 p){vec2 f=clamp(p+512.,vec2(0.),vec2(2047.99,1023.99));ivec2 i=ivec2(f);f=fract(f);return mix(mix(texelFetch(uHgt,i,0).r,texelFetch(uHgt,i+ivec2(1,0),0).r,f.x),mix(texelFetch(uHgt,i+ivec2(0,1),0).r,texelFetch(uHgt,i+ivec2(1,1),0).r,f.x),f.y);}
vec3 gAx,gAh;float gLd;
vec4 tri4(vec3 p,float s){vec2 q=gAx.x>.5?p.zy:gAx.y>.5?p.xz:p.xy;return textureLod(uNoise,q,max(gLd+s,0.));}
vec4 triH(vec3 p,float s){vec2 q=gAh.x>.5?p.zy:gAh.y>.5?p.xz:p.xy;return textureLod(uNoise,q,max(gLd+s,0.));}
vec3 bumpW(vec3 nv,float h,float k){vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition),a=cross(dy,nv),b=cross(nv,dx);float d=dot(dx,a);h*=1.;vec3 g=sign(d)*(dFdx(h)*a+dFdy(h)*b)*k;return normalize(abs(d)*nv-g);}`;
export const wearVert = '\nvOP=transformed;vON=objectNormal;\n#ifdef USE_INSTANCING\nvOP=(mat3(instanceMatrix)*vOP)+fract(instanceMatrix[3].xyz*.137)*7.;\n#endif\n';
// runs after the normal map and before snow and wet, so both of those still lie on top of it
export const wearFrag = kind => {
  const hi = Q.wear > 1, wood = kind === 'wood', cloth = kind === 'cloth', metal = kind === 'metal', stone = kind === 'stone';
  return `{vec3 oN=normalize(vON),w=pow(abs(oN),vec3(14.));w/=w.x+w.y+w.z;gAh=w.x>w.y&&w.x>w.z?vec3(1.,0.,0.):w.y>w.z?vec3(0.,1.,0.):vec3(0.,0.,1.);float seam=smoothstep(.0,.35,max(w.x,max(w.y,w.z))-.5);{float r=ign(gl_FragCoord.xy+floor(fract(uTime*7.31)*8.)*5.588);gAx=r<w.x?vec3(1.,0.,0.):r<w.x+w.y?vec3(0.,1.,0.):vec3(0.,0.,1.);}gLd=log2(max(length(fwidth(vOP))*512.,1e-6));vec3 wNr=inverseTransformDirection(normal,viewMatrix);float wD=distance(vWP,cameraPosition),near=1.-smoothstep(3.,16.,wD),out_=(1.-insideF)*step(-60.,vWP.y);
 vec4 nA=tri4(vOP*.31,-1.7);${hi ? 'vec4 nB=tri4(vOP*1.9+.37,.9);float hN=0.;' : 'vec4 nB=nA.gbra;'}
 float low=vWP.y-hgW(vWP.xz),up=max(wNr.y,0.),vert=1.-smoothstep(.25,.7,abs(wNr.y));vec3 c=diffuseColor.rgb;float lum=dot(c,vec3(.33)),lum0=lum,nC0=nB.a;
 c*=.93+.14*nA.r+${wood ? '.16' : '.10'}*(nB.g-.5);
 ${hi ? `{float cv=length(fwidth(oN))/max(length(fwidth(vOP)),1e-5);float ed=smoothstep(26.,75.,cv)*near*(.35+.65*smoothstep(.35,.62,nB.r));${wood ? 'c=mix(c,c*1.55+vec3(.020,.017,.012),ed*.65);' : metal ? 'c=mix(c,vec3(.30,.29,.27),ed*.55);roughnessFactor=mix(roughnessFactor,.35,ed*.6);' : cloth ? 'c*=1.-.18*ed;' : 'c=mix(c,c*1.35+vec3(.014),ed*.5);'}}` : ''}
 {float st=tri4(vec3(vOP.x*2.6,vOP.y*.16,vOP.z*2.6),1.).r*.6+tri4(vec3(vOP.x*7.1,vOP.y*.31,vOP.z*7.1)+.6,2.4).g*.4;float k=smoothstep(.47,.68,st)*vert*out_;c*=1.-${wood ? '.24' : cloth ? '.16' : '.24'}*k;${wood ? 'float gr=smoothstep(.40,.62,nA.b)*out_*vert;c=mix(c,vec3(lum*1.05)*vec3(1.02,1.,.95),gr*.18);' : ''}}
 ${wood && hi ? `{float ck=triH(vec3(vOP.x*9.,vOP.y*1.1,vOP.z*9.)+.3,2.8).b;float cr=smoothstep(.090,.0,abs(ck-.5))*smoothstep(.45,.65,nA.g)*near;c*=1.-.45*cr*vert;hN-=cr*.0016*vert;}` : ''}
 {float du=smoothstep(.45,.95,up)*(.35+.65*nB.b);c=mix(c,mix(vec3(.095,.080,.058),vec3(.16,.13,.085),nA.g),du*${cloth ? '.14' : '.20'});roughnessFactor=mix(roughnessFactor,.96,du*.6);}
 {float mu=(1.-smoothstep(.02,.34+.42*nA.g,low))*step(-.6,low)*out_;c=mix(c,vec3(.052,.040,.028)*(.6+.9*nB.r),mu*.62);roughnessFactor=mix(roughnessFactor,.95,mu*.7);
  float ms=smoothstep(.60,.80,nA.b*.52+nB.r*.36+.13*(1.-smoothstep(.0,.8,low))+.13*up+.07*max(-wNr.z,0.)-.07)*out_*${wood ? '.17' : stone ? '.45' : cloth ? '.12' : '.16'}*(1.-smoothstep(1.4,4.5,low)*.75);vec3 mg=mix(vec3(.026,.034,.011),vec3(.070,.080,.026),nB.g)${wood ? '*1.5+c*.35' : ''};c=mix(c,mg,ms);roughnessFactor=mix(roughnessFactor,1.,ms);}
 ${kind === 'car' ? `{float glass=1.-smoothstep(.030,.055,lum0);float r1=nA.g*.50+nB.b*.38+tri4(vOP*5.3+.2,2.).r*.22,lo=1.-smoothstep(.2,1.1,low);float rv=r1+.115*lo-.035*(1.-lo)+.02*max(wNr.y,0.),k=smoothstep(.622,.665,rv)*out_*(1.-glass),rim=smoothstep(.575,.63,rv)*out_*(1.-glass);c=mix(c,vec3(dot(c,vec3(.3,.55,.15)))*vec3(1.05,1.02,.95)+.02,(.16+.30*up+.18*nA.b)*out_*(1.-glass));c=mix(c,c*vec3(.86,.62,.42),(rim-k)*.7);c=mix(c,mix(vec3(.050,.022,.012),vec3(.205,.080,.030),nB.r*.7+nC0*.4),k*.94);roughnessFactor=mix(roughnessFactor,mix(.95,.55,1.-k),max(k,.55*out_*(1.-glass)));metalnessFactor*=1.-k;c=mix(c,vec3(.075,.068,.055),glass*smoothstep(.35,.75,nB.g*.6+nA.r*.4)*.55*out_);roughnessFactor=mix(roughnessFactor,.12+.5*smoothstep(.4,.7,nB.g),glass*out_);}` : ''}
 ${metal ? 'float ru=smoothstep(.48,.66,nA.g*.6+nB.b*.45);c=mix(c,mix(vec3(.085,.030,.012),vec3(.24,.095,.034),nB.r),ru*.62*out_);roughnessFactor=mix(roughnessFactor,.92,ru);metalnessFactor*=1.-ru;' : ''}
 ${hi ? `if(near>.01){vec4 nC=triH(vOP*9.7,3.3);${cloth ? 'vec3 th=sin(vOP*1750.);float wv=(th.x*w.y+th.y*w.x+th.x*w.z)*(th.z*w.y+th.z*w.x+th.y*w.z),wf=1.-smoothstep(2.2,5.,wD);c*=1.+.13*wv*wf+.10*(nC.g-.5);vec4 nD=triH(vOP*1.3,.4);hN+=wv*.00016*wf+(nD.g-.5)*.040;' : wood ? 'c*=1.+.20*(nC.g-.5)*near;hN+=(nC.r-.5)*.0042;' : stone ? 'c*=1.+.26*(nC.g-.5)*near;hN+=(nC.r-.5)*.0085;' : 'c*=1.+.12*(nC.g-.5)*near;vec4 nD=triH(vOP*1.3,.4);hN+=(nC.r-.5)*.0009+(nD.r-.5)*.007;roughnessFactor=clamp(roughnessFactor+(nC.b-.5)*.28,.08,1.);'}normal=bumpW(normal,hN*seam,near);}` : ''}
 ${hi ? '' : `if(near>.01){vec4 nC=triH(vOP*8.3,2.4);c*=1.+${cloth ? '.16' : wood ? '.26' : stone ? '.30' : '.12'}*(nC.g-.5)*near;roughnessFactor=clamp(roughnessFactor+(nC.b-.5)*.22*near,.08,1.);}`}
 diffuseColor.rgb=max(c,vec3(.002));}`;
};
