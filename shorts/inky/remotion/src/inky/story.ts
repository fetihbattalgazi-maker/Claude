// Timeline of the Inky short: shots timed to the Turkish narration (timeline.json, written by ../../timeline.py),
// story positions (tank, lid, drain, pipe, sea, studio) and the camera grammar of the cartoon-3d-short skill:
// cuts on big reframes, smootherstep glides 18-40 f, every hold creeps in, 7-frame flip kicks on impacts.
import TL from "./timeline.json";

export const FPS = 30;
export const TOTAL = Math.round(TL.pic_end * FPS);
export type V3 = [number, number, number];
const L = TL.lines as unknown as Record<string, { t: number; d: number; text: string }>;
const WD = TL.words as unknown as Record<string, [string, number][]>;
/** time (s) of a word in a narration line (estimated from its position in the clip) */
export const W = (line: number, word: string) => {
  const w = WD[String(line)].find(([x]) => x.toLowerCase().startsWith(word.toLowerCase()));
  if (!w) throw new Error(`word ${word} not in line ${line}`);
  return w[1];
};
export const LT = (line: number) => L[String(line)].t;
export const LE = (line: number) => L[String(line)].t + L[String(line)].d;
export const F = (t: number) => Math.round(t * FPS);
export const SC = TL.scenes;

export const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
export const smooth = (x: number) => { const u = clamp01(x); return u * u * (3 - 2 * u); };
export const easeOut = (u: number) => 1 - (1 - clamp01(u)) ** 3;
export const ramp = (t: number, a: number, b: number) => clamp01((t - a) / (b - a));
export const lerp3 = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
export const add3 = (a: V3, b: V3): V3 => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];

// ---------------- places ----------------
export const TANK = { x0: -2.9, x1: -1.5, y0: 1.0, y1: 1.9, z0: -3.6, z1: -2.8 }; // Inky's tank (on a 1 m stand)
export const TANK_C: V3 = [-2.2, 1.45, -3.2];
export const DRAIN: V3 = [2.6, 0, -1.0];
export const DRAIN_R = 0.09;
export const PIPE_O: V3 = [0, 0, 300];   // pipe location origin (tube runs toward -z)
export const SEA_O: V3 = [0, 0, 600];    // sea location origin
export const STUDIO_O: V3 = [300, 0, 0]; // explainer set: a wall with a round hole at x = 0
export const HOLE: V3 = [300, 1.0, 0];
export const HOLE_R = 0.2;
/** crawl path on the hall floor: landing point in front of the tank -> the drain */
export const PATH: V3[] = [[-2.2, 0, -2.45], [-0.6, 0, -1.6], [1.2, 0, -1.15], [DRAIN[0] - 0.05, 0, DRAIN[2]]];
export const pathAt = (s: number): V3 => {
  const u = clamp01(s) * (PATH.length - 1), i = Math.min(PATH.length - 2, Math.floor(u));
  return lerp3(PATH[i], PATH[i + 1], u - i);
};

