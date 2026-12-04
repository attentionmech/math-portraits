// Raster figure for Chapter 3: the plane tiled by the 120 triangles of the icosahedral group,
// seen through stereographic projection.  Writes a binary PPM; figs_ch03.py converts it to PNG.
// Each point is coloured by which of the 120 triangles (vertex, edge-midpoint, face-centre) it lies in:
// the triangle is the intersection of the Voronoi cells of the nearest vertex, edge midpoint and face centre.
const fs = require('fs');
const [,, out, sizeArg, halfArg] = process.argv;
const N = parseInt(sizeArg || '1400'), HALF = parseFloat(halfArg || '3.2');
const phi = (1 + Math.sqrt(5)) / 2;
// Klein's vertices on the plane -> sphere
const toS = (x, y) => { const r2 = x * x + y * y; return [2 * x / (1 + r2), 2 * y / (1 + r2), (r2 - 1) / (r2 + 1)]; };
const V = [[0, 0, -1], [0, 0, 1]];
for (let k = 0; k < 5; k++) {
  const a = 2 * Math.PI * k / 5;
  V.push(toS(Math.cos(a) / phi, Math.sin(a) / phi));
  V.push(toS(-phi * Math.cos(a), -phi * Math.sin(a)));
}
const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const nrm = a => { const l = Math.hypot(...a); return a.map(x => x / l); };
const add = (...vs) => [0, 1, 2].map(i => vs.reduce((s, v) => s + v[i], 0));
let edge = 9; for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) edge = Math.min(edge, 1 - dot(V[i], V[j]));
const isE = (i, j) => Math.abs(1 - dot(V[i], V[j]) - edge) < 1e-6;
const M = [], F = [];
for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) if (isE(i, j)) {
  M.push(nrm(add(V[i], V[j])));
  for (let k = j + 1; k < 12; k++) if (isE(i, k) && isE(j, k)) F.push(nrm(add(V[i], V[j], V[k])));
}
if (M.length !== 30 || F.length !== 20) throw new Error('bad icosahedron');
const nearest = (P, S) => { let b = -9, bi = 0; for (let i = 0; i < S.length; i++) { const d = dot(P, S[i]); if (d > b) { b = d; bi = i; } } return S[bi]; };
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
const A = [42, 127, 135], B = [222, 186, 110];   // teal, gold
const buf = Buffer.alloc(N * N * 3);
for (let py = 0; py < N; py++) for (let px = 0; px < N; px++) {
  const x = (px + 0.5) / N * 2 * HALF - HALF, y = HALF - (py + 0.5) / N * 2 * HALF;
  const P = toS(x, y);
  const s = det(nearest(P, V), nearest(P, M), nearest(P, F));
  const c = s > 0 ? A : B, o = 3 * (py * N + px);
  buf[o] = c[0]; buf[o + 1] = c[1]; buf[o + 2] = c[2];
}
fs.writeFileSync(out, Buffer.concat([Buffer.from(`P6\n${N} ${N}\n255\n`), buf]));
