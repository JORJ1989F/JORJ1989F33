// The weather has a plan. A pressure wave runs through the year and the sky does what the pressure says, so a falling needle means
// what it ought to mean, and what the almanac prints for next Thursday is what happens next Thursday. One number per game decides it all.
// Produced by Jack Orville Rose Jr
import { clamp, lerp, ss, noise, rng } from './util.js';
const KINDS = ['storm', 'rain', 'wet', 'fair', 'clear'];
// how much of each season is spent how. The same shares the game always had
const SHARE = [{ storm: .6, rain: 3, wet: 3, fair: 4, clear: 3 }, { storm: 1, rain: 1, wet: 1.3, fair: 5, clear: 5 }, { storm: .6, rain: 2.4, wet: 5, fair: 3, clear: 3 }, { storm: 1, rain: 3.4, wet: 3.7, fair: 3, clear: 3 }].map(o => { const t = KINDS.reduce((a, k) => a + o[k], 0); let s = 0; return KINDS.map(k => [k, s += o[k] / t]); });
const wave = t => noise(t / 3.1, 11.3) * .62 + noise(t / 1.15, 27.7) * .30 + noise(t / .42, 5.1) * .10;
let CDF = null; const rank = v => { CDF ||= Array.from({ length: 3000 }, (_, i) => wave(i * .373 + 1000)).sort((a, b) => a - b); let a = 0, b = CDF.length - 1; while (a < b) { const m = a + b >> 1; CDF[m] < v ? a = m + 1 : b = m; } return a / (CDF.length - 1); };
export class Plan {
  constructor(c) { this.c = c; this.seed = 1234; this.bz = {}; }
  set(seed) { this.seed = seed | 0; this.bz = {}; }
  get now() { return this.c.day + this.c.hour / 24; }
  // the big snows of one winter, in seasons: [from, to]
  snows(yr) { const sd = this.c.seasonDays, k = yr + ':' + sd; return this.bz[k] ||= (() => { const r = rng(this.seed * 31 + yr * 7919 + 17), n = sd >= 20 ? 3 : sd >= 8 ? 2 : 1, L = []; for (let i = 0; i < n; i++) { const w = .74 / n, a = 3.08 + w * (i + .12 + r() * .55), D = sd >= 20 ? 1.7 + r() * 2.3 : sd >= 8 ? 1.0 + r() * .6 : .7 + r() * .3; L.push([yr * 4 + a, yr * 4 + a + D / sd]); } return L; })(); }
  blow(s) { for (const [a, b] of this.snows(Math.floor(s / 4))) { const e = .9 / this.c.seasonDays; if (s > a - e && s < b + e * .5) return s < a ? ss(a - e, a, s) : s < b ? 1 : 1 - ss(b, b + e * .5, s); } return 0; }
  inside(s) { return this.snows(Math.floor(s / 4)).find(([a, b]) => s >= a && s < b); }
  q(t, s) { return clamp(rank(wave(t + (this.seed % 9973) * 3.7)) * (1 - .9 * this.blow(s))); } // 0 the bottom falls out, 1 as high as it goes
  wx(t, s) { // decided three hours at a time
    if (this.inside(s)) return 'blizzard'; const b = (Math.floor(t * 8) + .5) / 8, q = this.q(b, s + (b - t) / this.c.seasonDays), S = SHARE[Math.floor((((s % 4) + 4) % 4))]; for (const [k, e] of S) if (q <= e) { if (k !== 'wet') return k; const h = (b % 1) * 24; return h > 2 && h < 10 ? 'fog' : 'cloudy'; } return 'clear';
  }
  temp(t, s, cloud, wet, free) { const y = ((s % 4) + 4) % 4, h = (t % 1) * 24, mean = 4.5 + 16 * Math.sin((y - .25) / 4 * Math.PI * 2), diu = Math.sin((h - 9) / 24 * Math.PI * 2) * lerp(6.5, 2.2, clamp(cloud)); return mean + diu + noise(t * .7 + (this.seed % 997) * 1.37, 4) * 3.5 - wet * 2 - (free ? 0 : 5 * this.blow(s)); }
  inHg(t, s) { return 29.25 + 1.35 * rank(wave(t + (this.seed % 9973) * 3.7)) - 1.05 * this.blow(s); }
  // a kind start: the first morning is a fair one
  fresh() { for (let i = 0; i < 60; i++) { this.set(1 + Math.random() * 999999 | 0); const c = this.c, t = this.now; let ok = true; for (let h = 0; h < 9; h += 3) if (!['fair', 'clear'].includes(this.wx(t + h / 24, c.season + h / 24 / c.seasonDays))) ok = false; for (let d = 0; d < 1.6; d += .2) if (this.blow(c.season + d / c.seasonDays) > 0) ok = false; if (ok) return; } }
}