// ---------------- shots ----------------
export type Light = "night" | "day" | "dusk" | "pipe" | "sea" | "studio";
export type Loc = "hall" | "pipe" | "sea" | "studio";
export type ShotDef = { id: number; a: number; b: number; light: Light; loc: Loc };
const sPipe = F(W(6, "borunun") - 0.35), sSea = F(W(6, "sonunda") + 0.25);
const s4b = F(W(4, "yere") - 0.1), s5 = F(SC[4]);
export const SHOTS: ShotDef[] = [
  { id: 1, a: 0, b: F(SC[1]), light: "night", loc: "hall" },          // hook: crawling to the drain, slipping in
  { id: 2, a: F(SC[1]), b: F(SC[2]), light: "day", loc: "hall" },     // the aquarium, Inky in his tank
  { id: 3, a: F(SC[2]), b: F(SC[3]), light: "dusk", loc: "hall" },    // keeper leaves the lid ajar
  { id: 4, a: F(SC[3]), b: s5, light: "night", loc: "hall" },         // out through the gap, down the glass, across the floor
  { id: 5, a: s5, b: sPipe, light: "night", loc: "hall" },            // the drain
  { id: 6, a: sPipe, b: sSea, light: "pipe", loc: "pipe" },           // 50 m of pipe
  { id: 7, a: sSea, b: F(SC[5]), light: "sea", loc: "sea" },          // back in the ocean
  { id: 8, a: F(SC[5]), b: F(SC[6]), light: "night", loc: "hall" },   // how? (question)
  { id: 9, a: F(SC[6]), b: F(SC[7]), light: "night", loc: "hall" },   // no bones: x-ray
  { id: 10, a: F(SC[7]), b: F(LT(10) - 0.15), light: "studio", loc: "studio" }, // water balloon through a hole
  { id: 11, a: F(LT(10) - 0.15), b: F(SC[8]), light: "studio", loc: "studio" }, // the octopus follows its hard parts
  { id: 12, a: F(SC[8]), b: F(SC[9]), light: "day", loc: "hall" },    // morning: a wet trail
  { id: 13, a: F(SC[9]), b: TOTAL, light: "day", loc: "hall" },       // never came back
];
export const S4B = s4b;
export const XFADE: Record<number, number> = { 2: 0, 3: 8, 7: 0, 10: 8, 12: 8 };
export const FLASH_AT = [F(SC[1]), sSea];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];
export const layersAt = (f: number): { id: number; alpha: number }[] => {
  for (const s of SHOTS) {
    const x = XFADE[s.id];
    if (x && f >= s.a - x / 2 && f < s.a + x / 2) return [{ id: s.id - 1, alpha: 1 }, { id: s.id, alpha: (f - (s.a - x / 2) + 1) / (x + 1) }];
  }
  return [{ id: shotAt(f).id, alpha: 1 }];
};

// ---------------- story state ----------------
const t = (f: number) => f / FPS;
/** lid opening angle (rad, hinge at the back edge): wide open while the keeper works, then left just ajar */
export const lidAt = (f: number) => {
  const s = t(f);
  if (s < SC[2]) return 0;                    // shot 2: closed (daytime)
  if (s < SC[3]) return 0.95 + (0.16 - 0.95) * smooth(ramp(s, W(3, "kapağını") - 0.2, W(3, "aralık") + 0.2));
  return 0.16;                                // ajar from then on (the morning finds it like that)
};
export type OctoState = { pos: V3; scale: number; phase: number; squeeze: number; expr: string; look: number; xray: number;
  wave: number; swim: number; sink: number; lean: number; visible: boolean; inTank: boolean; blink: number };
