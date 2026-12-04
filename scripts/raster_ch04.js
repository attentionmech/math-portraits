// Raster figures for Chapter 4: Mandelbrot and Julia sets, and the real bifurcation diagram.
// usage: node raster_ch04.js out.ppm W H mode cx cy halfWidth maxIter [cRe cIm]
//   mode = mandel | julia | bif
const fs = require('fs');
const [,, out, Ws, Hs, mode, cxs, cys, hws, mis, cre, cim, norms] = process.argv;
const NORM = +(norms || 70);
const W = +Ws, H = +Hs, cx = +cxs, cy = +cys, hw = +hws, MAXI = +mis;
const STOPS = [[0, [251, 248, 241]], [0.10, [238, 228, 202]], [0.30, [214, 170, 80]], [0.52, [210, 96, 63]],
               [0.76, [61, 74, 143]], [1, [26, 30, 44]]];
const INSIDE = [22, 25, 36];
function pal(t) {
  t = Math.max(0, Math.min(1, t));
  for (let i = 1; i < STOPS.length; i++) if (t <= STOPS[i][0]) {
    const [t0, a] = STOPS[i - 1], [t1, b] = STOPS[i], u = (t - t0) / (t1 - t0);
    return a.map((x, k) => x + (b[k] - x) * u);
  }
  return STOPS[STOPS.length - 1][1];
}
const buf = Buffer.alloc(W * H * 3);
const set = (px, py, c) => { const o = 3 * (py * W + px); buf[o] = c[0]; buf[o + 1] = c[1]; buf[o + 2] = c[2]; };
const hh = mode === 'bif' ? 2.15 : hw * H / W;   // bif: x runs over [-2.15, 2.15]
if (mode === 'bif') {
  // x axis: c from cx-hw to cx+hw ; y axis: orbit value x from cy-hh to cy+hh
  const dens = new Float64Array(W * H);
  for (let px = 0; px < W; px++) {
    const c = cx - hw + (px + 0.5) / W * 2 * hw; let x = 0;
    for (let i = 0; i < 2000; i++) x = x * x + c;
    for (let i = 0; i < MAXI; i++) {
      x = x * x + c; if (Math.abs(x) > 10) break;
      const py = Math.floor((cy + hh - x) / (2 * hh) * H);
      if (py >= 0 && py < H) dens[py * W + px] += 1;
    }
  }
  for (let py = 0; py < H; py++) for (let px = 0; px < W; px++) {
    const d = dens[py * W + px]; const t = d > 0 ? Math.min(1, 0.35 + 0.65 * Math.log(1 + d) / Math.log(1 + MAXI / 8)) : 0;
    set(px, py, t ? pal(0.55 + 0.45 * t) : [251, 248, 241]);
  }
} else {
  const jc = [+(cre || 0), +(cim || 0)];
  for (let py = 0; py < H; py++) for (let px = 0; px < W; px++) {
    const a = cx - hw + (px + 0.5) / W * 2 * hw, b = cy + hh - (py + 0.5) / H * 2 * hh;
    let zr, zi, cr, ci;
    if (mode === 'mandel') { zr = 0; zi = 0; cr = a; ci = b; } else { zr = a; zi = b; cr = jc[0]; ci = jc[1]; }
    let n = 0, r2 = zr * zr + zi * zi;
    while (n < MAXI && r2 < 65536) { const t = zr * zr - zi * zi + cr; zi = 2 * zr * zi + ci; zr = t; r2 = zr * zr + zi * zi; n++; }
    if (n >= MAXI) { set(px, py, INSIDE); continue; }
    const nu = n + 1 - Math.log2(Math.log2(r2) / 2);
    set(px, py, pal(Math.pow(Math.max(0, nu) / NORM, 0.55)));
  }
}
fs.writeFileSync(out, Buffer.concat([Buffer.from(`P6\n${W} ${H}\n255\n`), buf]));
