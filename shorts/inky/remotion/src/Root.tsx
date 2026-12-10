import React from "react";
import { Composition } from "remotion";
import { Test } from "./Test";
import { OctoTest } from "./OctoTest";
import { InkyShort, INKY_FRAMES, INKY_W, INKY_H } from "./inky/Inky";
export const Root: React.FC = () => (<>
  <Composition id="Test" component={Test} durationInFrames={30} fps={30} width={1080} height={1920} />
  <Composition id="OctoTest" component={OctoTest} durationInFrames={1} fps={30} width={1600} height={1100} />
  <Composition id="Inky" component={InkyShort} durationInFrames={INKY_FRAMES} fps={30} width={INKY_W} height={INKY_H} />
</>);
