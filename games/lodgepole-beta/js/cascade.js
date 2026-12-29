// Falling water: threads that stretch as they speed up, glass at the lip, white lower down, gaps you can see the rock through.
// Produced by Jack Orville Rose Jr
import * as THREE from 'three';
import { U } from './gfx.js';
// wide, high: size in metres. x0: how far the sheet's own u runs (-1 to 1, or 0 to 1). thick: how much water there is. lip: where along v it starts to drop
export function cascade(COMMON, o) {
  const f = v => (+v).toFixed(3);
  return new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, side: THREE.DoubleSide, vertexShader: 'varying vec3 vWP;varying vec2 vU;void main(){vU=uv;vec4 w=modelMatrix*vec4(position,1.);vWP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}', fragmentShader: COMMON + `varying vec3 vWP;varying vec2 vU;
float thr(float x,float p,float w){x+=(textureLod(uNoise,vec2(x*.03,p*.05),1.).r-.5)*.55;float a=texture2D(uNoise,vec2(x*.135,p*.055)).r,b=texture2D(uNoise,vec2(x*.43+.3,p*.085)).g,c=texture2D(uNoise,vec2(x*1.07+.7,p*.15)).b,d=texture2D(uNoise,vec2(x*2.6+.1,p*.30)).r;return a*.34+b*.30+c*.22+d*.14;}
void main(){float ice=smoothstep(.45,.95,uSnow.w),t=uTime*(1.-ice),sd=${o.x0 < 0 ? 'vU.x' : 'vU.x*2.-1.'},x=sd*${f(o.wide / 2)},dn=clamp((vU.y-${f(o.lip)})/${f(1 - o.lip)},0.,1.),y=dn*${f(o.high)};
 float p=sqrt(y+.12)*3.4+vU.y*.8-t*${f(o.speed || 1.75)};float s=thr(x,p,0.),sx=thr(x+.07,p,0.)-s,sy=thr(x,p+.12,0.)-s;
 float pulse=texture2D(uNoise,vec2(x*.045+.5,p*.045)).g;float air=smoothstep(.0,.42,dn+(pulse-.5)*.35);
 float body=smoothstep(${f(.53 - o.thick * .24)},${f(.68 - o.thick * .20)},s+(pulse-.5)*.30+.05*air);float e=1.-smoothstep(.70,1.,abs(sd)+(texture2D(uNoise,vec2(sd*.3,p*.21)).r-.5)*.42);
 float al=mix(.42+.40*body,.10+.90*body,air)*e*smoothstep(0.,.05,vU.y)*(1.-smoothstep(.93,1.,vU.y)*.6);al=mix(al,.94*e*smoothstep(.2,.4,s+.2),ice);
 vec3 V=normalize(cameraPosition-vWP),q=dFdx(vWP),r=dFdy(vWP),n=normalize(cross(q,r));if(dot(n,V)<0.)n=-n;vec3 sdv=normalize(cross(vec3(0.,1.,0.),n)+1e-4);n=normalize(n-sdv*sx*5.-vec3(0.,1.,0.)*sy*2.2);
 float sh=cloudShade(vWP);vec3 am=textureLod(uSky,vec2(.5,.93),0.).rgb;am=mix(am,vec3(dot(am,vec3(.3,.5,.2))),.55);float nl=dot(n,uLightDir),wr=clamp(nl*.6+.4,0.,1.);
 vec3 lit=am*(.70+.30*n.y)*(.45+.75*s)+uSunCol*.22*wr*sh;float cav=smoothstep(.30,.66,s);vec3 white=lit*mix(.42,1.02,cav);
 vec3 R=reflect(-V,n);float F=.03+.60*pow(1.-max(dot(n,V),0.),4.);vec3 glass=vec3(.020,.045,.042)*(am+uSunCol*.10*sh)+textureLod(uSky,skyUV(vec3(R.x,abs(R.y)*.7+.05,R.z)),0.).rgb*F;
 vec3 c=mix(glass,white,body*mix(.30,1.,air));c+=uSunCol*sh*pow(max(dot(R,uLightDir),0.),60.)*.25*(1.-ice);
 vec3 fr=mix(vec3(.40,.56,.64),vec3(.84,.90,.94),s)*(am*.95+uSunCol*.24*wr*sh);c=mix(c,fr,ice);gl_FragColor=vec4(fogIt(min(c,vec3(40.)),vWP),al*${f(o.a || 1)});}` });
}
