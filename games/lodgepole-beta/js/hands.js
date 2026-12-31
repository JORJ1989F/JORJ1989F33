// Working with your hands. Anything that takes time has a motion, a sound and a beat to it. Mixed into Game.
// Produced by Jack Orville Rose Jr
import * as THREE from 'three';
import { clamp, V } from './util.js';
import { U } from './gfx.js';
import { height } from './world.js';
const R = Math.random;
// per: seconds a stroke takes; tool: what you hold for it; an: the swing; mv: what bare hands do
const K = {
  axe: { per: .84, tool: 'axe', an: 'chop' }, tap: { per: .62, tool: 'axe', an: 'tap' }, knife: { per: .60, tool: 'knife', an: 'slash' }, dig: { per: .92, tool: 'shovel', an: 'thrust', mv: 'scoop' },
  rub: { per: .66, mv: 'rub' }, haul: { per: .80, mv: 'haul' }, crank: { per: .72, mv: 'crank' }, search: { per: .74, mv: 'search' }, dart: { per: 1.15 }, wash: { per: .78, mv: 'scoop' }, quiet: { per: 0 }
};
const KIND = [
  ['quiet', /^(Sit|Watch|Listen|Read|Study|Soak|Sleep|Stand|Wait|Say|Look (through|over|out|at the)|Lie|Rest|Do a fire|Find Saturn|Smell|Put your hand|Hold|Notice|Count|Call|Blow|Flash|Whistle|Talk|Play|Have|Eat|Drink|Get your arms|Work out|Join|Stay|Draw|Make a real pot|Dip|Whisper|Pass her|Give|Leave|Run (a batch|up)|Unfold|Set out|Light|Try the plane|Join|Ring|Sit up|Boil|Get (under|down|in\b)|Keep)/],
  ['axe', /^(Notch|Strip|Take down the meat|Break|Smash|Split|Cut (the cage|a sheet|your)|Chip|Prune|Peel.*log|Chop|Pry|Get through)/],
  ['tap', /^(Rebuild|Replace|Shore|Fix|Mend|Hang the school|Put up|Make (a shutter|a dummy|thirty)|Board|Wedge|Set (up|the)|Pull the camera|Climb up and fix|Stack|Build|Nail)/],
  ['knife', /(dress the|^Whittle|^Recut|^Cut|^Take a rubbing|^Sharpen|^Polish|^Darn|^Collect bear|^Hone|^Chink|^Pick .*tick)/i],
  ['dig', /^(Dig|Shovel|Plant|Move the stones|Pan|Put Button|Straighten|Put the antlers|Scoop)/],
  ['wash', /^(Wash|Do the dishes|Clean the windows|Fill|Catch|Take a bath|Shave|Fish scrap|Pull in|Run a night|Bathe|Rinse)/],
  ['rub', /^(Grease|Oil|Tar|Sweep|Brush|Bandage|Clean|Rub|Wipe|No matches|Smoke|Pet)/],
  ['crank', /^(Hand-crank|Crank|Turn|Work the|Wind|Unwind)/],
  ['haul', /^(Haul|Pull|Climb|Tie|String|Raise|Lift|Reach|Bring|Drag|Help|Roll|Hang)/]
];
export const kindOf = l => { for (const [k, r] of KIND) if (r.test(l)) return k; return 'search'; };
const SC = [0, 2, 4, 7, 9, 12, 14, 16];
export const Hands = {
  // a timed action: { l, t, f, h: game hours that go by while you do it, job: 1 for an odd job }
  begin(a) {
    const act = this.act = { l: a.l, t: a.t, T: a.t, f: a.f, p: this.pl.pos.clone(), h: a.h || 0, job: a.job, at: a.at || this.tgtP }; if (this.flash?.on || a.t < 1.1 && !a.h) { if (!this.flash?.on && a.t >= .45 && kindOf(a.l) !== 'quiet') this.pl.reach(a.t + .1); return; }
    let k = a.k || kindOf(a.l), S = K[k]; const w = act.w = { k, i: 0, clean: 0, run: 0, hit: 0, ph: 0, best: 0 }; if (act.h) act.t = act.T = Math.max(act.T, 2.6 + Math.min(act.h, 4) * .8);
    if (k === 'quiet') { w.n = 0; } else { w.n = Math.max(2, Math.round(act.T / S.per)); w.per = act.T / w.n; const tl = S.tool === 'shovel' && !this.has('shovel') ? null : S.tool; if (tl && (this.has(tl) || this.free) && !this.pl.ride) { w.tool = tl; const now = this.pl.next ?? this.pl.tool; this.wBack = this.wBack ?? now; this.wWait = .4; if (now !== tl) this.pl.equip(tl); } else if (k !== 'dart') w.mv = S.mv || (k === 'knife' ? 'rub' : 'haul'); }
    const at = act.at; this.pl.stoop = at && at.y < this.pl.pos.y + .75 && k !== 'quiet' && !this.pl.ride ? 1 : 0; const T = this.tick; if (act.T > 2.2 && T && !T.away && !T.down && T.mode === 'follow' && T.camD < 16 && !this.pl.ride) { T.helpT = act.T + .6; T.helpK = k === 'dig' ? 'dig' : k === 'quiet' ? 'lie' : 'watch'; T.helpP = at ? at.clone() : null; }
  },
  // the player taps the key as the stroke lands
  beat() {
    const w = this.act?.w; if (!w || !w.n || w.tapped === w.i || w.i >= w.n) return; w.tapped = w.i; const off = (w.ph - .5) * w.per; if (w.k === 'dart') { w.aim = Math.abs(off); w.good = w.aim < .07 ? .5 : 0; w.bad = w.aim > .16 ? .3 : 0; if (off > 0 && w.done === w.i) this.dart(w); return; } if (Math.abs(off) < .15) { w.clean++; w.run++; w.best = Math.max(w.best, w.run); w.good = .5; this.act.t -= Math.min(.22, this.act.t * .2); const f = 330 * 2 ** (SC[Math.min(7, w.run - 1)] / 12); this.snd.tn(.11, f, f * .99, .075, { type: 'triangle', rev: .4 }); this.pl.trauma = Math.max(this.pl.trauma, .12); } else { w.run = 0; w.bad = .3; this.snd.nz(.04, 'lowpass', 700, 300, 1, .10); }
    if (!this.flags.beat) { this.flags.beat = true; }
  },
  stroke(k, w) { // what one stroke sounds and looks like
    if (k === 'dart') { this.pl.reach(.5); if (w.tapped === w.i) this.dart(w); return; } const S = this.snd, at = this.act.at, P = this.pl.pos, good = w.good > 0, r = .9 + R() * .2, u = good ? 1.25 : 1; let c = null, n = 5; const o = this.E.cam.position, d = this.E.cam.getWorldDirection(this.dv_ ||= V(0, 0, 0)), q = at || V(o.x + d.x * .8, o.y + d.y * .8 - .2, o.z + d.z * .8);
    if (k === 'axe') { S.chop(this.act.l.startsWith('Chip')); c = this.act.l.startsWith('Chip') ? [.8, .9, 1] : [.60, .43, .26]; n = 9; this.pl.trauma = Math.max(this.pl.trauma, .2); }
    else if (k === 'tap') { S.tn(.08, 260 * r, 120, .34 * u, { type: 'triangle', rev: .3 }); S.nz(.05, 'bandpass', 1900 * r, 800, 1.3, .26 * u, { rev: .25 }); c = [.55, .42, .28]; n = 3; }
    else if (k === 'knife') { S.nz(.20, 'bandpass', 1500 * r, 2700, 1.2, .11 * u, { a: .05 }); if (!/dress the/i.test(this.act.l)) { c = [.72, .56, .36]; n = 3; } }
    else if (k === 'dig') { S.nz(.16, 'bandpass', 900 * r, 380, .8, .34 * u); S.nz(.22, 'bandpass', 2300, 1200, .7, .10 * u, { at: .10 }); S.tn(.09, 120, 60, .25); const sn = U.uSnow.value.x > .3; c = sn ? [.92, .95, 1] : [.22, .15, .09]; n = 10; }
    else if (k === 'wash') { S.splash(.22 * u); c = [1.1, 1.2, 1.3]; n = 5; }
    else if (k === 'rub') { S.nz(.26, 'bandpass', 1700 * r, 1200, .9, .10 * u, { a: .09 }); if (/Sweep|Clean out/.test(this.act.l)) { c = 'dust'; } }
    else if (k === 'crank') { for (let i = 0; i < 3; i++) S.nz(.03, 'bandpass', 2300 * r, 1500, 3, .14 * u, { at: i * .09 }); S.tn(.20, 95, 80, .10, { type: 'sawtooth', lp: 500, a: .04 }); }
    else if (k === 'haul') { S.nz(.24, 'bandpass', 700 * r, 460, 3, .16 * u, { a: .07 }); S.tn(.18, 175 * r, 140, .05, { type: 'sawtooth', lp: 800, a: .05 }); }
    else { S.nz(.10, 'bandpass', 2300 * r, 1500, .9, .12 * u); S.nz(.07, 'bandpass', 1300, 900, 1.2, .08, { at: .07 }); }
    if (c === 'dust') { const y = height(P.x, P.z); this.fx.burst(3, () => ({ k: 3, x: q.x + (R() - .5) * .5, y: Math.max(y, q.y - .5) + .06, z: q.z + (R() - .5) * .5, vx: (R() - .5) * .7, vy: .25 + R() * .3, vz: (R() - .5) * .7, s: .06, gs: .22, life: 1.2, r: .5, g: .43, b: .34, a: .20, dr: 1.2 })); }
    else if (c) { if (good) n = Math.round(n * 1.6); this.fx.burst(n, () => ({ k: k === 'wash' ? 4 : 2, x: q.x + (R() - .5) * .12, y: q.y + .04, z: q.z + (R() - .5) * .12, vx: -d.x * .9 + (R() - .5) * 2, vy: .9 + R() * 1.7, vz: -d.z * .9 + (R() - .5) * 2, s: .006 + R() * .011, life: .9, r: c[0], g: c[1], b: c[2], a: k === 'wash' ? .7 : 1, gr: 9, vr: k === 'wash' ? 0 : 9, dr: .1 })); }
    this.pl.kick = Math.min(this.pl.kick, -(k === 'axe' || k === 'dig' ? .016 : .006) * u);
  },
  flowTick(dt) { const f = this.flow; if (!f) return; const w = f.w; f.left -= dt; w.good = Math.max(0, w.good - dt * 2); w.bad = Math.max(0, w.bad - dt * 2); w.ph = clamp(.5 - f.left, -.6, 1); f.t = this.count('log'); if (f.q && this.pl.an <= 0) { this.splitLog(1); return; } if (f.left < -.55 || this.act || this.pl.tool !== 'axe' || f.left < 0 && !this.has('log') && !this.free) this.flow = null; },
  workTick(dt) { // every frame while something is being done
    this.flowTick(dt);
    const a = this.act, P = this.pl; if (P.wk && !a?.w?.mv) P.wk.on = Math.max(0, P.wk.on - dt * 5); if (!a?.w?.tool && this.wBack !== undefined && (this.wWait -= dt) < 0) { const b = this.wBack; this.wBack = undefined; if (P.next === undefined && ['axe', 'knife', 'shovel'].includes(P.tool) && b !== P.tool) P.equip(b); }
    if (!a) { P.stoop = 0; return; }
    const w = a.w, t0 = a.t; a.t -= dt; if (!P.ride && P.pos.distanceTo(a.p) > .5) { this.quit(); return; }
    if (w) { w.good = Math.max(0, (w.good || 0) - dt * 2); w.bad = Math.max(0, (w.bad || 0) - dt * 2);
      if (w.n) { w.ph += dt / w.per; if (w.ph >= .5 && w.done !== w.i) { w.done = w.i; this.stroke(w.k, w); } if (w.ph >= 1) { w.ph -= 1; w.i++; } const S = K[w.k]; if (w.tool && P.tool === w.tool && w.sw !== w.i && w.ph < .5) { const lead = w.per * (.5 - w.ph); if (lead <= S.per * .46 + .02) { w.sw = w.i; P.an = 0; P.swing(S.an, Math.max(.4, S.per * .96), () => { }); if (S.an !== 'tap') setTimeout(() => this.snd.whoosh(), 120); } } if (w.mv) { const q = P.wk ||= { on: 0 }; q.on = Math.min(1, q.on + dt * 6); q.mv = w.mv; q.ph = w.i + w.ph; } }
      if (a.h && w) { const k = Math.min(1, (t0 - Math.max(0, a.t)) / a.T); const d = Math.min(a.h - (w.hd || 0), a.h * k); if (d > 0) { w.hd = (w.hd || 0) + d; this.pass(d); if (this.act !== a) return; } } }
    if (a.t <= 0) { const q = w?.n ? Math.min(1, w.clean / Math.max(1, (w.done ?? 0) + 1)) : 0; if (a.h && (w?.hd || 0) < a.h - 1e-3) this.pass(a.h - (w?.hd || 0)); if (a.h) this.E.primeSky?.(); this.quit(1); a.f(q); if (w?.n && q >= .6 && !a.job) this.goodWork(a, q); if (w?.k === 'dig') this.tickDug(a); }
  },
  dart(w) { const a = w.aim ?? .5, s = a < .028 ? 50 : a < .055 ? 25 : a < .09 ? 20 : a < .14 ? 15 + (R() * 4 | 0) : a < .22 ? 7 + (R() * 7 | 0) : 1 + (R() * 5 | 0); (w.sc ||= []).push(s); w.aim = undefined; const at = this.act?.at, d = this.E.cam.getWorldDirection(V(0, 0, 0)); setTimeout(() => { if (at) { const m = this.dartM ||= (() => { const g = new THREE.CylinderGeometry(.0035, .0035, .13, 6).rotateX(Math.PI / 2).translate(0, 0, .06), f = new THREE.ConeGeometry(.016, .05, 3).rotateX(-Math.PI / 2).translate(0, 0, .135); return [g, f]; })(), q = new THREE.Group(), an = R() * 6.28, r = s === 50 ? .004 : s > 18 ? .02 + a * .6 : s > 6 ? .07 + R() * .06 : .15 + R() * .05; q.add(new THREE.Mesh(m[0], new THREE.MeshStandardMaterial({ color: 0x8a7a4a, metalness: .6, roughness: .4 })), new THREE.Mesh(m[1], new THREE.MeshStandardMaterial({ color: [0xa02818, 0x24582c, 0x2a3f7a][w.sc.length % 3], roughness: .8 }))); const rt = V(-d.z, 0, d.x).normalize(); q.position.copy(at).addScaledVector(rt, Math.cos(an) * r).add(V(0, Math.sin(an) * r, 0)); q.lookAt(q.position.clone().sub(d)); this.E.scene.add(q); setTimeout(() => this.E.scene.remove(q), 14000); } this.snd.nz(.05, 'lowpass', 1400, 300, 1, .4); if (s === 50) this.snd.note(); this.ui.flash(s === 50 ? 'Bullseye' : '' + s); }, 240); },
  darts() { if (this.act) return; this.begin({ l: 'Three darts', k: 'dart', t: 3.45, f: () => { const w = this.lastDarts, L = w?.sc || []; while (L.length < 3) L.push(1 + (R() * 8 | 0)); const n = L.reduce((a, b) => a + b, 0), M = this.places.mem, best = n > (M.dart3 || 0); if (best) M.dart3 = n; setTimeout(() => this.note(n >= 120 ? `${L.join(', ')}. That’s ${n}. Nobody saw it but the dog.` : best ? `${L.join(', ')}. ${n}. Your best yet.` : `${L.join(', ')}. ${n}. Your best is ${M.dart3}.`, best ? 'good' : ''), 500); this.s.mood = clamp(this.s.mood + (n >= 100 ? 6 : n >= 50 ? 3 : 1), 0, 100); } }); this.lastDarts = this.act?.w; },
  quit(ok) { this.act = null; this.pl.stoop = 0; if (!ok && this.tick) this.tick.helpT = 0; },
  goodWork(a, q) { // neat work on anything that is not a job
    this.s.mood = clamp(this.s.mood + 1.5, 0, 100); if (/dress the/i.test(a.l) && !this.free) { const k = ['venison', 'bearmeat', 'hare', 'game'].find(k => this.has(k)); if (k && q >= .75) { this.give(k, 1, true); this.note('Clean cuts. You get a bit more off him.', 'good'); } }
  },
  tickDug(a) { const T = this.tick; if (this.free || !T || T.away || T.helpK !== 'dig' || !(T.camD < 5) || R() > .30) return; const [k, t] = [['bait', 'Tick’s been digging too. He’s got you a grub.'], ['button', 'Tick digs up a button. He’d like you to have it.'], ['stone', 'Tick digs up a rock and stands over it.'], ['stick', 'Tick was digging for a stick. He got one.']][R() * 4 | 0]; this.give(k, 1, true); T.bond = clamp(T.bond + 1, 0, 100); setTimeout(() => this.note(t, 'good'), 1600); },
  // two halves of a log going their own ways
  halves(b, good) { for (const s of [-1, 1]) { const m = this.half.clone(); m.visible = true; m.scale.set(.62, 1, 1); m.position.set(b.x, b.y + .66, b.z); const a = this.pl.yaw; this.E.scene.add(m); (this.bits ||= []).push({ m, v: V(Math.cos(a) * s * (1.5 + R() * .7), 1.7 + R() * .7, -Math.sin(a) * s * (1.5 + R() * .7)), r: s * (5 + R() * 3), t: 0, a }); } if (good) this.pl.trauma = .36; },
  bitsTick(dt) { if (!this.bits?.length) return; this.bits = this.bits.filter(q => { q.t += dt; q.v.y -= 9.8 * dt; q.m.position.addScaledVector(q.v, dt); const y = height(q.m.position.x, q.m.position.z) + .10; if (q.m.position.y < y) { q.m.position.y = y; if (q.v.y < -1.2) this.snd.tn(.07, 240 + R() * 90, 130, .16, { type: 'triangle' }); q.v.y *= -.28; q.v.x *= .5; q.v.z *= .5; q.r *= .4; } q.m.rotateOnWorldAxis(V(Math.sin(q.a), 0, Math.cos(q.a)), -q.r * dt); if (q.t > 2.4) { const k = clamp(1 - (q.t - 2.4) * 3); q.m.scale.set(.62 * k, k, k); } if (q.t > 2.75) { this.E.scene.remove(q.m); return false; } return true; }); }
};
// bare hands: where the right and the left one go, for each motion. ph counts strokes
export function handPose(mv, ph, R_, L_) {
  const f = ph % 1, c = Math.cos(ph * 6.283), s = Math.sin(ph * 6.283), odd = Math.floor(ph) % 2, p = .5 - .5 * Math.cos(f * 6.283); R_.set(.13, -.24, -.52, -.10, .22, -.10); L_.set(-.14, -.26, -.50, -.10, -.22, .10);
  if (mv === 'rub') { R_.x += .055 * s; R_.y += .03 * c; R_.z -= .05 + .03 * c; R_.rz += .18 * s; L_.y -= .02; }
  else if (mv === 'haul') { const a = odd ? 1 - p : p, b = 1 - a; R_.z += -.13 * a + .09 * b; R_.y += .05 * a - .03 * b; R_.rx -= .3 * a; L_.z += -.13 * b + .09 * a; L_.y += .05 * b - .03 * a; L_.rx -= .3 * b; }
  else if (mv === 'crank') { R_.y += .085 * c + .03; R_.z += .075 * s; R_.rx -= .25 * s; L_.y -= .03; L_.z -= .03; }
  else if (mv === 'scoop') { const q = p; R_.y += -.07 * q + .02; R_.z -= .10 * q; R_.rx -= .55 * q; L_.y += -.07 * q + .02; L_.z -= .10 * q; L_.rx -= .55 * q; R_.x -= .04 * q; L_.x += .04 * q; }
  else { const A = odd ? R_ : L_, B = odd ? L_ : R_; A.z -= .13 * p; A.y += .03 * p - .05 * Math.sin(f * 12.6) * .3; A.rx -= .32 * p; B.y -= .03; A.rz += .12 * s; }
}
