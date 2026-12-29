// Where things are in the valley. Data only: the ground, the woods and the map all read this.
// clr: no trees inside; gr: no grass inside; flat: ground levelled inside; r: how close counts as finding it
export const SITES = [
  { id: 'dam', n: 'Beaver dam', creek: 300, clr: 13, gr: 0, r: 20 },
  { id: 'canoe', n: 'Old canoe', shore: 1.72, clr: 5, gr: 2.2, r: 11 },
  { id: 'hut', n: 'Trapper’s cabin', x: -262, z: 150, rot: .6, clr: 8, gr: 4.2, flat: 5.5, r: 15 },
  { id: 'camp', n: 'Elk camp', x: -8, z: -300, rot: 2.2, clr: 9, gr: 4.5, flat: 6, r: 16 },
  { id: 'plane', n: 'Lost plane', x: 296, z: 268, rot: -.7, clr: 12, gr: 3, flat: 7, r: 24 },
  { id: 'lookout', n: 'Fire lookout', x: 436, z: 118, rot: .5, clr: 24, gr: 4.5, flat: 6, r: 20 },
  { id: 'spring', n: 'Hot spring', x: 300, z: -70, rot: 0, clr: 9, gr: 5.2, flat: 6, r: 15, pool: 3.1 },
  { id: 'falls', n: 'The falls', creek: 64, clr: 10, gr: 0, r: 26 },
  { id: 'mine', n: 'Old mine', x: -372, z: -322, rot: 0, clr: 8, gr: 5, flat: 5, r: 16 },
  { id: 'snag', n: 'Lightning tree', x: -64, z: -172, rot: 1, clr: 6, gr: 1.8, r: 15 },
  { id: 'den', n: 'Bear den', x: -404, z: -214, rot: 0, clr: 7, gr: 4, flat: 4, r: 14 },
  { id: 'antlers', n: 'Antler ground', x: 72, z: -236, rot: 0, clr: 9, gr: 6, r: 13 },
  { id: 'grave', n: 'A good dog', x: 122, z: 152, rot: 2.6, clr: 7, gr: 1.4, r: 10 },
  { id: 'cairn', n: 'Survey cairn', x: 150, z: 262, rot: 0, clr: 8, gr: 1.6, r: 12 },
  { id: 'truck', n: 'The truck', x: 462, z: 26, rot: 1.9, clr: 8, gr: 3.4, flat: 5, r: 18 },
  { id: 'donkey', n: 'Steam donkey', x: -176, z: 300, rot: .4, clr: 9, gr: 4, flat: 5, r: 17 },
  { id: 'glass', n: 'Black glass hill', x: -430, z: 72, rot: 0, clr: 9, gr: 3, r: 14 },
  { id: 'blind', n: 'Duck blind', shore: 2.72, clr: 7, gr: 2.4, r: 12 },
  // the bigger country: a dead town, a drowned wood, a burn, a gorge with somebody living behind it, and a radio on the north ridge
  { id: 'harrow', n: 'Harrow', x: 238, z: 46, rot: .5, clr: 40, gr: 0, flat: 32, blend: 24, r: 36, ext: 42, far: 260 },
  { id: 'bog', n: 'The drowned wood', x: -206, z: -190, rot: 0, clr: 38, gr: 0, r: 34, ext: 40, far: 230 },
  { id: 'burn', n: 'The burn', x: 372, z: -176, rot: .3, clr: 56, gr: 0, r: 46, ext: 58, far: 260 },
  { id: 'bridge', n: 'The rope bridge', x: -152, z: 377, rot: 0, clr: 15, gr: 0, r: 26, ext: 30, far: 260 },
  { id: 'tube', n: 'Lava tube', x: -304, z: 351, rot: 0, clr: 4, gr: 0, r: 15 },
  { id: 'back', n: 'The back door', x: -318, z: 452, rot: 2.4, clr: 8, gr: 4, flat: 4, r: 13 },
  { id: 'hollow', n: 'The Hollow', x: -214, z: 452, rot: 2.9, clr: 27, gr: 15, flat: 17, blend: 10, r: 30, ext: 30, far: 220 },
  { id: 'radio', n: 'Station 9', x: -398, z: -468, rot: .7, clr: 26, gr: 7, flat: 13, blend: 12, r: 28, ext: 24, far: 700 },
  // over the divide: the Swift River country. New places only ever go on the end of this list.
  { id: 'divide', n: 'The overlook', x: 656, z: 84, rot: 1.72, clr: 17, fan: 1, gr: 5, flat: 8, blend: 8, r: 18, ext: 20 },
  { id: 'road', n: 'Swift River Roadhouse', x: 716, z: 6, rot: 0, clr: 30, gr: 0, flat: 20, blend: 12, r: 28, ext: 28, far: 260 },
  { id: 'farm', n: 'The Tolliver place', x: 700, z: -230, rot: .3, clr: 34, gr: 0, flat: 26, blend: 18, r: 38, ext: 42, far: 280 },
  { id: 'grove', n: 'The old ones', x: 960, z: -120, rot: .4, clr: 9, gr: 0, flat: 8, blend: 10, r: 26, ext: 24, far: 230 },
  { id: 'thunder', n: 'Thunder Falls', river: [1222, -262], clr: 13, gr: 0, r: 32, ext: 34, far: 260 },
  { id: 'obs', n: 'The observatory', x: 1420, z: -372, rot: .5, clr: 26, gr: 0, flat: 13, blend: 17, r: 28, ext: 26, far: 520 },
  { id: 'loon', n: 'Camp Loon', x: 1078, z: 118, rot: 1.25, clr: 25, gr: 0, flat: 17, blend: 12, r: 34, ext: 74, far: 260 },
  { id: 'isle', n: 'Loon Island', x: 1222, z: 176, rot: .8, clr: 6, gr: 3.4, flat: 6, blend: 5, r: 20, ext: 20, far: 260 },
  { id: 'span', n: 'The covered bridge', river: [1184, 40], clr: 12, gr: 0, r: 18, ext: 18, far: 240 },
  { id: 'kettles', n: 'The Kettles', x: 1404, z: 62, rot: 0, clr: 44, gr: 0, flat: 34, blend: 20, r: 44, ext: 46, far: 280 },
  { id: 'mill', n: 'Swift River Mill', x: 905, z: 289, rot: .72, clr: 27, gr: 0, flat: 11, blend: 8, r: 30, ext: 30, far: 260 },
  { id: 'quarry', n: 'The quarry', x: 1352, z: 386, rot: 0, clr: 34, gr: 0, flat: 16, blend: 5, r: 36, ext: 38, far: 260 },
  { id: 'basket', n: 'The basket', river: [806, 356], clr: 11, gr: 0, r: 26, ext: 28, far: 240 },
  { id: 'bus', n: 'The school bus', x: 836, z: -330, rot: .9, clr: 10, gr: 5, flat: 7, blend: 7, r: 18, ext: 18 },
  { id: 'still', n: 'The still', x: 642, z: 262, rot: .6, clr: 7, gr: 4.4, flat: 5, blend: 6, r: 14 },
  { id: 'stonewood', n: 'The stone forest', x: 1440, z: 262, rot: 0, clr: 30, gr: 0, r: 30, ext: 34, far: 220 },
  { id: 'crossing', n: 'The log crossing', river: [1058, 202], clr: 7, gr: 0, r: 13, ext: 20 },
  { id: 'runoff', n: 'The runoff', x: 190, z: -262, rot: .5, clr: 60, gr: 0, r: 46, ext: 64, far: 330 }];
