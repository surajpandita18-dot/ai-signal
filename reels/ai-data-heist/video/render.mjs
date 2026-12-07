// node render.mjs [Doc|S1..S4] [startSec endSec]  -> out/<id>.mp4 (silent)
import {bundle} from '@remotion/bundler';
import {selectComposition, renderMedia} from '@remotion/renderer';
import path from 'path';
import {browserExecutable} from './browser.mjs';
const [id = 'Doc', a, b] = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: path.resolve(`src/entry-${id}.tsx`), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id, browserExecutable});
const frameRange = a ? [Math.round(+a * 30), Math.round(+b * 30) - 1] : undefined;
const out = a ? `out/${id}-${a}-${b}.mp4` : `out/${id}.mp4`;
await renderMedia({composition: comp, serveUrl, codec: 'h264', outputLocation: out, browserExecutable, crf: 18, concurrency: 4, frameRange,
  onProgress: ({progress}) => { const p = Math.floor(progress * 100); if (p % 10 === 0 && p !== globalThis.__l) { globalThis.__l = p; console.log(id, p + '%'); } }});
console.log('done', out);
