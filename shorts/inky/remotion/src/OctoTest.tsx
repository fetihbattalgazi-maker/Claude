import React, { useCallback } from "react";
import { AbsoluteFill } from "remotion";
import { Pen, bodyFront } from "./inky/toon";
import { drawOcto, drawFish, drawQuestion, drawKelp, KEEPER } from "./inky/chars";
const C: React.FC<{ draw: (p: Pen) => void; w?: number; h?: number }> = ({ draw, w = 600, h = 1000 }) => {
  const ref = useCallback((c: HTMLCanvasElement | null) => { if (c) { const g = c.getContext("2d")!; g.clearRect(0, 0, w, h); draw(new Pen(g)); } }, [draw, w, h]);
  return <canvas ref={ref} width={w} height={h} style={{ width: w / 2, height: h / 2, background: "#9ab" }} />;
};
export const OctoTest: React.FC = () => (
  <AbsoluteFill style={{ background: "#fff", flexDirection: "row", flexWrap: "wrap", gap: 6 }}>
    <C draw={(p) => drawOcto(p, { phase: 0.1, expr: "smile" })} />
    <C draw={(p) => drawOcto(p, { phase: 0.4, expr: "grin", wave: 1 })} />
    <C draw={(p) => drawOcto(p, { phase: 0.2, squeeze: 1, expr: "nervous" })} />
    <C draw={(p) => drawOcto(p, { phase: 0.3, xray: 1, expr: "neutral" })} />
    <C draw={(p) => drawOcto(p, { phase: 0.6, swim: 1, expr: "grin" })} />
    <C draw={(p) => bodyFront(p, KEEPER, { mode: "stand", expr: "neutral" })} />
    <C draw={(p) => drawFish(p, "#f2c230", "#ffffff", 0.2)} w={300} h={200} />
    <C draw={(p) => drawQuestion(p)} w={300} h={340} />
    <C draw={(p) => drawKelp(p, 1, 0.3)} w={300} h={1000} />
  </AbsoluteFill>
);
