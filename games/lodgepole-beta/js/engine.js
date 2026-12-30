// Puts the renderer, world and climate together.
import * as THREE from 'three';
import { U, Sky, Post } from './gfx.js';
import { loadAll } from './load.js';
import { carve, settle, buildHeights, Terrain, Water, Trail, height, NZ, CAB, MT } from './world.js';
import { sownView, plantTrees, Forest, Grass, Cover, Blooms, scatter, rockGeos } from './flora.js';
import { Climate } from './climate.js';
import { Horizon, NearLight } from './light.js';
import { clamp } from './util.js';
import { Temporal } from './taa.js';
import { Q, choose } from './quality.js';
import { Under } from './under.js';
// Shadows that are sharp where a thing touches the ground and softer the farther the shadow falls. The light's "radius" says how fast they soften.
const SOFT = `#if defined( SHADOWMAP_TYPE_PCF_SOFT )
 {vec2 tx=1./shadowMapSize;vec3 sc=shadowCoord.xyz,sx=dFdx(sc),sy=dFdy(sc);float dt=sx.x*sy.y-sx.y*sy.x;vec2 dz=abs(dt)>1e-12?clamp(vec2(sy.y*sx.z-sx.y*sy.z,sx.x*sy.z-sy.x*sx.z)/dt,-.7,.7):vec2(0.);
 float rn=fract(52.9829189*fract(dot(gl_FragCoord.xy
#ifdef GHC
+floor(fract(uTime*7.31)*8.)*5.588
#endif
,vec2(.06711056,.00583715))))*6.2832,zb=0.,nb=0.;for(int i=0;i<7;i++){float q=sqrt((float(i)+.5)/7.),a=rn+float(i)*2.39996;vec2 o=vec2(cos(a),sin(a))*q*11.*tx;float d=unpackRGBAToDepth(textureLod(shadowMap,sc.xy+o,0.)),z=sc.z+min(dot(o,dz),0.)-q*11.*tx.x*.11;if(d<z-.00006){zb+=d;nb+=1.;}}
 if(nb<.5)shadow=1.;else{float rad=clamp((sc.z-zb/nb)*shadowRadius,1.05,12.);shadow=0.;for(int i=0;i<12;i++){float q=sqrt((float(i)+.5)/12.),a=rn+2.1+float(i)*2.39996;vec2 o=vec2(cos(a),sin(a))*q*rad*tx;shadow+=step(sc.z+min(dot(o,dz),0.)-q*rad*tx.x*.11,unpackRGBAToDepth(textureLod(shadowMap,sc.xy+o,0.)));}shadow/=12.;}}
#elif defined( SHADOWMAP_TYPE_PCF )`;
const RIM = 1.1;
export const TIERS = { // internal quality levels
  off: { name: 'Effects off', fx: false, shadow: 2000, msaa: 0, ao: false, rays: false, grass: .45, cover: .3, blooms: .28, lod: .7, refl: 0, shells: 12, sh: 44, vol: 0, vd: 4, sky: 1400, taa: false }, // more grass, fuller trees, thicker fur and finer shadows than Low: those are the scene itself, not something laid over it. Flowers and ground cover stay at Low's amount, and shadows stay at 2000 so they are redrawn every other frame: together that keeps a frame at the same number of triangles as Low. // nothing laid over the picture: the quickest to start and to draw, and the clearest when a small window is drawn at 4K
  low: { name: 'Low', shadow: 1536, msaa: 0, ao: false, rays: false, grass: .28, lod: .62, refl: 0, shells: 8, sh: 40, vol: 0, vd: 4, sky: 1024, taa: false },
  medium: { name: 'Medium', shadow: 2048, msaa: 2, ao: true, rays: true, grass: .55, lod: .8, refl: .3, shells: 14, sh: 48, vol: 14, vd: 4, sky: 1024, taa: true },
  high: { name: 'High', shadow: 4096, msaa: 2, taa: true, ao: true, rays: true, grass: 1, lod: 1, refl: .5, shells: 22, gi: 1, sh: 58, vol: 24, vd: 3, sky: 2048 },
  ultra: { name: 'Ultra', shadow: 4096, msaa: 4, taa: true, ao: true, rays: true, grass: 1.0, lod: 1.35, refl: .75, shells: 30, gi: 1, sh: 66, vol: 40, vd: 2, sky: 2560 },
};
const tick = () => new Promise(r => setTimeout(r));
export async function createEngine(canvas, tier, onP) {
  choose(tier); // which shaders and shapes to make
  if (Q.soft && !THREE.ShaderChunk.shadowmap_pars_fragment.includes('GHC')) { const s = THREE.ShaderChunk.shadowmap_pars_fragment, a = '#if defined( SHADOWMAP_TYPE_PCF )'; if (s.includes(a)) THREE.ShaderChunk.shadowmap_pars_fragment = s.replace(a, SOFT); }
  const r = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance', stencil: false, depth: false }); r.outputColorSpace = THREE.LinearSRGBColorSpace; r.toneMapping = THREE.NoToneMapping; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.shadowMap.autoUpdate = false; r.info.autoReset = true; r.setPixelRatio(1);
  const an = Math.min(8, r.capabilities.getMaxAnisotropy()); const { T, M } = await loadAll(an, p => onP(p * .55, 'Unpacking gear')); U.uNoise.value = T.noise; MT.n = T.mtnH.n; MT.h = T.mtnH.h;
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(72, 16 / 9, .08, 9000); scene.add(cam); const E = { r, scene, cam, T, M, frame: 0 };
  onP(.57, 'Raising the mountains'); await tick(); const hb = buildHeights(); if (!(await hb.load())) { for (let j = 0; j < NZ; j++) { hb.step(j); if (j % 32 === 0) { onP(.57 + .13 * j / NZ, 'Raising the mountains'); await tick(); } } hb.store(); }
  onP(.71, 'Planting the forest'); await tick(); const trees = E.trees = plantTrees(); carve(trees); onP(.76, 'Laying the ground'); await tick(); E.terrain = new Terrain(T, trees); scene.add(E.terrain.group);
  onP(.82, 'Growing trees'); await tick(); E.forest = new Forest(r, T, trees); scene.add(E.forest.group); onP(.87, 'Scattering stones and flowers'); await tick(); E.field = scatter(T, rockGeos(M.rocks, M.meta.rocks), trees); settle(); scene.add(E.field.group); E.grass = new Grass(E.terrain); scene.add(E.grass.group); E.cover = new Cover(E.terrain); scene.add(E.cover.group); E.blooms = new Blooms(E.terrain); scene.add(E.blooms.group); E.under = new Under(E.terrain); scene.add(E.under.group);
  E.water = new Water(T, E.terrain, r); scene.add(E.water.group); E.trail = new Trail(r, E.terrain); E.sky = new Sky(r, T.noise, T.cloud); scene.add(E.sky.dome); E.sky.dome.layers.enable(1); E.post = new Post(r); E.post.taa = new Temporal(); E.post.near = new NearLight(E.post.DU); E.horizon = new Horizon(r, T.mtnH); E.climate = new Climate(scene, E.sky, E.post);
  E.pl = [0, 1, 2].map(i => { const l = new THREE.PointLight([0xffc894, 0xffbd84, 0xffd2a6][i], 0, [7, 24, 15][i], 1.7); l.layers.enable(1); l.position.set(0, -50, 0); scene.add(l); return l; }); U.uCab.value.set(CAB.x, CAB.z, Math.cos(CAB.rot), Math.sin(CAB.rot)); U.uCabB.value.set(CAB.hx, CAB.y + .12, CAB.hz, CAB.y + CAB.ridge + .068);
  E.setTier = k => { const q = E.q = TIERS[k]; E.tier = k; E.post.fx = q.fx !== false; E.post.msaa = q.msaa; E.post.taaOn = q.taa && !window.noTaa; E.post.ao = q.ao; E.post.gi = !!q.gi; E.post.rays = q.rays; E.sky.setSize(q.sky); E.post.steps = q.vol; E.post.vd = q.vd; E.grass.set(q.grass); E.cover.set(q.cover ?? q.grass); E.blooms.set(q.blooms ?? q.grass); E.under.set(Q.under); E.forest.setQuality(q.lod); const L = E.climate.light; if (L.shadow.mapSize.x !== q.shadow) { L.shadow.mapSize.set(q.shadow, q.shadow); L.shadow.map?.dispose(); L.shadow.map = null; } E.climate.S = q.sh; Object.assign(L.shadow.camera, { left: -q.sh, right: q.sh, top: q.sh, bottom: -q.sh }); L.shadow.camera.updateProjectionMatrix(); L.shadow.radius = Q.soft ? 419 * .021 / (2 * q.sh) * q.shadow : 1.6; E.water.enabled = q.refl > 0; if (E.W) E.resize(E.W, E.H); };
  E.resize = (w, h) => { E.W = w; E.H = h; r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); E.post.resize(w, h); const k = E.q?.refl || .5; E.water.resize(Math.max(16, Math.round(w * k)), Math.max(16, Math.round(h * k))); };
  const p4 = new THREE.Vector3(), env = { sunV: new THREE.Vector3(), E: new THREE.Vector3(), fire: new THREE.Vector4(), fireI: 0, vol: new THREE.Vector4(), glow: 0, lights: E.pl }; E.primeSky = () => { E.horizon.update(U.uLightDir.value, true); E.sky.renderLut(); E.sky.tile = 0; E.sky.cloudStep(E.sky.TILES); E.sky.updateEnv(scene); };
  E.render = dt => {
    E.frame++; U.uTime.value += dt; cam.updateMatrixWorld(); const c = cam.position; E.terrain.update(c); E.forest.update(c); E.field.update(c); E.horizon.update(U.uLightDir.value); E.sky.renderLut(); E.sky.cloudStep(1); E.sky.dome.position.copy(c); E.envT = (E.envT || 0) + dt; if (E.climate.envDirty && E.envT > 1.2 || E.envT > 12) { E.envT = 0; E.sky.updateEnv(scene); }
    for (let i = 0; i < 3; i++) { const l = E.pl[i], b = U.uBp.value[i]; if (l.intensity > .01) { b.set(l.position.x, l.position.y, l.position.z, l.distance); U.uBc.value[i].set(l.color.r, l.color.g, l.color.b).multiplyScalar(l.intensity * .3183); } else b.w = 0; }
    r.shadowMap.needsUpdate = E.q.shadow > 2000 || E.frame % 2 === 0; E.water.u.uRain.value = U.uRn.value = E.climate.raining; E.water.tick(dt); if (!window.allSown) sownView(cam, [E.grass, E.cover, E.blooms, E.under]); E.water.reflect(scene, cam); const s = E.climate.sun; p4.copy(c).addScaledVector(s, 1000).project(cam); const vis = s.dot(cam.getWorldDirection(new THREE.Vector3())) > .15 ? 1 : 0; const sl = clamp(1.3 - Math.max(Math.abs(p4.x), Math.abs(p4.y)) * .6); const C = E.climate, L = C.light, lum = (a, b, d) => a * .25 + b * .6 + d * .15, U1 = U.uSunCol.value; env.L = L; env.sunV.copy(U.uLightDir.value).transformDirection(cam.matrixWorldInverse); const ins = E.inside ? .16 : 1; env.E.set(lum(U1.r, U1.g, U1.b) / Math.PI, (lum(C.v.r, C.v.g, C.v.b) + .004) * ins, U1.g > .01 ? 1 : 0); if (window.Pop?.look) window.Pop.look.rim = RIM * clamp((env.E.x * ins + env.E.y) / 1.2) ** 1.2; let fl = null, fd = 1e9; for (const l of [E.pl[1], E.pl[0]]) if (l.intensity > 0) { const d = l.position.distanceTo(c); if (d < 30 && d < fd && (l === E.pl[1] || E.inside)) { fd = d; fl = l; } } env.fireI = fl ? fl.intensity * lum(fl.color.r, fl.color.g, fl.color.b) / Math.PI : 0; if (fl) { p4.copy(fl.position).applyMatrix4(cam.matrixWorldInverse); env.fire.set(p4.x, p4.y, p4.z, fl.distance * .6); } env.vol.set(C.vol[0], C.vol[1], Math.max(height(c.x, c.z), 0), C.vol[2]); env.glow = C.vol[3] * (E.inside ? .16 : 1); E.post.fin.uniforms.uNt.value = (1 - C.dayF) * (E.inside ? .25 : 1); p4.copy(c).addScaledVector(s, 1000).project(cam); E.post.render(scene, cam, dt, new THREE.Vector2(p4.x * .5 + .5, p4.y * .5 + .5), vis * sl * clamp(s.y * 12 + .5) * (1 - clamp(E.climate.c[0] * 1.7 - .6)) * .030 * (1 + E.climate.c[2] * 3), env); };
  // the shared "stand out" script (shared/pop.js): say what is scenery, leave the hands and tools alone, and let the bright edge be only as bright as the light that is there
  cam.userData.pop = 0; for (const [k, n] of [['terrain', 'terrain'], ['forest', 'trees'], ['field', 'ground things'], ['grass', 'grass'], ['cover', 'foliage'], ['blooms', 'foliage'], ['under', 'foliage'], ['water', 'water']]) { E[k].group.name = n; E[k].group.userData.pop = 0; } E.sky.dome.userData.pop = 0;
  E.height = height; return E;
}
