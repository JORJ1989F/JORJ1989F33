// Getting the graphics ready without freezing the page.
// Every material needs a small program built by the graphics driver, and on Windows that is slow. So: the sky comes first, because the
// programs depend on it; each program is asked for once, all at the same time; the bar shows how many are done; and only what the title
// screen can see has to be ready before it opens. The rest is built while the title is up.
// Produced by Jack Orville Rose Jr
import * as THREE from 'three';
import { U } from './gfx.js';

// ------------------------------------------------------------------ which level to start on
// A mark is left when a start begins and taken away when the first picture is up. If the mark is still there next time, that start never
// finished, so this one begins a level lower.
const K = 'lodgepole-beta.start', T = ['high', 'medium', 'low'], store = { get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }, set(k, v) { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch (e) { } } };
function pick() {
  let set = {}; try { set = JSON.parse(store.get('lodgepole-beta.set')) || {}; } catch (e) { } let was = {}; try { was = JSON.parse(store.get(K)) || {}; } catch (e) { }
  const tt = /[?&]test=(\w+)/.exec(location.search)?.[1]; if (T.includes(tt) || tt === 'ultra') return { tier: tt, auto: Math.max(0, T.indexOf(tt)), down: 0, name: 'test', low: false };
  if (/[?&]story=4k\b/.test(location.search) && !was.open) return { tier: 'ultra', auto: 0, down: was.down || 0, name: 'story', low: false, uhd: true }; // the story at full detail and 4K, whatever the settings say. If that start does not finish, the next one is an ordinary one
  const touch = matchMedia('(pointer:coarse)').matches; let name = ''; try { const g = document.createElement('canvas').getContext('webgl2'), x = g.getExtension('WEBGL_debug_renderer_info'); name = g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER); g.getExtension('WEBGL_lose_context')?.loseContext(); } catch (e) { }
  let auto = 1 ? 2 : /nvidia|geforce|quadro|rtx|gtx|radeon (rx|pro)|apple m\d|arc\(tm\)|arc a/i.test(name) ? 0 : 1, down = was.down || 0; if (was.open) down = Math.min(2, down + 1);
  if (set.tier && set.tier !== 'auto') { const i = T.indexOf(set.tier); auto = was.open ? Math.min(2, Math.max(0, i) + down) : i; if (auto < 0) return { tier: set.tier, auto: 0, down, name, low: false }; return { tier: T[auto], auto, down, name, low: was.open && auto > i }; }
  auto = Math.min(2, Math.max(auto, down)); return { tier: T[auto], auto, down, name, low: !!was.open };
}
export const START = pick(); store.set(K, JSON.stringify({ open: 1, down: START.down }));
export const started = () => store.set(K, START.down ? JSON.stringify({ down: START.down }) : null);
export const forget = () => { START.low = false; START.down = 0; store.set(K, null); }; // the player picked a level by hand

// ------------------------------------------------------------------ building the programs
const nap = ms => new Promise(r => setTimeout(r, ms));
async function build(r, cam, scene, objs, say) { // objs: things whose materials are wanted. Lights and sky are taken from the scene
  const old = new Set(r.info.programs), fake = { traverse(f) { objs.forEach(f); }, traverseVisible() { } }; r.compile(fake, cam, scene);
  const L = r.info.programs.filter(p => !old.has(p)); let t0 = performance.now(), n = -1; for (; ;) { const k = L.reduce((s, p) => s + (p.isReady() ? 1 : 0), 0); if (k !== n) { n = k; t0 = performance.now(); say?.(k, L.length); } if (k === L.length || performance.now() - t0 > 90000) return; await nap(40); }
}
const meshes = scene => { const L = []; scene.traverse(o => { if ((o.isMesh || o.isPoints || o.isLine || o.isSprite) && o.material) L.push(o); }); return L; };
function inView(scene, cam) { // what the title screen draws, and what throws a shadow or a reflection into it
  cam.updateMatrixWorld(); const fr = new THREE.Frustum().setFromProjectionMatrix(new THREE.Matrix4().multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse)), L = [];
  const go = o => { if (!o.visible) return; if ((o.isMesh || o.isPoints || o.isLine || o.isSprite) && o.material && (!o.frustumCulled || o.isSkinnedMesh || fr.intersectsObject(o))) L.push(o); for (const c of o.children) go(c); }; scene.updateMatrixWorld(); go(scene); return L;
}
let rest = null;
export async function warm(E, G, say) {
  const r = E.r, cam = E.cam, scene = E.scene; say(0, 'Mixing the light'); await nap(30);
  try { // the full-screen passes
    const P = [], q = new THREE.PlaneGeometry(1, 1), take = o => { for (const k in o) if (o[k]?.isRawShaderMaterial) P.push(new THREE.Mesh(q, o[k])); }; [E.sky, E.post, E.post.near, E.post.taa, E.horizon].forEach(take); const s = new THREE.Scene(); await build(r, cam, s, P, (k, n) => say(.12 * k / n, 'Mixing the light'));
  } catch (e) { console.warn(e); }
  r.setRenderTarget(null); G.update(.016, false); E.horizon.update(U.uLightDir.value, true); E.sky.renderLut(); E.sky.tile = 0; say(.13, 'Letting the clouds in');
  for (let i = 0; i < E.sky.TILES; i += 4) { E.sky.cloudStep(Math.min(4, E.sky.TILES - i)); r.getContext().flush(); say(.13 + .12 * i / E.sky.TILES, 'Letting the clouds in'); await nap(0); }
  E.sky.updateEnv(scene);
  try { r.setRenderTarget(E.post.main); await build(r, cam, scene, inView(scene, cam), (k, n) => say(.25 + .75 * k / n, `Waiting for light: ${k} of ${n}`)); } catch (e) { console.warn(e); } r.setRenderTarget(null);
}
// everything that was not in view, a few at a time, so that walking somewhere new does not stop the picture
export async function warmRest(E) {
  const all = meshes(E.scene), seen = new Set(), L = all.filter(o => { const m = Array.isArray(o.material) ? o.material[0] : o.material, k = m.uuid + (o.isInstancedMesh ? 'i' : '') + (o.isSkinnedMesh ? 's' : ''); return seen.has(k) ? false : seen.add(k); });
  for (let i = 0; i < L.length; i += 3) { const t = E.r.getRenderTarget(); E.r.setRenderTarget(E.post.main); const p = build(E.r, E.cam, E.scene, L.slice(i, i + 3)); E.r.setRenderTarget(t); try { await p; } catch (e) { } await nap(30); }
}