// what came out of the coal mine: ponds as the builder says them (x, z, radius) and as the world does, the heap, and the ditch from one to the next
const rw = (x, z) => [190 + x * Math.cos(.5) + z * Math.sin(.5), -262 - x * Math.sin(.5) + z * Math.cos(.5)];
export const RUN = { x: 190, z: -262, hx: 3, hz: -38, L: [[2, -13, 5.5], [-7, 2, 8], [8, 20, 11]], sh: [23.8, -1.9] }; RUN.pools = RUN.L.map(([x, z, r]) => { const [a, b] = rw(x, z); return { x: a, z: b, r, pool: r, run: 1 }; }); RUN.heap = rw(RUN.hx, RUN.hz); RUN.shack = rw(...RUN.sh); RUN.ditch = [[[3, -20.5], [2, -13]], [[2, -13], [-7, 2]], [[-7, 2], [8, 20]]].map(e => e.map(q => rw(...q)));
// the gorge: a crack in the south country, cut after everything else
export const GORGE = [[-540, 296], [-470, 306], [-400, 326], [-340, 344], [-300, 350], [-240, 358], [-190, 366], [-152, 377], [-110, 396], [-74, 422], [-44, 464], [-26, 540]];
export function gorge(x, z) { // [distance to the middle, how far along]
  if (z < 270 || x > 30) return null; let b = 1e9, bt = 0; for (let i = 0; i < GORGE.length - 1; i++) { const [ax, az] = GORGE[i], [bx, bz] = GORGE[i + 1], dx = bx - ax, dz = bz - az, t = Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz))), d = Math.hypot(x - ax - dx * t, z - az - dz * t); if (d < b) { b = d; bt = i + t; } } return b < 40 ? [b, bt] : null; }
