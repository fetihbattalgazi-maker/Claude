// Our own cast for the Inky short: Inky the octopus (front card, crawl cycle, squeeze, x-ray), the keeper (bodyFront
// from toon.ts), background fish and 2D effects. Every drawing is a Canvas2D card (600 x 1000 design units for
// characters, soles at y = 975) shown as a lit billboard (cardShade) on the NOINK layer, like the bridge short.
import * as THREE from "three";
import { Pen, INK, bodyFront, faceFront, blobPts, thickAngle, mix, shade, Outfit, Expr } from "./toon";
import { cardShade, blobMaterial } from "./cardshade";
import { NOINK } from "./ink";

type P2 = [number, number];
export const SU = 0.00216; // metres per design unit (1000 units = 2.16 m)
const LIGHT = (-120 * Math.PI) / 180; // canvas angle the key light comes FROM (upper left)

// ---------------- texture cache ----------------
const cache = new Map<string, THREE.CanvasTexture>();
export const cardTex = (key: string, w: number, h: number, k: number, draw: (p: Pen) => void) => {
  let t = cache.get(key);
  if (!t) {
    const cv = document.createElement("canvas");
    cv.width = Math.round(w * k); cv.height = Math.round(h * k);
    const g = cv.getContext("2d")!;
    g.scale(k, k);
    draw(new Pen(g));
    t = new THREE.CanvasTexture(cv);
    t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    cache.set(key, t);
    if (cache.size > 400) { const first = cache.keys().next().value as string; cache.get(first)!.dispose(); cache.delete(first); }
  }
  return t;
};

// ---------------- Inky ----------------
const BODY = "#e8673a", BODY_SH = "#b44a33", UNDER = "#f7b38c", SUCK = "#fde0c8", SPOT = "#c9502f";
const XB = "#8fd3f0", XB_SH = "#5aa6cf", XU = "#c3ecfb", GLOW = "#ffd23f";
export type OctoOpts = {
  phase?: number;   // crawl cycle 0..1
  squeeze?: number; // 0 normal .. 1 squeezed thin (arms gathered, mantle narrow and tall)
  expr?: Expr; look?: number; blink?: number;
  xray?: number;    // 0 normal, 1 x-ray (pale blue body, beak + brain capsule glowing)
  wave?: number;    // one front arm raised (0..1)
  lean?: number;    // mantle lean in radians
  swim?: number;    // 0 crawl pose .. 1 swimming pose (arms trailing behind, i.e. down)
};
const bez3 = (a: P2, b: P2, c: P2, d: P2, t: number): P2 => {
  const s = 1 - t;
  return [s * s * s * a[0] + 3 * s * s * t * b[0] + 3 * s * t * t * c[0] + t * t * t * d[0],
    s * s * s * a[1] + 3 * s * s * t * b[1] + 3 * s * t * t * c[1] + t * t * t * d[1]];
};
/** tapered arm polygon around a centreline */
const armPoly = (c: P2[], w0: number, w1: number): P2[] => {
  const L: P2[] = [], R: P2[] = [];
  c.forEach((q, i) => {
    const a = c[Math.max(0, i - 1)], b = c[Math.min(c.length - 1, i + 1)];
    let nx = b[1] - a[1], ny = a[0] - b[0]; const l = Math.hypot(nx, ny) || 1; nx /= l; ny /= l;
    const t = i / (c.length - 1), w = (w0 * (1 - t) + w1 * t) / 2;
    L.push([q[0] + nx * w, q[1] + ny * w]); R.push([q[0] - nx * w, q[1] - ny * w]);
  });
  const tip = c[c.length - 1];
  return [...L, tip, ...R.reverse()];
};

