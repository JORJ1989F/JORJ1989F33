import fs from 'fs'; import zlib from 'zlib'; import {MeshoptSimplifier as S, MeshoptEncoder as E} from '/root/w/tools/node_modules/meshoptimizer/index.js'; await S.ready; await E.ready; S.useExperimentalFeatures=true;
const [,,out,...ids]=process.argv; fs.mkdirSync(out,{recursive:true}); const T0=+(process.env.T0||15000),T1=+(process.env.T1||1700);
for(const f of ids){const b=fs.readFileSync(f),dv=new DataView(b.buffer,b.byteOffset);const hl=dv.getUint32(0,true),n=dv.getUint32(4,true),ni=dv.getUint32(8,true);let o=12;const meta=JSON.parse(b.subarray(o,o+hl));o+=hl;const A=(C,k)=>{const x=new C(b.buffer.slice(b.byteOffset+o,b.byteOffset+o+k*C.BYTES_PER_ELEMENT));o+=k*C.BYTES_PER_ELEMENT;return x;};
 const P=A(Float32Array,n*3),N=A(Float32Array,n*3),C=A(Float32Array,n*3),AO=A(Float32Array,n),M=A(Uint8Array,n*2),J=A(Uint8Array,n*4),W=A(Uint8Array,n*4),I=A(Uint32Array,ni);
 const ey=meta.chin-.02,hs=(k)=>{const Q=new Float32Array(P);for(let i=0;i<n;i++){if(P[i*3+1]>ey&&(M[i*2]!==3)){const sk=M[i*2]<3?k:1+(k-1)*.45;Q[i*3]*=sk;Q[i*3+1]=ey+(P[i*3+1]-ey)*sk;Q[i*3+2]*=sk;}}return Q;};
 const at=new Float32Array(n*4);for(let i=0;i<n;i++){for(let k=0;k<3;k++)at[i*4+k]=C[i*3+k];at[i*4+3]=M[i*2]*4;}
 let L0=I;if(ni>T0*3)[L0]=S.simplifyWithAttributes(I,hs(2.6),3,at,4,[.25,.25,.25,1],null,T0*3,.02,[]);
 const at1=at;let L1=S.simplifySloppy?S.simplifyWithAttributes(I,hs(1.9),3,at1,4,[.35,.35,.35,.5],null,T1*3,.2,['Prune'])[0]:I;if(L1.length>T1*3*1.35){const [s]=S.simplifySloppy(L1.length?L1:I,hs(1.7),3,null,T1*3,.2);if(s.length>T1*3*.45)L1=s;}
 const pack=(L)=>{const L2=new Uint32Array(L),[re,un]=E.reorderMesh(L2,true,true);if(un>65535)throw 'big';const inv=new Uint32Array(un);for(let i=0;i<re.length;i++)if(re[i]!==0xffffffff)inv[re[i]]=i;return {inv,ix:Uint16Array.from(L2),nv:un};};
 let lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];for(let i=0;i<n;i++)for(let k=0;k<3;k++){lo[k]=Math.min(lo[k],P[i*3+k]);hi[k]=Math.max(hi[k],P[i*3+k]);}const size=Math.max(hi[0]-lo[0],hi[1]-lo[1],hi[2]-lo[2]);
 const enc=({inv,ix,nv})=>{// planes, one kind of number after another, each as the change from the last: packs far better
  const p=new Uint16Array(nv*3),c=new Uint8Array(nv*4),m=new Uint8Array(nv*2),nr=new Int8Array(nv*3),j=new Uint8Array(nv*4),w=new Uint8Array(nv*4),x=new Uint16Array(ix.length);
  for(let k=0;k<3;k++){let q=0;for(let i=0;i<nv;i++){const v=Math.round((P[inv[i]*3+k]-lo[k])/size*16383);p[k*nv+i]=((v-q)<<1^(v-q)>>31)&65535;q=v;}}
  for(let k=0;k<4;k++){let q=0;for(let i=0;i<nv;i++){const s=inv[i],v=k<3?Math.round(C[s*3+k]*255):Math.round(AO[s]*255);c[k*nv+i]=v-q;q=v;}}
  for(let k=0;k<2;k++)for(let i=0;i<nv;i++)m[k*nv+i]=M[inv[i]*2+k];for(let k=0;k<3;k++)for(let i=0;i<nv;i++)nr[k*nv+i]=Math.round(N[inv[i]*3+k]*63);for(let k=0;k<4;k++)for(let i=0;i<nv;i++){j[k*nv+i]=J[inv[i]*4+k];w[k*nv+i]=W[inv[i]*4+k];}
  let q=0;for(let i=0;i<ix.length;i++){const d=ix[i]-q;x[i]=(d<<1^d>>31)&65535;q=ix[i];}
  const hi8=a=>{const r=new Uint8Array(a.length*2);for(let i=0;i<a.length;i++){r[i]=a[i]&255;r[a.length+i]=a[i]>>8;}return r;};return Buffer.concat([hi8(p),hi8(x),Buffer.from(nr.buffer),c,m,j,w].map(e=>Buffer.from(e.buffer||e,e.byteOffset||0,e.byteLength)));};
 const id=f.match(/(\d+)\.raw/)[1],a=pack(L0),d=pack(L1);const wr=(g,q)=>{const head=Buffer.from(JSON.stringify({...meta,nv:g.nv,ni:g.ix.length,lo:lo.map(e=>+e.toFixed(5)),size:+size.toFixed(5)}));const l=Buffer.alloc(4);l.writeUInt32LE(head.length);const z=zlib.gzipSync(Buffer.concat([l,head,enc(g)]),{level:9});fs.writeFileSync(`${out}/${q}`,z);return z.length;};
 const s0=wr(a,id+'.kin'),s1=wr(d,id+'.far');console.log(id,'verts',a.nv,'tris',L0.length/3,(s0/1024|0)+'K','| far',d.nv,L1.length/3,(s1/1024|0)+'K');}