// buildings in Harrow: x, z, width across the street, length along it, wall height, which side the door is on, kind
export const TOWN = [[-11, -11, 8, 8, 3.1, 1, 'store'], [-10.4, 0, 6.4, 6, 2.8, 1, 'assay'], [-11, 13, 7, 8, 2.7, 1, 'fallen'], [11.2, -9.5, 8, 11, 5.4, -1, 'hotel'], [10.4, 4, 6.5, 7, 2.9, -1, 'smithy'], [10.8, 15, 6.5, 6.5, 2.7, -1, 'house'], [0, -29, 7, 12, 3.8, 0, 'church']];
// ---- the far side, x 512 to 1536 -------------------------------------------------------------------------------
// the Swift: x, z, water level, half width, depth, how wide the banks are
export const RIVER = [[[1262, -540, 100, 4.6, 1.1, 14], [1284, -440, 96.5, 4.8, 1.2, 14], [1262, -350, 93.6, 5.0, 1.1, 13], [1236, -290, 92.4, 5.2, .9, 12], [1222, -262, 91.8, 5.4, .9, 12], [1212, -240, 71.6, 7.5, 2.4, 15], [1196, -196, 70.4, 6.0, 1.3, 19], [1166, -120, 69.2, 5.8, 1.2, 21], [1180, -40, 67.8, 6.0, 1.2, 21], [1184, 40, 66.3, 6.6, 1.3, 21], [1190, 92, 66.0, 7.0, 1.4, 21]],
  [[1112, 190, 66.0, 6.6, 1.2, 20], [1046, 206, 65.4, 6.0, 1.1, 20], [982, 214, 63.6, 5.8, 1.1, 19], [930, 236, 61.4, 5.6, 1.2, 18], [884, 274, 58.6, 5.4, 1.1, 16], [846, 312, 55.0, 5.0, 1.2, 12], [806, 356, 51.0, 4.8, 1.3, 9], [780, 420, 48.6, 5.0, 1.3, 9], [772, 480, 47.2, 5.2, 1.2, 10], [768, 540, 46.0, 5.4, 1.2, 12]]];