export const drawOcto = (p: Pen, o: OctoOpts) => {
  const { phase = 0, squeeze = 0, expr = "smile", look = 0, blink = 0, xray = 0, wave = 0, lean = 0, swim = 0 } = o;
  const X = xray > 0.5;
  const body = X ? XB : BODY, bodySh = X ? XB_SH : BODY_SH, under = X ? XU : UNDER;
  const sq = squeeze, two = Math.PI * 2;
  const sx = 1 - 0.45 * sq, sy = 1 + 0.25 * sq;
  const bob = 10 * Math.sin(two * phase * 2) * (1 - swim);
  const baseY = 650 + bob - 60 * swim, baseX = 300;
  // ---- arms: back four first (darker), then mantle, then the front four ----
  const arm = (i: number, front: boolean) => {
    const s = ((i - 1.5) / 1.5) * (front ? 1 : 0.8) * (1 - 0.85 * sq);
    const dir = Math.sign(s) || (i % 2 ? 1 : -1);
    const ph = two * phase + i * 1.7 + (front ? 0 : 0.8);
    const root: P2 = [baseX + s * 45 * sx, baseY + (front ? 25 : 5)];
    let foot: P2 = [baseX + s * (185 - 40 * swim), 955 - (front ? 0 : 18) - 14 * Math.max(0, Math.sin(ph))];
    let tip: P2 = [foot[0] + dir * (55 + 12 * Math.sin(ph)), foot[1] - 55 - 20 * Math.cos(ph)];
    if (swim > 0) { // arms trail down and together, gently waving
      foot = [foot[0] * (1 - swim) + (baseX + s * 70 + 25 * Math.sin(ph)) * swim, foot[1] * (1 - swim) + 970 * swim];
      tip = [tip[0] * (1 - swim) + (foot[0] + dir * 25) * swim, tip[1] * (1 - swim) + (990 + 10 * Math.sin(ph)) * swim];
    }
    if (front && i === 3 && wave > 0) { // raised greeting arm
      foot = [foot[0] * (1 - wave) + (baseX + 210) * wave, foot[1] * (1 - wave) + (baseY - 60) * wave];
      tip = [tip[0] * (1 - wave) + (baseX + 250 + 25 * Math.sin(ph * 2)) * wave, tip[1] * (1 - wave) + (baseY - 180) * wave];
    }
    const c1: P2 = [root[0] + s * 20, root[1] + 120], c2: P2 = [foot[0] - dir * 40, foot[1] + 5];
    const pts: P2[] = [];
    for (let k = 0; k <= 26; k++) {
      const t = k / 26;
      const [x, y] = bez3(root, c1, c2, foot, Math.min(1, t * 1.25));
      if (t <= 0.8) pts.push([x + 10 * Math.sin(ph + t * 6) * t, y]);
      else { const u = (t - 0.8) / 0.2; pts.push([foot[0] + (tip[0] - foot[0]) * u + 6 * dir * Math.sin(u * 3), foot[1] + (tip[1] - foot[1]) * u * u]); }
    }
    const w0 = (front ? 46 : 40) * (1 - 0.3 * sq);
    p.poly(armPoly(pts, w0, 5), front ? body : shade(body, 0.82), 9);
    if (front) {
      // pale underside strip + suckers along the inner edge
      for (let k = 6; k < 25; k += 2) {
        const t = k / 26, [x, y] = pts[k], r = 7.5 * (1 - t) + 2.5;
        p.ell(x - dir * 0.18 * w0 * (1 - t), y + 0.22 * w0 * (1 - t), r, r * 0.85, X ? XU : SUCK, 2.5);
      }
    }
  };
  for (const i of [0, 1, 2, 3]) arm(i, false);
  // ---- mantle (bean, egg-shaped, leaning back a little) ----
  const a = 150 * sx, b = 175 * sy;
  const cx = baseX + 40 * Math.sin(lean), cy = baseY - b * 0.92;
  const mant = blobPts(cx, cy, { a, b, nTop: 2.0, nBot: 2.5, egg: 0.16, asym: 0.04, rot: lean - 0.06, noise: 0.006, seed: 7 });
  p.shadedFill(mant, body, bodySh, LIGHT, Math.max(a, b), 0.45, 0.95, 1.25);
  if (!X) for (const [dx, dy, r] of [[-60, -80, 14], [30, -110, 10], [75, -40, 12], [-20, -20, 9], [55, 20, 8], [-80, 10, 10]] as [number, number, number][])
    p.ell(cx + dx * sx, cy + dy * sy, r * sx, r * 0.8, SPOT, 0);
  // x-ray: the only hard parts glow (brain capsule between the eyes, beak at the arm root)
  if (X) {
    const by = cy + 0.1 * b;
    for (const [r, al] of [[70, 0.18], [52, 0.3]] as [number, number][]) { p.g.globalAlpha = al; p.ell(cx, by - 10, r * 1.3, r, GLOW, 0); }
    p.g.globalAlpha = 1;
    p.ell(cx, by - 10, 48, 34, "#ffe78a", 7);
    p.ell(cx, by - 14, 30, 18, "#fff3c4", 0);
  }
  p.inkRing(mant, 11, thickAngle(LIGHT), 0.45);
  // face sits low on the mantle, where an octopus has its eyes
  const W = Math.max(150, Math.min(2 * a * 0.9, 265));
  faceFront(p, cx + look * 4, cy + 0.6 * b, W, expr, 0, look, blink, false, body);
  for (const i of [0, 1, 2, 3]) arm(i, true);
  if (X) { // beak glows over the front arms (it sits where they meet)
    const bx = baseX, byk = baseY + 70;
    p.g.globalAlpha = 0.3; p.ell(bx, byk, 55, 45, GLOW, 0); p.g.globalAlpha = 1;
    p.poly([[bx - 28, byk - 22], [bx + 28, byk - 22], [bx + 8, byk + 26], [bx, byk + 34], [bx - 8, byk + 26]], "#ffcf3a", 7);
    p.stroke([[bx, byk - 18], [bx, byk + 20]], 4, "#a8790f");
  }
};

