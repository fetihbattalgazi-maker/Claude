import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { useCurrentFrame } from "remotion";
export const Test: React.FC = () => {
  const f = useCurrentFrame();
  return <ThreeCanvas width={1080} height={1920} camera={{ position: [0, 0, 5], fov: 40 }}>
    <ambientLight intensity={0.5} /><directionalLight position={[2, 3, 4]} intensity={2} />
    <mesh rotation={[0.4, f * 0.05, 0]}><boxGeometry args={[1.5, 1.5, 1.5]} /><meshLambertMaterial color="#e2453c" /></mesh>
  </ThreeCanvas>;
};
