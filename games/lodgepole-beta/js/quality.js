// What the chosen graphics level turns on. Set once, before the world is built, because it decides which shaders and shapes are made.
// Produced by Jack Orville Rose Jr
export const Q = { tier: 'high', wear: 2, bevel: true, soft: true, para: true, under: 1, tree: 1, tex: 1 };
const L = {
  off:    { wear: 1, bevel: false, soft: true,  para: false, under: .30, tree: .8, tex: .5 },
  low:    { wear: 1, bevel: false, soft: false, para: false, under: .30, tree: .8, tex: .5 },
  medium: { wear: 2, bevel: true,  soft: true,  para: false, under: .60, tree: 1, tex: 1 },
  high:   { wear: 2, bevel: true,  soft: true,  para: true,  under: 1, tree: 1, tex: 1 },
  ultra:  { wear: 3, bevel: true,  soft: true,  para: true,  under: 1.5, tree: 1.15, tex: 1 },
};
export function choose(tier) { Object.assign(Q, L[tier] || L.high, { tier }); return Q; }
