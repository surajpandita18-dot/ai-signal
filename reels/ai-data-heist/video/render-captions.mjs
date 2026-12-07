import {bundle} from '@remotion/bundler';
import {selectComposition, renderMedia} from '@remotion/renderer';
import path from 'path';
import {browserExecutable} from './browser.mjs';
const serveUrl = await bundle({entryPoint: path.resolve('src/entry-Captions.tsx'), publicDir: path.resolve('public')});
const comp = await selectComposition({serveUrl, id: 'Captions', browserExecutable});
await renderMedia({composition: comp, serveUrl, codec: 'prores', proResProfile: '4444', pixelFormat: 'yuva444p10le', imageFormat: 'png', outputLocation: 'out/captions.mov', browserExecutable, concurrency: 6, muted: true,
  onProgress: ({progress}) => { const p = Math.floor(progress * 100); if (p % 10 === 0 && p !== globalThis.__l) { globalThis.__l = p; console.log('captions', p + '%'); } }});
console.log('done out/captions.mov');