// bare granite: x, z, radius, height, stretch
export const DOMES = [[1420, -372, 80, 38, 1.0], [1340, -250, 44, 24, 1.3], [1486, -270, 50, 30, .8], [1120, -392, 58, 30, 1.2], [1010, -450, 46, 24, 1], [1470, -110, 40, 20, 1.2]];
// ground levelled for something: x, z, radius, height, how gently it ends
export const FLATS = [[704, -220, 70, 88, 60], [716, 14, 26, 74, 46], [1404, 62, 44, 74.5, 40], [1078, 118, 20, 69.4, 24], [1440, 262, 34, 79, 34]];
// roads on the far side, w is how much wider than a footpath
const road = (w, p) => Object.assign(p, { w });
export const ROADS = [road(1.1, [[270, 44], [330, 30], [396, 34], [462, 32], [508, 40], [560, 40], [604, 36], [660, 28], [716, 24], [790, 32], [860, 52], [930, 74], [1000, 96], [1050, 112], [1066, 136], [1062, 176], [1058, 206]]),
  road(.2, [[612, 38], [626, 54], [642, 70], [654, 78]]), road(.8, [[716, 24], [742, -30], [744, -90], [726, -150], [712, -196]]), road(.1, [[712, -240], [744, -290], [796, -322], [828, -326]]), road(.1, [[860, 52], [890, 0], [926, -60], [954, -108]]), road(0, [[966, -128], [1020, -170], [1090, -200], [1150, -214], [1190, -218]]),
  road(.4, [[1050, 112], [1080, 80], [1120, 52], [1160, 40], [1178, 40]]), road(.5, [[1190, 41], [1240, 40], [1300, 46], [1352, 56], [1372, 62]]), road(.2, [[1300, 46], [1330, 0], [1366, -70], [1392, -150], [1396, -230], [1388, -290], [1402, -340], [1414, -362]]),
  road(.6, [[1056, 206], [1040, 236], [990, 256], [950, 274], [912, 292]]), road(.1, [[902, 312], [870, 344], [836, 362], [822, 364]]), road(.1, [[790, 350], [760, 330], [736, 280], [722, 200], [714, 110], [714, 40]]), road(0, [[722, 214], [690, 236], [650, 256]]), road(.1, [[1404, 100], [1430, 160], [1444, 220], [1438, 262], [1410, 330], [1372, 376]])],
  // the railroad: x, z, how high the rails are
  RAIL = [[928, 300, 68], [958, 306, 69], [1000, 312, 71], [1050, 322, 73.5], [1100, 334, 75.5], [1150, 342, 77], [1200, 350, 78], [1250, 362, 79], [1300, 376, 80], [1344, 383, 81.6]], KETTLE = { x: 1404, z: 62, r: 40 },
  // floors, so that nothing grows up through them: place, then x0, x1, z0, z1
  FOOT = [['road', -6.2, 6.2, -9.9, -.2], ['road', -10.4, -8.8, -9.9, -8.2], ['farm', -17, -7, 1.4, 8.6], ['farm', 6.1, 15.9, -12.6, .6], ['farm', 1.6, 4.4, -17.2, -14.8], ['farm', -8.2, .2, -10.3, -3.7, 1], ['grove', -2, 2, -2, 2], ['grove', -18, -8, -2, 14, 1], ['obs', -4.7, 4.7, -4.7, 4.7], ['obs', -12.2, -7.8, -5.8, -.2], ['loon', -6.6, 6.6, -11.9, -1.9], ['loon', -14.1, -9.9, -5.6, -.4], ['loon', -15.1, -10.9, 2.4, 7.6], ['loon', 9.9, 14.1, -3.6, 1.6], ['isle', -2.9, .9, -3, 1], ['mill', -4.1, 4.1, -11.1, 2.1], ['mill', -11.3, -7.7, 1.3, 4.7], ['quarry', -21.5, -18.5, -6.5, -3.5], ['bus', -1.3, 1.3, -4.7, 5.4], ['still', -2.1, 2.1, -1.8, 1.6, 1]],
  // the wagon road over the top: x, z, height (0 = leave the ground as it is)
  PASS = [[506, 40, 37.2], [534, 42, 46.5], [566, 45, 58], [604, 38, 68], [648, 30, 73.6], [690, 24, 75.2], [712, 22, 75.2]],
  // and the footpath up to the overlook
  PASS2 = [[612, 38, 70], [626, 54, 76.5], [642, 70, 84], [656, 82, 90]],
  // hot water in the basin: x, z, radius, k: 0 boiling and blue, 1 right for a bath, 2 mud
  POOLS = [{ x: 1396, z: 52, r: 9.5, k: 0 }, { x: 1424, z: 86, r: 3.5, k: 1 }, { x: 1382, z: 86, r: 3.2, k: 2 }, { x: 1424, z: 62, r: 4.2, k: 0 }, { x: 1374, z: 44, r: 2.6, k: 2 }, { x: 1408, z: 98, r: 2.8, k: 0 }], GEYSER = { x: 1416, z: 40 },
  GULLY = [[1140, 430, 86], [1128, 380, 74], [1124, 336, 65.5], [1140, 296, 66.4], [1160, 262, 66]];
const BY = new Map(); export const site = id => { let s = BY.get(id); if (s === undefined) { s = SITES.find(s => s.id === id); if (s) BY.set(id, s); } return s; };