const blinkAt = (s: number, seed = 0) => { const k = (s * 0.71 + seed) % 1.9; return k < 0.12 ? 1 : 0; };
export const inkyAt = (id: number, f: number): OctoState => {
  const s = t(f);
  const base: OctoState = { pos: [0, 0, 0], scale: 0.42, phase: (s * 1.6) % 1, squeeze: 0, expr: "smile", look: 0, xray: 0,
    wave: 0, swim: 0, sink: 0, lean: 0, visible: true, inTank: false, blink: blinkAt(s) };
  switch (id) {
    case 1: { // hook: last metres to the drain, then down it
      const k = ramp(s, 0, W(1, "giderden") + 0.1);
      const p = pathAt(0.55 + 0.45 * k);
      const sink = smooth(ramp(s, W(1, "giderden") + 0.2, W(1, "kaçtı") + 0.25));
      return { ...base, pos: [p[0], -0.75 * sink, p[2]], squeeze: Math.min(1, sink * 1.6), sink, expr: sink > 0 ? "grin" : "smile",
        phase: (s * 2.2) % 1 };
    }
    case 2: return { ...base, pos: [TANK_C[0], TANK.y0 + 0.08, TANK_C[2]], scale: 0.3, inTank: true, phase: (s * 0.4) % 1,
      wave: smooth(ramp(s, W(2, "Adı") - 0.2, W(2, "Adı") + 0.3)) * (1 - smooth(ramp(s, W(2, "Ulusal"), W(2, "Ulusal") + 0.6))),
      expr: s > W(2, "Adı") - 0.2 ? "grin" : "smile" };
    case 3: return { ...base, pos: [TANK_C[0] + 0.1, TANK.y0 + 0.08, TANK_C[2]], scale: 0.3, inTank: true, phase: (s * 0.4) % 1,
      look: s > W(3, "aralık") ? -1 : 0, expr: s > W(3, "Sadece") ? "smile" : "neutral" };
    case 4: {
      const out = ramp(s, SC[3] + 0.1, W(4, "yere") - 0.3);           // up through the gap
      const down = smooth(ramp(s, W(4, "yere") - 0.1, W(4, "odanın") - 0.2)); // slide down the front glass
      const crawl = ramp(s, W(4, "odanın") - 0.2, SC[4]);
      if (s < W(4, "yere") - 0.1) {
        const y = TANK.y0 + 0.35 + (TANK.y1 - TANK.y0 - 0.1) * smooth(out);
        return { ...base, pos: [TANK_C[0], y, TANK.z1 - 0.25 * smooth(out)], scale: 0.3 + 0.12 * smooth(out),
          squeeze: 0.85 * Math.sin(Math.PI * clamp01(out * 1.1)), expr: out > 0.85 ? "grin" : "nervous", inTank: out < 0.5, phase: (s * 2) % 1 };
      }
      if (crawl <= 0) return { ...base, pos: [TANK_C[0], TANK.y1 - (TANK.y1 - 0.0) * down, TANK.z1 + 0.06], expr: "shock", squeeze: 0.2, phase: 0.25 };
      const p = pathAt(0.55 * crawl);
      return { ...base, pos: p, expr: "smile", phase: (s * 2) % 1 };
    }
    case 5: {
      const crawl = ramp(s, SC[4], W(5, "gider") + 0.1);
      const p = pathAt(0.55 + 0.45 * crawl);
      const sink = smooth(ramp(s, W(5, "içine") - 0.15, W(5, "süzüldü") + 0.5));
      return { ...base, pos: [p[0], -0.75 * sink, p[2]], squeeze: Math.min(1, sink * 1.6), sink,
        look: crawl >= 1 && sink === 0 ? 0.6 : 0, expr: crawl >= 1 ? (sink > 0 ? "grin" : "smile_closed") : "smile", phase: (s * 2) % 1 };
    }
    case 6: { // sliding down the pipe toward the light
      const k = ramp(s, SHOTS[5].a / FPS, SHOTS[5].b / FPS);
      return { ...base, pos: [PIPE_O[0], PIPE_O[1] - 0.3, PIPE_O[2] - 2 - 30 * k * k], scale: 0.24, squeeze: 0.35, expr: "laugh", phase: (s * 3) % 1 };
    }
    case 7: { // out of the outlet, swimming up and away
      const k = ramp(s, SHOTS[6].a / FPS, SC[5]);
      return { ...base, pos: add3(SEA_O, [0.6 * k, 0.25 + 1.6 * easeOut(k), -1.5 - 1.2 * k]), scale: 0.36, swim: 1, expr: "grin", phase: (s * 1.2) % 1, lean: -0.15 };
    }
    case 8: return { ...base, pos: [DRAIN[0] - 0.55, 0, DRAIN[2] + 0.05], expr: s > W(7, "nasıl") - 0.3 ? "nervous" : "neutral", look: s < W(7, "delikten") ? 0.8 : 0,
      phase: (s * 0.5) % 1 };
    case 9: {
      const x = s > W(8, "kemiği") - 0.15 ? 1 : 0;
      const wob = 0.25 * Math.max(0, Math.sin((s - SC[6]) * 5)) * (1 - x);
      return { ...base, pos: [DRAIN[0] - 0.55, 0, DRAIN[2] + 0.05], xray: x, squeeze: wob, expr: x ? "neutral" : "smile", phase: (s * 0.6) % 1 };
    }
    case 11: { // x-ray octopus flows through the hole in the wall, hard parts first
      const k = ramp(s, LT(10) + 0.2, W(10, "arkasından") + 0.6);
      const x = HOLE[0] - 0.9 + 1.8 * smooth(k);
      const near = 1 - clamp01(Math.abs(x - HOLE[0]) / 0.35);
      return { ...base, pos: [x, HOLE[1] - 0.52 * 0.25 / 0.42 * 0.95, HOLE[2]], scale: 0.25, xray: 1, squeeze: 0.25 + 0.75 * near, swim: 0.6,
        expr: "smile_closed", phase: (s * 2) % 1 };
    }
    default: return { ...base, visible: false };
  }
};
/** the "?" above Inky in the question shot: pop scale 0..1 */
export const questionAt = (f: number) => { const s = t(f); return s < W(7, "nasıl") - 0.2 ? 0 : easeOut(ramp(s, W(7, "nasıl") - 0.2, W(7, "nasıl") + 0.15)) * (1 + 0.15 * Math.sin(Math.PI * ramp(s, W(7, "nasıl") + 0.15, W(7, "nasıl") + 0.45))); };
/** water balloon progress through the hole (shot 10) */
export const balloonAt = (f: number) => smooth(ramp(t(f), W(9, "Sıktığında") - 0.2, W(9, "akar") + 0.1));
/** keeper in shot 3: on screen until he walks off */
export const keeperAt = (f: number) => {
  const s = t(f);
  const walk = ramp(s, W(3, "aralık") + 0.4, W(3, "Sadece") + 0.6);
  return { x: TANK.x0 - 0.45 - 2.8 * walk, z: TANK.z1 + 0.25 + 0.6 * walk, phase: (s * 1.6) % 1, walking: walk > 0 && walk < 1, visible: walk < 1 };
};

