import {bundle} from '@remotion/bundler';
import {selectComposition, renderMedia} from '@remotion/renderer';
import path from 'path';
import {browserExecutable} from './browser.mjs';
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts'), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id: 'Reel', browserExecutable});
await renderMedia({composition: comp, serveUrl, codec: 'h264', outputLocation: 'out/silent.mp4', browserExecutable, crf: 18, concurrency: 3,
  onProgress: ({progress}) => { const p = Math.floor(progress * 100); if (p % 5 === 0 && p !== globalThis.__last) { globalThis.__last = p; console.log('progress ' + p + '%'); } }});
console.log('done: out/silent.mp4');