// ---------------- keeper (aquarium staff) ----------------
export const KEEPER: Outfit = { jacket: "#1f8a8f", pants: "#33394e", boots: "#3a2a22", hat: "hair", hair: "#3b2a20", skin: "#f2c6a0" };
export const KEEPER2: Outfit = { jacket: "#1f8a8f", pants: "#3b3f52", boots: "#4a3426", hat: "cap", cap: "#f2a23a", skin: "#c99067" };

// ---------------- fish (background tanks) ----------------
export const drawFish = (p: Pen, col: string, stripe: string | null, phase: number) => {
  const tail = 12 * Math.sin(phase * Math.PI * 2);
  p.poly([[60, 100], [10, 55 + tail], [22, 100], [10, 145 + tail]], shade(col, 0.85), 6);
  p.ell(150, 100, 95, 58, col, 7);
  if (stripe) { const e: P2[] = []; for (let k = 0; k < 48; k++) e.push([150 + 95 * Math.cos((k / 48) * Math.PI * 2), 100 + 58 * Math.sin((k / 48) * Math.PI * 2)]);
    p.clip(e, () => { p.g.fillStyle = stripe; p.g.fillRect(120, 30, 26, 140); p.g.fillRect(185, 40, 18, 120); }); }
  p.ell(150, 100, 95, 58, null, 7);
  p.dot(205, 85, 9);
  p.arc(150, 30, 40, 22, 200, 340, 6, INK);
};

// ---------------- effects ----------------
export const drawQuestion = (p: Pen) => {
  const g = p.g;
  g.font = "900 300px Arial Black, Arial, sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
  g.lineJoin = "round"; g.lineWidth = 34; g.strokeStyle = INK; g.strokeText("?", 150, 170);
  g.fillStyle = "#ffd23f"; g.fillText("?", 150, 170);
};
export const drawBubble = (p: Pen) => { p.ell(50, 50, 40, 40, "#bfefff", 6); p.ell(36, 36, 10, 8, "#ffffff", 0); };
export const drawShadow = (p: Pen) => {
  const g = p.g, gr = g.createRadialGradient(128, 64, 0, 128, 64, 128);
  gr.addColorStop(0, "rgba(40,40,70,1)"); gr.addColorStop(0.55, "rgba(120,120,150,1)"); gr.addColorStop(1, "rgba(255,255,255,1)");
  g.fillStyle = "#ffffff"; g.fillRect(0, 0, 256, 128);
  g.save(); g.scale(1, 0.5); g.fillStyle = gr; g.beginPath(); g.arc(128, 128, 128, 0, Math.PI * 2); g.fill(); g.restore();
};
/** wet smear left by an octopus dragging itself (multiply decal: white = no change) */
export const drawWet = (p: Pen, seed: number) => {
  const g = p.g; g.fillStyle = "#ffffff"; g.fillRect(0, 0, 256, 256);
  let s = seed * 9301 + 49297;
  const r = () => { s = (s * 16807) % 2147483647; return (s % 10000) / 10000; };
  for (let i = 0; i < 9; i++) {
    const x = 50 + r() * 156, y = 40 + r() * 176, rx = 18 + r() * 40, ry = 12 + r() * 26;
    const gr = g.createRadialGradient(x, y, 0, x, y, rx);
    gr.addColorStop(0, "rgba(70,90,120,0.75)"); gr.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = gr; g.beginPath(); g.ellipse(x, y, rx, ry, r() * 3, 0, Math.PI * 2); g.fill();
  }
};
export const drawRay = (p: Pen) => {
  const g = p.g, gr = g.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, "rgba(210,245,255,0.55)"); gr.addColorStop(1, "rgba(210,245,255,0)");
  g.fillStyle = gr; g.beginPath(); g.moveTo(40, 0); g.lineTo(88, 0); g.lineTo(128, 512); g.lineTo(0, 512); g.closePath(); g.fill();
};
export const drawKelp = (p: Pen, seed: number, phase: number) => {
  const pts: P2[] = [];
  for (let k = 0; k <= 20; k++) { const t = k / 20; pts.push([150 + 40 * Math.sin(t * 5 + phase * Math.PI * 2 + seed) * t, 980 - t * 900]); }
  p.poly(armPoly(pts, 46, 16), seed % 2 ? "#3f9a55" : "#5bb04f", 8);
  for (let k = 4; k < 20; k += 4) { const [x, y] = pts[k]; p.ell(x + (k % 8 ? 34 : -34), y, 30, 13, "#6cc25e", 6, 0, 360, k % 8 ? -25 : 25); }
};