// ---------------- camera ----------------
export type Cam = { pos: V3; look: V3; fov: number; roll: number };
type Shot = Partial<Cam> & { pos: V3; look: V3 };
type Key = { f: number; dur?: number; cut?: boolean; s: (f: number) => Shot };
export const glide = (u: number) => { const x = clamp01(u); return x * x * x * (x * (6 * x - 15) + 10); };
const mixC = (a: Cam, b: Cam, k: number): Cam => ({ pos: lerp3(a.pos, b.pos, k), look: lerp3(a.look, b.look, k), fov: a.fov + (b.fov - a.fov) * k, roll: a.roll + (b.roll - a.roll) * k });
const full = (c: Shot): Cam => ({ fov: 40, roll: 0, ...c });
const run = (keys: Key[], f: number) => {
  let cur = full(keys[0].s(f));
  for (let i = 1; i < keys.length; i++) {
    const k = keys[i];
    if (f < k.f) break;
    cur = k.cut ? full(k.s(f)) : mixC(cur, full(k.s(f)), glide((f - k.f) / (k.dur ?? 24)));
  }
  return cur;
};
/** push-in factor since f0 (every hold creeps in) */
const pushK = (f: number, f0: number, rate = 0.0025) => Math.exp(-rate * Math.max(0, f - f0));
const dolly = (pos: V3, look: V3, k: number, rest: Partial<Cam> = {}): Shot => ({ pos: lerp3(look, pos, k), look, ...rest });
const inky = (id: number, f: number) => inkyAt(id, f).pos;
const g = (f: number) => F(f); // seconds -> frame, for readability below

