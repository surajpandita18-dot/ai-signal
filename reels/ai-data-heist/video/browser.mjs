// Use a pre-installed headless Chromium if present: /opt/pw-browsers (cloud sessions) or the Playwright cache
// on a Mac (~/Library/Caches/ms-playwright). Otherwise let Remotion download one.
import fs from 'fs';
import os from 'os';
const isDir = (p) => { try { return fs.statSync(p).isDirectory(); } catch { return false; } };
let found = null;
for (const root of ['/opt/pw-browsers', `${os.homedir()}/Library/Caches/ms-playwright`]) {
  if (!isDir(root)) continue;
  for (const d of fs.readdirSync(root).filter((d) => d.startsWith('chromium_headless_shell-') && isDir(`${root}/${d}`)).sort()) {
    for (const sub of fs.readdirSync(`${root}/${d}`)) {
      const p = `${root}/${d}/${sub}/chrome-headless-shell`;
      if (fs.existsSync(p)) found = p;
    }
  }
  if (found) break;
}
export const browserExecutable = process.env.REMOTION_BROWSER || found;
