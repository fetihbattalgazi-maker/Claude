// The Inky short's world: the aquarium hall (Inky's tank with its hinged lid, display tanks with fish, the floor drain
// cut into the floor), the drain pipe, the sea floor at the outlet, and a small explainer set (a wall with a round hole).
// Everything is built once; update(id, f, camera) poses it for one shot (pure function of shot id + frame).
// Materials are the skill's two-tone shading (shade.ts) with hand-painted canvas textures; the post chain inks them.
import * as THREE from "three";
import { ctex, rep, jit } from "./paint";
import { TONE, CHAR, twoTone, untone } from "./shade";
import { NOINK } from "./ink";
import { Card, FxCard, cardTex, drawOcto, drawFish, drawQuestion, drawBubble, drawShadow, drawWet, drawRay, drawKelp, KEEPER, KEEPER2 } from "./chars";
import { Pen, bodyFront, KID, PARENT, Expr } from "./toon";
import {
  FPS, SHOTS, TANK, TANK_C, DRAIN, DRAIN_R, PIPE_O, SEA_O, STUDIO_O, HOLE, HOLE_R, PATH, Light, V3,
  camAt, inkyAt, lidAt, questionAt, balloonAt, keeperAt, W, SC, smooth, ramp,
} from "./story";

// ---------------- light presets ----------------
type C3 = [number, number, number];
type Preset = {
  lit: C3; shade: C3; lift: C3; sat: number; sunDir: V3; // sunDir: world direction TOWARD the key light
  charTint: C3; charShade: number; sideTint: C3;
  bg: string; fog: string; fogNear: number; fogFar: number; glow: number; // glow = tank back-light intensity (HDR)
};
const P: Record<Light, Preset> = {
  night: { lit: [0.62, 1.0, 1.3], shade: [0.13, 0.15, 0.32], lift: [0.03, 0.05, 0.12], sat: 1.05, sunDir: [-0.35, 0.8, 0.55],
    charTint: [0.8, 0.95, 1.12], charShade: 0.8, sideTint: [0.75, 0.82, 1.0], bg: "#0c1a3a", fog: "#10224a", fogNear: 6, fogFar: 26, glow: 2.6 },
  dusk: { lit: [1.25, 1.0, 0.95], shade: [0.22, 0.2, 0.36], lift: [0.05, 0.05, 0.12], sat: 1.05, sunDir: [0.5, 0.75, 0.6],
    charTint: [1.0, 0.92, 0.9], charShade: 0.84, sideTint: [0.85, 0.82, 0.98], bg: "#2a2550", fog: "#3a3462", fogNear: 8, fogFar: 32, glow: 1.9 },
  day: { lit: [1.55, 1.48, 1.34], shade: [0.36, 0.37, 0.48], lift: [0.06, 0.07, 0.12], sat: 1.08, sunDir: [0.45, 0.8, 0.5],
    charTint: [1.0, 0.97, 0.95], charShade: 0.88, sideTint: [0.9, 0.9, 0.98], bg: "#b9d4ea", fog: "#c9dcec", fogNear: 12, fogFar: 45, glow: 1.4 },
  pipe: { lit: [0.75, 0.85, 1.0], shade: [0.1, 0.11, 0.18], lift: [0.03, 0.04, 0.08], sat: 1.0, sunDir: [0.0, 0.3, -1.0],
    charTint: [0.95, 0.95, 1.05], charShade: 0.8, sideTint: [0.8, 0.82, 0.95], bg: "#05070d", fog: "#0a0f1c", fogNear: 3, fogFar: 22, glow: 0 },
  sea: { lit: [0.75, 1.15, 1.3], shade: [0.12, 0.25, 0.42], lift: [0.03, 0.08, 0.14], sat: 1.05, sunDir: [0.2, 0.95, 0.2],
    charTint: [0.88, 1.0, 1.08], charShade: 0.85, sideTint: [0.78, 0.9, 1.0], bg: "#1b6fa8", fog: "#1c78ae", fogNear: 2, fogFar: 18, glow: 0 },
  studio: { lit: [1.35, 1.3, 1.25], shade: [0.2, 0.22, 0.4], lift: [0.05, 0.06, 0.14], sat: 1.05, sunDir: [0.55, 0.75, 0.6],
    charTint: [0.98, 0.97, 1.0], charShade: 0.86, sideTint: [0.85, 0.85, 1.0], bg: "#16285a", fog: "#1b2f66", fogNear: 6, fogFar: 22, glow: 0 },
};