const CAMS: Record<number, Key[]> = {
  1: [
    { f: 0, s: (f) => { const p = inky(1, f); return dolly(add3(p, [-1.2, 0.55, 1.7]), add3(p, [0.28, 0.3, -0.15]), pushK(f, 0, 0.003), { fov: 38, roll: -0.04 }); } },
    { f: g(W(1, "giderden") - 0.15), cut: true, s: (f) => dolly(add3(DRAIN, [0.55, 0.95, 0.85]), add3(DRAIN, [-0.05, 0.05, 0]), pushK(f, g(W(1, "giderden")), 0.004), { fov: 36, roll: 0.05 }) },
  ],
  2: [
    { f: g(SC[1]), s: (f) => dolly([5.6, 2.9, 5.2], [-0.6, 1.2, -3.0], pushK(f, g(SC[1]), 0.002), { fov: 46 }) },
    { f: g(W(2, "Adı") - 0.25), cut: true, s: (f) => dolly([-1.85, 1.55, -0.85], [-2.2, 1.4, -3.2], pushK(f, g(W(2, "Adı")), 0.0025), { fov: 38, roll: 0.03 }) },
    { f: g(W(2, "Ulusal") - 0.3), dur: 30, s: (f) => dolly([-0.6, 1.9, -0.3], [-2.0, 1.35, -3.1], pushK(f, g(W(2, "Ulusal")), 0.002), { fov: 44, roll: -0.02 }) },
  ],
  3: [
    { f: g(SC[2]), s: (f) => dolly([-0.4, 1.75, 0.2], [-2.6, 1.4, -2.9], pushK(f, g(SC[2]), 0.0025), { fov: 44 }) },
    { f: g(W(3, "Sadece") - 0.2), cut: true, s: (f) => dolly([-1.55, 2.3, -1.15], [-2.2, 1.6, -2.9], pushK(f, g(W(3, "Sadece")), 0.004), { fov: 42, roll: 0.04 }) },
  ],
  4: [
    { f: g(SC[3]), s: (f) => dolly([-1.55, 2.45, -1.75], [-2.2, 1.85, -3.0], pushK(f, g(SC[3]), 0.003), { fov: 38, roll: -0.03 }) },
    { f: S4B, cut: true, s: (f) => dolly([0.3, 1.0, 0.9], [-2.0, 0.85, -2.7], pushK(f, S4B, 0.0025), { fov: 42, roll: 0.04 }) },
    { f: g(W(4, "odanın") - 0.25), cut: true, s: (f) => { const p = inky(4, f); return { pos: add3(p, [1.0, 0.42, 1.65]), look: add3(p, [-0.15, 0.3, 0]), fov: 40, roll: -0.04 }; } },
  ],
  5: [
    { f: g(SC[4]), s: (f) => { const p = inky(5, Math.min(f, g(W(5, "gider")))); return dolly(add3(p, [0.9, 0.42, 1.5]), add3(p, [0.2, 0.3, 0]), pushK(f, g(SC[4]), 0.002), { fov: 40, roll: 0.03 }); } },
    { f: g(W(5, "on") - 0.15), cut: true, s: (f) => dolly(add3(DRAIN, [0.2, 1.15, 0.75]), add3(DRAIN, [-0.15, 0.1, 0]), pushK(f, g(W(5, "on")), 0.003), { fov: 36, roll: -0.03 }) },
  ],
  6: [{ f: 0, s: (f) => { const p = inky(6, f); return { pos: [PIPE_O[0], PIPE_O[1] - 0.05, p[2] + 1.0], look: [PIPE_O[0], PIPE_O[1] - 0.22, p[2] - 2.5], fov: 50, roll: 0.06 * Math.sin(f * 0.15) }; } }],
  7: [{ f: 0, s: (f) => { const p = inky(7, f); return dolly(add3(p, [1.3, 0.1, 2.3]), add3(p, [-0.1, 0.35, 0]), pushK(f, SHOTS[6].a, 0.002), { fov: 44, roll: -0.04 }); } }],
  8: [
    { f: g(SC[5]), s: (f) => dolly(add3(DRAIN, [0.3, 0.6, 2.1]), add3(DRAIN, [-0.3, 0.38, 0]), pushK(f, g(SC[5]), 0.0025), { fov: 40 }) },
    { f: g(W(7, "küçük") - 0.25), dur: 24, s: (f) => dolly(add3(DRAIN, [0.45, 0.55, 1.35]), add3(DRAIN, [-0.22, 0.22, 0]), pushK(f, g(W(7, "küçük")), 0.003), { fov: 38, roll: 0.05 }) },
  ],
  9: [
    { f: g(SC[6]), s: (f) => dolly(add3(DRAIN, [-0.5, 0.55, 1.45]), add3(DRAIN, [-0.55, 0.45, 0.05]), pushK(f, g(SC[6]), 0.0025), { fov: 40 }) },
    { f: g(W(8, "gagası") - 0.3), dur: 26, s: (f) => dolly(add3(DRAIN, [-0.5, 0.35, 0.8]), add3(DRAIN, [-0.55, 0.33, 0.05]), pushK(f, g(W(8, "gagası")), 0.003), { fov: 36, roll: 0.04 }) },
    { f: g(W(8, "beynini") - 0.3), dur: 26, s: (f) => dolly(add3(DRAIN, [-0.5, 0.6, 0.8]), add3(DRAIN, [-0.55, 0.52, 0.05]), pushK(f, g(W(8, "beynini")), 0.003), { fov: 36, roll: -0.04 }) },
  ],
  10: [{ f: g(SC[7]), s: (f) => dolly(add3(HOLE, [0.7, 0.12, 1.05]), add3(HOLE, [0.05, -0.05, 0]), pushK(f, g(SC[7]), 0.002), { fov: 40, roll: 0.03 }) }],
  11: [{ f: 0, s: (f) => dolly(add3(HOLE, [-0.6, 0.12, 1.1]), add3(HOLE, [0.1, -0.08, 0]), pushK(f, SHOTS[10].a, 0.002), { fov: 40, roll: -0.03 }) }],
  12: [{ f: g(SC[8]), s: (f) => dolly([3.6, 2.7, 3.0], [0.1, 0.25, -1.7], pushK(f, g(SC[8]), 0.002), { fov: 44 }) }],
  13: [
    { f: g(SC[9]), s: (f) => dolly([-2.0, 1.55, -1.25], [-2.2, 1.45, -3.2], pushK(f, g(SC[9]), 0.0025), { fov: 40 }) },
    { f: g(W(12, "mesaj") - 0.45), cut: true, s: (f) => dolly(add3(DRAIN, [0.05, 1.0, 0.4]), add3(DRAIN, [0, 0, 0]), pushK(f, g(W(12, "mesaj") - 0.25), 0.004), { fov: 38, roll: 0.03 }) },
  ],
};
// impact kicks: the image offset flips sign every frame and decays over 7 f
const KICKS: [number, number][] = [[W(4, "kaydı"), 0.8], [W(5, "süzüldü"), 0.6], [W(6, "okyanustaydı") - 0.6, 0.7], [W(1, "kaçtı"), 0.6]];
export const kickAt = (s: number) => {
  let a = 0;
  for (const [t0, gk] of KICKS) { const n = Math.floor((s - t0) * FPS + 1e-6); if (n >= 0 && n < 7) a += gk * (n % 2 ? -1 : 1) * (1 - n / 7) ** 1.5; }
  return a;
};
export const camAt = (id: number, f: number): Cam => {
  const c = run(CAMS[id], f), a = kickAt(t(f));
  if (!a) return c;
  const d: V3 = [c.look[0] - c.pos[0], c.look[1] - c.pos[1], c.look[2] - c.pos[2]];
  const len = Math.hypot(...d), h = Math.hypot(d[0], d[2]) || 1, m = (3 / 640) * Math.tan((c.fov * Math.PI) / 360) * len * a;
  return { ...c, look: [c.look[0] - (d[2] / h) * m, c.look[1] + 0.6 * m, c.look[2] + (d[0] / h) * m], roll: c.roll + a * 0.004 };
};