// ---------------- billboards ----------------
const blank = (() => { const c = document.createElement("canvas"); c.width = c.height = 2; return new THREE.CanvasTexture(c); })();
/** a lit character card standing on its sole point, turned to the camera around the vertical axis */
export class Card {
  mesh: THREE.Mesh; mat: THREE.MeshLambertMaterial; dmat: THREE.MeshDepthMaterial;
  constructor(parent: THREE.Object3D, w = 600, h = 1000, sole = 975, castShadow = false) {
    const geo = new THREE.PlaneGeometry(w * SU, h * SU); geo.translate(0, (h / 2 - (h - sole)) * SU, 0);
    this.mat = cardShade(new THREE.MeshLambertMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide }));
    this.dmat = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.mesh = new THREE.Mesh(geo, this.mat);
    this.mesh.customDepthMaterial = this.dmat;
    this.mesh.castShadow = castShadow; this.mesh.receiveShadow = true; this.mesh.visible = false;
    this.mesh.rotation.order = "YXZ"; this.mesh.renderOrder = 1; this.mesh.layers.set(NOINK);
    parent.add(this.mesh);
  }
  show(tex: THREE.Texture, x: number, y: number, z: number, scale: number, cam: THREE.Vector3, opts: { mirror?: boolean; roll?: number; flat?: boolean } = {}) {
    if (this.mat.map !== tex) { this.mat.map = tex; this.dmat.map = tex; this.mat.needsUpdate = true; }
    const m = this.mesh;
    m.visible = true; m.position.set(x, y, z);
    m.scale.set(scale * (opts.mirror ? -1 : 1), scale, scale);
    m.rotation.set(opts.flat ? -Math.PI / 2 : 0, opts.flat ? 0 : Math.atan2(cam.x - x, cam.z - z), opts.roll ?? 0);
  }
}
/** unlit card (effects): hard cut-out, soft transparent, or multiply decal */
export class FxCard {
  mesh: THREE.Mesh; cut: THREE.MeshBasicMaterial; soft: THREE.MeshBasicMaterial; add: THREE.MeshBasicMaterial; mult: THREE.MeshBasicMaterial;
  constructor(parent: THREE.Object3D) {
    this.cut = new THREE.MeshBasicMaterial({ map: blank, alphaTest: 0.5, side: THREE.DoubleSide });
    this.soft = new THREE.MeshBasicMaterial({ map: blank, transparent: true, depthWrite: false, side: THREE.DoubleSide });
    this.add = new THREE.MeshBasicMaterial({ map: blank, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, fog: false });
    this.mult = blobMaterial(blank);
    this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), this.cut);
    this.mesh.visible = false; this.mesh.layers.set(NOINK); this.mesh.rotation.order = "YXZ";
    parent.add(this.mesh);
  }
  show(tex: THREE.Texture, kind: "cut" | "soft" | "add" | "mult", x: number, y: number, z: number, w: number, h: number, cam: THREE.Vector3 | null, rot = 0, opacity = 1) {
    const mat = kind === "cut" ? this.cut : kind === "soft" ? this.soft : kind === "add" ? this.add : this.mult;
    if (mat.map !== tex) { mat.map = tex; mat.needsUpdate = true; }
    mat.opacity = opacity;
    const m = this.mesh; m.material = mat; m.visible = true; m.position.set(x, y, z); m.scale.set(w, h, 1);
    m.renderOrder = kind === "mult" ? 0.5 : kind === "cut" ? 1 : 2;
    if (cam) m.rotation.set(0, Math.atan2(cam.x - x, cam.z - z), rot);
    else m.rotation.set(-Math.PI / 2, 0, rot); // flat on the floor
  }
}
export { mix };