// ---------------- textures ----------------
const tiles = () => ctex("tiles", 1024, 1024, (g, r) => {
  g.fillStyle = "#56656f"; g.fillRect(0, 0, 1024, 1024);
  for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) {
    g.fillStyle = jit(r, (x + y) % 2 ? "#a9b8bd" : "#9fb0b6", 0.06, 4, 0.1);
    g.fillRect(x * 256 + 5, y * 256 + 5, 246, 246);
    g.fillStyle = "rgba(255,255,255,0.08)"; g.fillRect(x * 256 + 5, y * 256 + 5, 246, 8);
    for (let k = 0; k < 6; k++) { g.fillStyle = "rgba(70,85,95,0.12)"; g.beginPath(); g.arc(x * 256 + 20 + r() * 216, y * 256 + 20 + r() * 216, 3 + r() * 9, 0, 7); g.fill(); }
  }
});
const wallTex = () => ctex("wallBlue", 1024, 1024, (g, r) => {
  g.fillStyle = "#2b4f7e"; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(${r() < 0.5 ? "255,255,255" : "10,20,50"},0.05)`; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 60 + r() * 140, 40 + r() * 90, r() * 3, 0, 7); g.fill(); }
  g.fillStyle = "#1f3b62"; g.fillRect(0, 760, 1024, 264);           // dado
  g.fillStyle = "#18304f"; g.fillRect(0, 752, 1024, 14);            // rail
  for (let x = 0; x < 1024; x += 256) { g.fillStyle = "rgba(10,20,40,0.35)"; g.fillRect(x, 770, 6, 254); }
});
const woodTex = () => ctex("woodStand", 512, 512, (g, r) => {
  g.fillStyle = "#7a5638"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 60; i++) { g.strokeStyle = r() < 0.5 ? "rgba(60,38,22,0.35)" : "rgba(170,120,80,0.25)"; g.lineWidth = 2 + r() * 3; g.beginPath(); const y = r() * 512; g.moveTo(0, y); g.bezierCurveTo(170, y + (r() - 0.5) * 30, 340, y + (r() - 0.5) * 30, 512, y); g.stroke(); }
});
const sandTex = () => ctex("seaSand", 1024, 1024, (g, r) => {
  g.fillStyle = "#d9c08a"; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 90; i++) { g.fillStyle = r() < 0.5 ? "rgba(255,240,200,0.18)" : "rgba(150,120,70,0.15)"; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 40 + r() * 120, 10 + r() * 30, 0.2, 0, 7); g.fill(); }
  for (let i = 0; i < 900; i++) { g.fillStyle = r() < 0.5 ? "#c4a874" : "#efdcae"; g.fillRect(r() * 1024, r() * 1024, 3, 3); }
});
const concreteTex = () => ctex("concrete", 1024, 512, (g, r) => {
  g.fillStyle = "#8d949c"; g.fillRect(0, 0, 1024, 512);
  for (let i = 0; i < 160; i++) { g.fillStyle = r() < 0.5 ? "rgba(60,65,75,0.12)" : "rgba(230,235,240,0.1)"; g.beginPath(); g.ellipse(r() * 1024, r() * 512, 10 + r() * 50, 6 + r() * 30, r() * 3, 0, 7); g.fill(); }
  g.fillStyle = "rgba(40,90,90,0.35)"; g.fillRect(0, 0, 1024, 70);  // damp algae line where the water runs
  g.fillStyle = "rgba(30,35,45,0.5)"; g.fillRect(0, 250, 1024, 10); // joint
});
const studioTex = () => ctex("studioFloor", 1024, 1024, (g, r) => {
  g.fillStyle = "#28407c"; g.fillRect(0, 0, 1024, 1024);
  g.strokeStyle = "rgba(120,170,255,0.25)"; g.lineWidth = 4;
  for (let k = 0; k <= 1024; k += 128) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k, 1024); g.stroke(); g.beginPath(); g.moveTo(0, k); g.lineTo(1024, k); g.stroke(); }
  for (let i = 0; i < 30; i++) { g.fillStyle = "rgba(255,255,255,0.03)"; g.beginPath(); g.arc(r() * 1024, r() * 1024, 50 + r() * 100, 0, 7); g.fill(); }
});
const panelTex = () => ctex("holePanel", 1024, 1024, (g, r) => {
  g.fillStyle = "#e9e2d2"; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 70; i++) { g.fillStyle = r() < 0.5 ? "rgba(255,255,255,0.18)" : "rgba(160,140,110,0.12)"; g.beginPath(); g.ellipse(r() * 1024, r() * 1024, 30 + r() * 90, 20 + r() * 50, r() * 3, 0, 7); g.fill(); }
  g.strokeStyle = "rgba(120,100,80,0.3)"; g.lineWidth = 5; g.strokeRect(30, 30, 964, 964);
});
const rockTex = () => ctex("rock", 512, 512, (g, r) => {
  g.fillStyle = "#6f7c86"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 80; i++) { g.fillStyle = r() < 0.5 ? "rgba(40,50,60,0.2)" : "rgba(200,215,220,0.15)"; g.beginPath(); g.ellipse(r() * 512, r() * 512, 10 + r() * 40, 8 + r() * 25, r() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 25; i++) { g.fillStyle = "rgba(90,150,90,0.35)"; g.beginPath(); g.arc(r() * 512, r() * 512, 4 + r() * 12, 0, 7); g.fill(); }
});

// ---------------- helpers ----------------
const mats = new Map<string, THREE.Material>();
const lam = (key: string, p: THREE.MeshLambertMaterialParameters, lift = 1) => {
  let m = mats.get(key);
  if (!m) { m = twoTone(new THREE.MeshLambertMaterial(p), lift); mats.set(key, m); }
  return m;
};
const box = (parent: THREE.Object3D, mat: THREE.Material, x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, shadow = true) => {
  const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), mat);
  m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
  m.castShadow = shadow; m.receiveShadow = true;
  parent.add(m); return m;
};
/** emissive glow material (HDR, blooms); not two-tone, not inked (NOINK via depthWrite false where see-through) */
const glowMat = (col: string, k: number, opacity = 1) => {
  const c = new THREE.Color(col).multiplyScalar(k);
  return new THREE.MeshBasicMaterial({ color: c, transparent: opacity < 1, opacity, depthWrite: opacity >= 1, fog: false });
};

type Tank = { glow: THREE.Mesh; water: THREE.Mesh; fish: { card: FxCard | Card; col: string; stripe: string | null; x: number; y: number; z: number; sp: number; amp: number; w: number }[] };

export class World {
  root = new THREE.Group();
  private sun = new THREE.DirectionalLight("#ffffff", 2.4);
  private hemi = new THREE.HemisphereLight("#9fc4ff", "#203050", 0.6);
  private fog = new THREE.Fog("#10224a", 6, 26);
  private groups: Record<"hall" | "pipe" | "sea" | "studio", THREE.Group>;
  private lid: THREE.Group;
  private tanks: Tank[] = [];
  private inky: Card; private inkyShadow: FxCard;
  private people: Card[] = []; private shadows: FxCard[] = [];
  private fx: FxCard[] = [];
  private wet: FxCard[] = [];
  private balloon: THREE.Mesh;
  private kelp: { c: Card; x: number; z: number; s: number; seed: number }[] = [];
  private pipeLight: THREE.Mesh;

  constructor() {
    const R = this.root;
    this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048);
    const sc = this.sun.shadow.camera; sc.left = -9; sc.right = 9; sc.top = 9; sc.bottom = -9; sc.near = 0.5; sc.far = 60;
    this.sun.shadow.bias = -0.0004; this.sun.shadow.normalBias = 0.02;
    R.add(this.sun, this.sun.target, this.hemi);
    this.groups = { hall: new THREE.Group(), pipe: new THREE.Group(), sea: new THREE.Group(), studio: new THREE.Group() };
    for (const g of Object.values(this.groups)) R.add(g);
    this.lid = new THREE.Group();
    this.buildHall(this.groups.hall);
    this.buildPipe(this.groups.pipe);
    this.buildSea(this.groups.sea);
    this.balloon = this.buildStudio(this.groups.studio);
    this.inky = new Card(R, 600, 1000, 975, true);
    this.inkyShadow = new FxCard(R);
    for (let i = 0; i < 4; i++) { this.people.push(new Card(R, 600, 1000, 975, true)); this.shadows.push(new FxCard(R)); }
    for (let i = 0; i < 14; i++) this.fx.push(new FxCard(R));
    for (let i = 0; i < 12; i++) this.wet.push(new FxCard(R));
    this.pipeLight = new THREE.Mesh(new THREE.CircleGeometry(0.6, 40), glowMat("#d8f6ff", 3.2));
    this.pipeLight.position.set(PIPE_O[0], PIPE_O[1], PIPE_O[2] - 40); this.pipeLight.layers.set(NOINK);
    this.groups.pipe.add(this.pipeLight);
  }

  // ---------------- hall ----------------
  private buildHall(H: THREE.Group) {
    const floorMat = lam("tiles", { map: rep(tiles(), 8, 6) });
    // floor with the drain cut out (shape in x / -z, rotated flat)
    const sh = new THREE.Shape([new THREE.Vector2(-8, -6), new THREE.Vector2(8, -6), new THREE.Vector2(8, 5), new THREE.Vector2(-8, 5)]);
    const hole = new THREE.Path(); hole.absarc(DRAIN[0], -DRAIN[2], DRAIN_R, 0, Math.PI * 2, true); sh.holes.push(hole);
    const fg = new THREE.ShapeGeometry(sh, 48);
    const uv = fg.attributes.uv as THREE.BufferAttribute;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (uv.getX(i) + 8) / 16, (uv.getY(i) + 6) / 11);
    fg.rotateX(-Math.PI / 2);
    const floor = new THREE.Mesh(fg, floorMat); floor.receiveShadow = true; H.add(floor);
    // the drain: a dark tube under the hole and a steel ring with a cross grate
    const steel = twoTone(new THREE.MeshPhongMaterial({ color: "#8c96a3", specular: "#cccccc", shininess: 60 }), 0.2);
    const tube = new THREE.Mesh(new THREE.CylinderGeometry(DRAIN_R, DRAIN_R, 1.2, 32, 1, true), new THREE.MeshBasicMaterial({ color: "#05060a", side: THREE.BackSide }));
    tube.position.set(DRAIN[0], -0.6, DRAIN[2]); H.add(tube);
    const bottom = new THREE.Mesh(new THREE.CircleGeometry(DRAIN_R, 24), new THREE.MeshBasicMaterial({ color: "#020203" }));
    bottom.rotation.x = -Math.PI / 2; bottom.position.set(DRAIN[0], -1.15, DRAIN[2]); H.add(bottom);
    const ring = new THREE.Mesh(new THREE.TorusGeometry(DRAIN_R + 0.012, 0.014, 10, 40), steel);
    ring.rotation.x = Math.PI / 2; ring.position.set(DRAIN[0], 0.004, DRAIN[2]); H.add(ring);
    // walls (back + sides), a ceiling band of dark beams
    const wallMat = lam("wall", { map: rep(wallTex(), 4, 1) });
    box(H, wallMat, -8, 0, -6.2, 8, 4.2, -6, false);
    const wl = box(H, lam("wallL", { map: rep(wallTex(), 3, 1) }), -8.2, 0, -6, -8, 4.2, 5, false); wl.receiveShadow = true;
    box(H, lam("wallR", { map: rep(wallTex(), 3, 1) }), 8, 0, -6, 8.2, 4.2, 5, false);
    const beam = lam("beam", { color: "#1a2238" });
    for (const z of [-4.5, -1.5, 1.5]) box(H, beam, -8, 4.0, z - 0.15, 8, 4.25, z + 0.15, false);
    // Inky's tank: wooden stand, black frame, sand, rocks, glowing back panel, water, hinged lid
    const wood = lam("wood", { map: woodTex() });
    const T = TANK;
    box(H, wood, T.x0 - 0.05, 0, T.z0 - 0.05, T.x1 + 0.05, T.y0, T.z1 + 0.05);
    box(H, lam("standDoor", { color: "#5c3f29" }), T.x0 + 0.08, 0.1, T.z1 + 0.04, T.x1 - 0.08, T.y0 - 0.1, T.z1 + 0.07, false);
    const frame = lam("frame", { color: "#22252c" });
    const e = 0.035;
    for (const [x, z] of [[T.x0, T.z0], [T.x1, T.z0], [T.x0, T.z1], [T.x1, T.z1]]) box(H, frame, x - e, T.y0, z - e, x + e, T.y1, z + e);
    for (const y of [T.y0, T.y1]) { box(H, frame, T.x0 - e, y - e, T.z1 - e, T.x1 + e, y + e, T.z1 + e); box(H, frame, T.x0 - e, y - e, T.z0 - e, T.x1 + e, y + e, T.z0 + e);
      box(H, frame, T.x0 - e, y - e, T.z0, T.x0 + e, y + e, T.z1); box(H, frame, T.x1 - e, y - e, T.z0, T.x1 + e, y + e, T.z1); }
    box(H, lam("tankSand", { map: rep(sandTex(), 1, 1) }), T.x0, T.y0, T.z0, T.x1, T.y0 + 0.08, T.z1, false);
    const rock = lam("rock", { map: rockTex() });
    for (const [x, s] of [[-2.7, 0.16], [-1.75, 0.12]]) { const r = new THREE.Mesh(new THREE.DodecahedronGeometry(s, 0), rock); r.position.set(x, T.y0 + 0.1, T.z0 + 0.2); r.castShadow = true; H.add(r); }
    this.tanks.push(this.tank(H, T.x0, T.y0 + 0.02, T.z0, T.x1, T.y1 - 0.08, T.z1, "#4fd8ff", false));
    // lid: a plate hinged at the back top edge (group origin on the hinge)
    this.lid.position.set((T.x0 + T.x1) / 2, T.y1 + 0.02, T.z0 - 0.02);
    const lw = (T.x1 - T.x0) / 2 + 0.03;
    box(this.lid, lam("lid", { color: "#3b4250" }), -lw, 0, 0, lw, 0.035, T.z1 - T.z0 + 0.06);
    box(this.lid, lam("lidHandle", { color: "#c9ced6" }), -0.12, 0.035, T.z1 - T.z0, 0.12, 0.07, T.z1 - T.z0 + 0.04);
    H.add(this.lid);
    // big display tank on the back wall + a side tank, each with fish
    box(H, lam("cab", { color: "#24344f" }), 0.3, 0, -6, 4.7, 0.55, -4.9);
    for (const [x0, x1] of [[0.3, 0.42], [4.58, 4.7]]) box(H, frame, x0, 0.55, -6, x1, 2.75, -4.95);
    box(H, frame, 0.3, 2.63, -6, 4.7, 2.75, -4.95); box(H, frame, 0.3, 0.55, -5.02, 4.7, 0.63, -4.95);
    this.tanks.push(this.tank(H, 0.42, 0.63, -5.95, 4.58, 2.63, -5.0, "#3ac6ff", true));
    box(H, lam("cab2", { color: "#24344f" }), -6.2, 0, -6, -4.0, 0.7, -5.2);
    box(H, frame, -6.2, 0.7, -5.3, -4.0, 0.76, -5.2); box(H, frame, -6.2, 2.1, -5.3, -4.0, 2.16, -5.2);
    for (const x of [-6.2, -4.06]) box(H, frame, x, 0.7, -5.3, x + 0.06, 2.16, -5.2);
    this.tanks.push(this.tank(H, -6.14, 0.76, -5.95, -4.06, 2.1, -5.25, "#56e0c8", true));
    // benches for depth
    for (const [x, z] of [[-0.6, 2.2], [3.8, 1.8]]) { box(H, wood, x - 0.9, 0.38, z - 0.22, x + 0.9, 0.46, z + 0.22); for (const s of [-1, 1]) box(H, frame, x + s * 0.75 - 0.05, 0, z - 0.18, x + s * 0.75 + 0.05, 0.38, z + 0.18); }
    // round info pillar
    const pil = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.3, 1.2, 24), lam("pillar", { color: "#e5b34a" })); pil.position.set(5.6, 0.6, -2.6); pil.castShadow = true; H.add(pil);
  }
  /** a tank's glowing back panel, its see-through water body and fish cards */
  private tank(H: THREE.Group, x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, col: string, fish: boolean): Tank {
    const glow = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, y1 - y0), glowMat(col, 1));
    glow.position.set((x0 + x1) / 2, (y0 + y1) / 2, z0 + 0.01); glow.layers.set(NOINK); H.add(glow);
    const water = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, y1 - y0, z1 - z0), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(0.6), transparent: true, opacity: 0.22, depthWrite: false }));
    water.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); water.renderOrder = 3; water.layers.set(NOINK); H.add(water);
    const t: Tank = { glow, water, fish: [] };
    if (fish) {
      const cols: [string, string | null][] = [["#f2c230", "#ffffff"], ["#ff7a45", "#ffffff"], ["#7dd3fc", null], ["#f472b6", null], ["#a3e635", "#2f6f2f"], ["#ffd166", null]];
      const n = Math.round((x1 - x0) * 2.2);
      for (let i = 0; i < n; i++) {
        const [c, s] = cols[i % cols.length];
        t.fish.push({ card: new FxCard(H), col: c, stripe: s, x: x0 + 0.3 + ((i * 0.618) % 1) * (x1 - x0 - 0.6), y: y0 + 0.3 + ((i * 0.41) % 1) * (y1 - y0 - 0.6),
          z: z0 + 0.15 + ((i * 0.27) % 1) * (z1 - z0 - 0.3), sp: 0.25 + (i % 3) * 0.12, amp: 0.25 + (i % 4) * 0.12, w: 0.28 + (i % 3) * 0.08 });
      }
    }
    return t;
  }

  // ---------------- pipe ----------------
  private buildPipe(G: THREE.Group) {
    const r = 0.42, len = 42;
    const tex = rep(concreteTex(), 6, 30); tex.rotation = Math.PI / 2;
    const tube = new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, 40, 1, true), lam("pipe", { map: tex, side: THREE.BackSide }));
    tube.rotation.x = Math.PI / 2; tube.position.set(PIPE_O[0], PIPE_O[1], PIPE_O[2] - len / 2 + 1); tube.receiveShadow = true; G.add(tube);
    const ringM = lam("pipeRing", { color: "#5d646d" });
    for (let z = 0; z < len; z += 3) { const t = new THREE.Mesh(new THREE.TorusGeometry(r - 0.01, 0.03, 8, 40), ringM); t.position.set(PIPE_O[0], PIPE_O[1], PIPE_O[2] - z); G.add(t); }
    const water = new THREE.Mesh(new THREE.PlaneGeometry(0.5, len), glowMat("#5fb8d8", 0.55)); water.rotation.x = -Math.PI / 2;
    water.position.set(PIPE_O[0], PIPE_O[1] - r + 0.06, PIPE_O[2] - len / 2 + 1); G.add(water);
  }

  // ---------------- sea ----------------
  private buildSea(G: THREE.Group) {
    const O = SEA_O;
    const sand = new THREE.Mesh(new THREE.PlaneGeometry(60, 60, 30, 30), lam("seaSand", { map: rep(sandTex(), 10, 10) }));
    const pos = sand.geometry.attributes.position as THREE.BufferAttribute;
    for (let i = 0; i < pos.count; i++) pos.setZ(i, 0.25 * Math.sin(pos.getX(i) * 0.7) * Math.cos(pos.getY(i) * 0.5));
    sand.geometry.computeVertexNormals();
    sand.rotation.x = -Math.PI / 2; sand.position.set(O[0], O[1], O[2]); sand.receiveShadow = true; G.add(sand);
    const rock = lam("seaRock", { map: rockTex() });
    for (const [x, z, s] of [[-1.6, -1.2, 0.9], [1.8, -2.6, 1.2], [-3.2, -4, 1.6], [3.5, 0.5, 0.7], [-0.4, -6, 2.2], [4.5, -6.5, 1.8]]) {
      const m = new THREE.Mesh(new THREE.DodecahedronGeometry(s, 1), rock);
      m.scale.set(1, 0.6, 1); m.position.set(O[0] + x, O[1] + s * 0.25, O[2] + z); m.castShadow = true; m.receiveShadow = true; G.add(m);
    }
    // the outlet: the pipe's end sticking out of a rock bank, pointing at the camera side
    const pm = lam("outlet", { color: "#7b838c" });
    const pipe = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 3, 32, 1, true), pm); pipe.rotation.x = Math.PI / 2; pipe.position.set(O[0], O[1] + 0.42, O[2] - 2.6); G.add(pipe);
    const lipT = new THREE.Mesh(new THREE.TorusGeometry(0.44, 0.06, 10, 36), pm); lipT.position.set(O[0], O[1] + 0.42, O[2] - 1.1); G.add(lipT);
    const dark = new THREE.Mesh(new THREE.CircleGeometry(0.4, 32), new THREE.MeshBasicMaterial({ color: "#05080d" })); dark.position.set(O[0], O[1] + 0.42, O[2] - 1.6); G.add(dark);
    for (let i = 0; i < 9; i++) this.kelp.push({ c: new Card(G, 300, 1000, 980), x: O[0] + [-2.6, -1.9, 2.4, 3.1, -3.8, 1.2, -0.8, 4.2, 2.0][i], z: O[2] + [-2.5, -0.6, -1.2, -3.4, -2.0, -4.5, -5.2, -2.2, 0.6][i], s: 0.7 + (i % 3) * 0.25, seed: i });
  }

  // ---------------- studio ----------------
  private buildStudio(G: THREE.Group) {
    const O = STUDIO_O;
    const floor = new THREE.Mesh(new THREE.CircleGeometry(9, 64), lam("studioFloor", { map: rep(studioTex(), 4, 4) }));
    floor.rotation.x = -Math.PI / 2; floor.position.set(O[0], O[1], O[2]); floor.receiveShadow = true; G.add(floor);
    const back = new THREE.Mesh(new THREE.CylinderGeometry(8, 8, 6, 64, 1, true, Math.PI * 0.5, Math.PI), lam("studioBack", { color: "#1d3270", side: THREE.BackSide }));
    back.position.set(O[0], O[1] + 3, O[2]); G.add(back);
    // the wall with the round hole (plane x = 0, hole at HOLE), with thickness
    const w = 1.3, h = 2.0, th = 0.08;
    const sh = new THREE.Shape([new THREE.Vector2(-w, 0), new THREE.Vector2(w, 0), new THREE.Vector2(w, h), new THREE.Vector2(-w, h)]);
    const hp = new THREE.Path(); hp.absarc(0, HOLE[1], HOLE_R, 0, Math.PI * 2, true); sh.holes.push(hp);
    const pm = lam("panel", { map: panelTex(), side: THREE.DoubleSide });
    for (const sx of [-1, 1]) { // two faces of the wall (ShapeGeometry triangulates the hole reliably)
      const sg = new THREE.ShapeGeometry(sh, 48);
      const uv = sg.attributes.uv as THREE.BufferAttribute; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / 2.6 + 0.5, uv.getY(i) / 2);
      sg.rotateY(Math.PI / 2); sg.translate(HOLE[0] + sx * th / 2, 0, HOLE[2]);
      const m = new THREE.Mesh(sg, pm); m.castShadow = true; m.receiveShadow = true; G.add(m);
    }
    const rim = new THREE.Mesh(new THREE.CylinderGeometry(HOLE_R, HOLE_R, th, 48, 1, true), lam("rim", { color: "#b9ad97", side: THREE.DoubleSide }));
    rim.rotation.z = Math.PI / 2; rim.position.set(HOLE[0], HOLE[1], HOLE[2]); G.add(rim);
    for (const sz of [-1, 1]) box(G, lam("panelEdge", { color: "#cfc4ad" }), HOLE[0] - th / 2, 0, HOLE[2] + sz * w - (sz > 0 ? 0.04 : 0), HOLE[0] + th / 2, h, HOLE[2] + sz * w + (sz > 0 ? 0 : 0.04));
    box(G, lam("panelEdge", { color: "#cfc4ad" }), HOLE[0] - th / 2, h - 0.04, HOLE[2] - w, HOLE[0] + th / 2, h, HOLE[2] + w);
    const steel = twoTone(new THREE.MeshPhongMaterial({ color: "#8c96a3", specular: "#cccccc", shininess: 60 }), 0.2);
    for (const s of [-1, 1]) box(G, steel, HOLE[0] - 0.25, 0, HOLE[2] + s * w - 0.06, HOLE[0] + 0.25, 0.08, HOLE[2] + s * w + 0.06);
    const balloon = new THREE.Mesh(new THREE.BufferGeometry(), twoTone(new THREE.MeshPhongMaterial({ color: "#5cc8ff", specular: "#ffffff", shininess: 80 }), 0.3));
    balloon.castShadow = true; G.add(balloon);
    return balloon;
  }
  /** water balloon squeezing through the hole: two lobes (volume moves from left to right) joined by a neck */
  private poseBalloon(u: number) {
    const R0 = 0.42, rl = R0 * Math.cbrt(Math.max(1e-3, 1 - u)), rr = R0 * Math.cbrt(Math.max(1e-3, u)), neck = HOLE_R - 0.025;
    const cl = -0.06 - rl * 0.95, cr = 0.06 + rr * 0.95, x0 = cl - rl, x1 = cr + rr;
    const pts: THREE.Vector2[] = [];
    const N = 90;
    for (let i = 0; i <= N; i++) {
      const x = x0 + ((x1 - x0) * i) / N;
      const a = rl > 0.01 ? Math.sqrt(Math.max(0, rl * rl - (x - cl) ** 2)) : 0;
      const b = rr > 0.01 ? Math.sqrt(Math.max(0, rr * rr - (x - cr) ** 2)) : 0;
      let r = Math.max(a, b);
      if (x > cl && x < cr) r = Math.max(r, Math.min(neck, Math.max(a, b, neck * (u > 0.02 && u < 0.98 ? 1 : 0))));
      if (Math.abs(x) < 0.05) r = Math.min(r, neck);
      pts.push(new THREE.Vector2(Math.max(r, i === 0 || i === N ? 0 : 0.002), x));
    }
    const geo = new THREE.LatheGeometry(pts, 48);
    geo.rotateZ(-Math.PI / 2);
    this.balloon.geometry.dispose(); this.balloon.geometry = geo;
    this.balloon.position.set(HOLE[0], HOLE[1], HOLE[2]);
  }

  // ---------------- per frame ----------------
  update(id: number, f: number, cam: THREE.PerspectiveCamera, scene: THREE.Scene) {
    const shot = SHOTS[id - 1], L = P[shot.light], s = f / FPS;
    for (const [k, g] of Object.entries(this.groups)) g.visible = k === shot.loc;
    // camera
    const c = camAt(id, f);
    cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look);
    cam.rotateZ(c.roll); cam.fov = c.fov; cam.near = 0.05; cam.far = 200; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
    // light, tone, fog
    TONE.uLitCol.value.set(...L.lit); TONE.uShadeCol.value.set(...L.shade); TONE.uShadeLift.value.set(...L.lift); TONE.uSat.value = L.sat;
    CHAR.uCharTint.value.set(...L.charTint); CHAR.uCharShade.value = L.charShade; CHAR.uSideTint.value.set(...L.sideTint);
    const focus = new THREE.Vector3(...c.look);
    const d = new THREE.Vector3(...L.sunDir).normalize();
    this.sun.position.copy(focus).addScaledVector(d, 25); this.sun.target.position.copy(focus); this.sun.target.updateMatrixWorld();
    this.fog.color.copy(untone(L.fog)); this.fog.near = L.fogNear; this.fog.far = L.fogFar;
    scene.fog = this.fog; scene.background = untone(L.bg);
    for (const t of this.tanks) (t.glow.material as THREE.MeshBasicMaterial).color.set(t === this.tanks[0] ? "#58dcff" : t === this.tanks[1] ? "#3ac6ff" : "#56e0c8").multiplyScalar(L.glow);
    // hide everything that is posed per frame, then show what this shot needs
    for (const x of [this.inky, ...this.people]) x.mesh.visible = false;
    for (const x of [this.inkyShadow, ...this.shadows, ...this.fx, ...this.wet]) x.mesh.visible = false;
    const cpos = cam.position;
    if (shot.loc === "hall") this.poseHall(id, f, s, cpos);
    if (shot.loc === "sea") this.poseSea(f, s, cpos);
    if (shot.loc === "pipe") this.pipeLight.scale.setScalar(1 + 0.3 * ramp(s, shot.a / FPS, shot.b / FPS));
    if (shot.loc === "studio") this.poseBalloon(id === 10 ? balloonAt(f) : 1);
    this.balloon.visible = shot.loc === "studio" && id === 10;
    // Inky
    const o = inkyAt(id, f);
    if (o.visible) {
      const key = `octo|${o.phase.toFixed(2)}|${o.squeeze.toFixed(2)}|${o.expr}|${o.look}|${o.xray}|${o.wave.toFixed(2)}|${o.swim}|${o.blink}|${o.lean}`;
      const tex = cardTex(key, 600, 1000, 1.1, (p) => drawOcto(p, { phase: o.phase, squeeze: o.squeeze, expr: o.expr as Expr, look: o.look, xray: o.xray, wave: o.wave, swim: o.swim, blink: o.blink, lean: o.lean }));
      this.inky.show(tex, o.pos[0], o.pos[1], o.pos[2], o.scale, cpos);
      this.inky.mesh.castShadow = !o.inTank;
      const floorY = shot.loc === "hall" ? (o.inTank ? TANK.y0 + 0.08 : 0) : shot.loc === "sea" ? 0 : -99;
      if (floorY > -50 && o.pos[1] - floorY < 0.4 && o.sink < 0.2) {
        const sh = cardTex("shadow", 256, 128, 1, drawShadow);
        this.inkyShadow.show(sh, "mult", o.pos[0], floorY + 0.006, o.pos[2] + 0.02, 0.9 * o.scale / 0.42, 0.45 * o.scale / 0.42, null);
      }
    }
    this.lid.rotation.x = -lidAt(f);
  }

  private person(i: number, outfit: typeof KEEPER, x: number, z: number, s: number, cpos: THREE.Vector3, opts: { expr?: Expr; look?: number; phase?: number; mode?: "stand" | "stroll"; facing?: -1 | 0 | 1 }, scale = 1) {
    const key = `p|${i}|${opts.expr}|${opts.look}|${(opts.phase ?? 0).toFixed(2)}|${opts.mode}|${opts.facing}`;
    const blink = ((s * 0.63 + i * 0.37) % 2.1) < 0.13;
    const tex = cardTex(key + blink, 600, 1000, 1.1, (p) => bodyFront(p, outfit, { mode: opts.mode ?? "stand", expr: opts.expr ?? "neutral", look: opts.look ?? 0, phase: opts.phase ?? 0, facing: opts.facing ?? 0, blink, seed: 3 + i }));
    this.people[i].show(tex, x, 0, z, scale, cpos);
    const sh = cardTex("shadow", 256, 128, 1, drawShadow);
    this.shadows[i].show(sh, "mult", x, 0.006, z + 0.02, 1.0 * scale, 0.5 * scale, null);
  }

  private poseHall(id: number, f: number, s: number, cpos: THREE.Vector3) {
    // fish swim slow loops in the display tanks
    for (const t of this.tanks) for (const [k, fi] of t.fish.entries()) {
      const ph = s * fi.sp + k * 1.3, dir = Math.cos(ph) > 0 ? 1 : -1;
      const tex = cardTex(`fish|${fi.col}|${fi.stripe}|${((s * 2 + k * 0.3) % 1).toFixed(1)}`, 300, 200, 0.8, (p) => drawFish(p, fi.col, fi.stripe, (s * 2 + k * 0.3) % 1));
      const fc = fi.card as FxCard;
      fc.show(tex, "cut", fi.x + fi.amp * Math.sin(ph), fi.y + 0.08 * Math.sin(ph * 1.7), fi.z, fi.w * dir, fi.w * 0.66, cpos);
    }
    // visitors in daytime
    if (id === 2) {
      this.person(0, KID, 1.6, -3.9, s, cpos, { expr: "grin", look: 0, facing: 1 }, 1);
      this.person(1, PARENT, 2.6, -3.7, s, cpos, { expr: "smile", facing: -1 }, 1);
    }
    if (id === 3) {
      const k = keeperAt(f);
      if (k.visible) this.person(0, KEEPER, k.x, k.z, s, cpos, { expr: k.walking ? "neutral" : "smile_closed" as Expr, mode: k.walking ? "stroll" : "stand", phase: k.phase, facing: k.walking ? 1 : -1 });
    }
    // the wet trail (morning shots), from the tank to the drain
    if (id >= 12) {
      const tex = (i: number) => cardTex(`wet|${i % 4}`, 256, 256, 1, (p) => drawWet(p, i % 4 + 1));
      for (let i = 0; i < this.wet.length; i++) {
        const u = i / (this.wet.length - 1), a = PATH[0], b = PATH[PATH.length - 1];
        const k = Math.min(PATH.length - 1.001, u * (PATH.length - 1)), j = Math.floor(k), q = k - j;
        const x = PATH[j][0] + (PATH[j + 1][0] - PATH[j][0]) * q, z = PATH[j][2] + (PATH[j + 1][2] - PATH[j][2]) * q;
        void a; void b;
        this.wet[i].show(tex(i), "mult", x, 0.005, z, 0.55, 0.45, null, i * 0.7);
      }
      if (id === 12) {
        this.person(0, KEEPER, -0.4, -0.6, s, cpos, { expr: "shock", look: 0.5, facing: 1 });
        this.person(1, KEEPER2, 1.0, -0.2, s, cpos, { expr: "nervous", look: -0.5, facing: -1 });
      }
    }
    // the question mark (shot 8)
    if (id === 8) {
      const q = questionAt(f);
      if (q > 0.01) { const o = inkyAt(8, f).pos; this.fx[0].show(cardTex("q", 300, 340, 1, drawQuestion), "cut", o[0] + 0.05, o[1] + 0.72, o[2], 0.3 * q, 0.34 * q, cpos, 0.15 * Math.sin(s * 3)); }
    }
    // a few drops falling off Inky when he slides down the glass (shot 4)
    if (id === 4 || id === 1 || id === 5) {
      const o = inkyAt(id, f);
      for (let i = 0; i < 4; i++) {
        const ph = (s * 1.3 + i * 0.25) % 1;
        this.fx[1 + i].show(cardTex("bubble", 100, 100, 1, drawBubble), "cut", o.pos[0] + 0.25 * Math.sin(i * 2.3), o.pos[1] + 0.05 + 0.25 * ph, o.pos[2] + 0.1, 0.05 * (1 - ph), 0.05 * (1 - ph), cpos);
      }
    }
  }

  private poseSea(f: number, s: number, cpos: THREE.Vector3) {
    for (const k of this.kelp) {
      const tex = cardTex(`kelp|${k.seed}|${((s * 0.5 + k.seed * 0.1) % 1).toFixed(2)}`, 300, 1000, 0.7, (p) => drawKelp(p, k.seed, (s * 0.5 + k.seed * 0.1) % 1));
      k.c.show(tex, k.x, 0, k.z, k.s, cpos);
    }
    const o = inkyAt(7, f);
    for (let i = 0; i < 8; i++) { // bubbles from the outlet and from Inky
      const ph = (s * 0.8 + i / 8) % 1;
      const src = i < 4 ? [SEA_O[0] + 0.1 * Math.sin(i), SEA_O[1] + 0.5, SEA_O[2] - 1.2] : [o.pos[0], o.pos[1] + 0.5, o.pos[2]];
      this.fx[i].show(cardTex("bubble", 100, 100, 1, drawBubble), "cut", src[0] + 0.15 * Math.sin(ph * 6 + i), src[1] + ph * 2.2, src[2], 0.07 + 0.03 * (i % 3), 0.07 + 0.03 * (i % 3), cpos);
    }
    for (let i = 0; i < 4; i++) { // light shafts from the surface
      this.fx[8 + i].show(cardTex("ray", 128, 512, 1, drawRay), "add", SEA_O[0] - 3 + i * 2.2, SEA_O[1] + 4, SEA_O[2] - 4 - (i % 2) * 2, 1.6, 9, cpos, 0.25, 0.4 + 0.15 * Math.sin(s + i));
    }
  }
}
export const LOC_OF = (id: number) => SHOTS[id - 1].loc;
export { W, SC, smooth };