// ---------------- lens ----------------
export type Dof = { f: number; dur?: number; cInf: number; focus?: (f: number) => V3 };
const eyesOf = (id: number, dy = 0.3) => (f: number): V3 => add3(inky(id, f), [0, dy, 0]);
export const DOF: Dof[] = [
  { f: 0, cInf: 13, focus: eyesOf(1, 0.25) },
  { f: g(W(1, "giderden") - 0.15), cInf: 10, focus: () => DRAIN },
  { f: g(SC[1]), cInf: 0 },
  { f: g(W(2, "Adı") - 0.25), cInf: 12, focus: () => add3(TANK_C, [0, -0.1, 0]) },
  { f: g(SC[2]), cInf: 8 },
  { f: g(W(3, "Sadece") - 0.2), cInf: 8, focus: () => [TANK_C[0], TANK.y1 + 0.03, TANK.z1] },
  { f: g(SC[3]), cInf: 10, focus: () => [TANK_C[0], TANK.y1, TANK.z1] },
  { f: S4B, cInf: 0 },
  { f: g(W(4, "odanın") - 0.25), cInf: 10, focus: eyesOf(4) },
  { f: g(SC[4]), cInf: 10, focus: eyesOf(5) },
  { f: g(W(5, "on") - 0.15), cInf: 9, focus: () => DRAIN },
  { f: SHOTS[5].a, cInf: 0 },
  { f: SHOTS[6].a, cInf: 6 },
  { f: g(SC[5]), cInf: 12, focus: eyesOf(8, 0.35) },
  { f: g(SC[6]), cInf: 12, focus: eyesOf(9, 0.4) },
  { f: g(SC[7]), cInf: 8, focus: () => HOLE },
  { f: g(SC[8]), cInf: 0 },
  { f: g(SC[9]), cInf: 12, focus: () => TANK_C },
  { f: g(W(12, "mesaj") - 0.45), cInf: 8, focus: () => DRAIN },
];
export const dofAt = (f: number) => {
  let i = 0; while (i + 1 < DOF.length && f >= DOF[i + 1].f) i++;
  const d = DOF[i], p = DOF[Math.max(0, i - 1)], k = d.dur ? Math.min(1, (f - d.f) / d.dur) : 1;
  return { cInf: p.cInf + (d.cInf - p.cInf) * k, focus: d.focus };
};
