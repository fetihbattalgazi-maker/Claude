// usage: node stills.mjs <prefix> <f1,f2,...> [scale]  (bundles once, renders every frame as a JPEG)
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const [prefix, frames, scale = "0.5"] = process.argv.slice(2);
const B = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const chromiumOptions = { gl: "swangle" };
const inputProps = process.env.POST ? { post: JSON.parse(process.env.POST) } : {};
const composition = await selectComposition({ serveUrl, id: "Inky", browserExecutable: B, chromiumOptions, inputProps });
for (const f of frames.split(",").map(Number)) {
  const t0 = Date.now();
  await renderStill({ serveUrl, composition, frame: f, output: `out/${prefix}${f}.jpg`, imageFormat: "jpeg", jpegQuality: 85, scale: Number(scale), inputProps, browserExecutable: B, chromiumOptions });
  console.log(f, ((Date.now() - t0) / 1000).toFixed(1) + "s");
}
