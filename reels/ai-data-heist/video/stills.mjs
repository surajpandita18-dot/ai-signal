// node stills.mjs S2 182.5 190 201.3   -> stills/S2/t182.50.png ... (half scale, seconds on the global timeline)
import {bundle} from '@remotion/bundler';
import {selectComposition, renderStill} from '@remotion/renderer';
import fs from 'fs';
import path from 'path';
import {browserExecutable} from './browser.mjs';
const [id, ...secs] = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: path.resolve(`src/entry-${id}.tsx`), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id, browserExecutable});
fs.mkdirSync(`stills/${id}`, {recursive: true});
for (const s of secs.map(Number)) {
  const out = `stills/${id}/t${s.toFixed(2)}.png`;
  await renderStill({composition: comp, serveUrl, frame: Math.round(s * 30), output: out, scale: 0.5, browserExecutable});
  console.log('ok', out);
}
