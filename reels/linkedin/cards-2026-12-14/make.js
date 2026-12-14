// Renders one 1080x1350 LinkedIn card per post (ThinkSafari visual identity).
const { chromium } = require('playwright');
const path = require('path');
const F = 'file://' + path.join(__dirname, 'node_modules/@fontsource');
const cards = [
  // theme: hb = Hidden Bill series (forest + lime); p = paper; k = ink
  { id: 'mon-energy', t: 'hb', kick: 'The Hidden Bill of AI', big: '0.24 Wh', line: 'One AI prompt. About one second of a microwave.', sub: 'Small per prompt. Data centres head for ~1,000 TWh a year by 2030.', src: 'Google, Aug 2025 (median Gemini text prompt) · IEA, 2026' },
  { id: 'tue-water', t: 'hb', kick: 'The Hidden Bill of AI', big: '150 bn L', line: 'Water used by Indian data centres every year.', sub: 'Mostly in water-stressed cities like Mumbai and Chennai.', src: 'CEEW and Systemiq, 2026' },
  { id: 'wed-jevons', t: 'hb', kick: 'The Hidden Bill of AI', two: [['+49%', 'a year', 'AI chip performance per dollar'], ['5x', 'a year', 'frontier training compute']], line: 'Chips get cheaper. Bills still go up.', src: 'Epoch AI · since 2023 and 2020' },
  { id: 'wed-accuracy', t: 'p', kick: 'The AI PM', big: '36%', line: 'of 20-field invoices come out fully right at "95% accuracy" per field.', code: '0.95 ^ 20 = 0.358', src: 'Derived arithmetic · assumes independent field errors' },
  { id: 'thu-sovereign', t: 'hb', kick: 'The Hidden Bill of AI', big: '4,096', line: 'H100 GPUs to train Sarvam-105B.', sub: 'The harder question: paying for the next one, and the one after.', src: 'IndiaAI Mission · Epoch AI' },
  { id: 'thu-jobs', t: 'k', kick: 'Bigger picture', big: '19%', line: 'Employment gap for 22 to 25 year olds in the most AI-exposed jobs.', sub: 'Experienced workers show no comparable shortfall.', src: 'Stanford Digital Economy Lab, Aug 2026' },
  { id: 'fri-karur', t: 'hb', kick: 'The Hidden Bill of AI', big: '₹250', unit: '/ hour', line: 'To film your own hands doing chores, so robots can learn them.', sub: 'Karur, Tamil Nadu.', src: 'NPR · Al Jazeera · MIT Technology Review' },
  { id: 'fri-tools', t: 'p', kick: 'AI in production', two: [['49%', 'all tools loaded', 'right tool picked'], ['74%', 'tools on demand', 'right tool picked']], line: 'Same model. Less in its context.', src: 'Anthropic, Nov 2025 (internal MCP evals, Opus 4)' },
  { id: 'sat-tokens', t: 'hb', kick: 'The Hidden Bill of AI', line: 'The 60-second cost check for any AI feature', code: 'cost per session =\n  calls × ( input tokens × input price\n        + output tokens × output price )\n  ÷ 1,000,000', sub: 'Count reasoning tokens as output. They are billed, never shown.', src: 'OpenAI API docs, reasoning tokens' },
  { id: 'sat-agree', t: 'k', kick: 'Bigger picture', big: '+50%', line: 'How much more often AI models agreed with users than humans did.', sub: 'Users still trusted the agreeable AI more.', src: 'Cheng et al., Stanford · Science, Mar 2026' },
];
const css = `
@font-face{font-family:SG;font-weight:500;src:url(${F}/space-grotesk/files/space-grotesk-latin-500-normal.woff2)}
@font-face{font-family:IN;font-weight:400;src:url(${F}/inter/files/inter-latin-400-normal.woff2)}
@font-face{font-family:IN;font-weight:500;src:url(${F}/inter/files/inter-latin-500-normal.woff2)}
@font-face{font-family:JB;font-weight:500;src:url(${F}/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2)}
@font-face{font-family:JB;font-weight:400;src:url(${F}/jetbrains-mono/files/jetbrains-mono-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:IN;font-variant-ligatures:none}
.pg{position:absolute;inset:0;padding:100px 88px 120px}
.hb{background:#243B35;color:#F5F2EA}.p{background:#F5F2EA;color:#17191C}.k{background:#17191C;color:#F5F2EA}
.brand{font-family:JB;font-weight:500;font-size:24px;letter-spacing:.14em;opacity:.7}
.kick{font-family:JB;font-weight:500;font-size:26px;letter-spacing:.12em;text-transform:uppercase;margin-top:230px}
.hb .kick,.k .kick{color:#C7E36B}.p .kick{color:#243B35}
.big{font-family:SG;font-weight:500;font-size:290px;letter-spacing:-.04em;line-height:.95;margin-top:40px;white-space:nowrap}
.big small{font-size:80px;letter-spacing:-.01em;margin-left:16px}
.hb .big,.k .big{color:#C7E36B}.p .big{color:#243B35}
.line{font-family:SG;font-weight:500;font-size:68px;letter-spacing:-.02em;line-height:1.08;margin-top:46px;text-wrap:balance}
.sub{font-size:42px;line-height:1.38;margin-top:34px;opacity:.82;text-wrap:pretty}
.two{display:flex;gap:56px;margin-top:56px}
.two>div{flex:1;border-top:3px solid currentColor;padding-top:26px}
.two b{display:block;font-family:SG;font-weight:500;font-size:150px;letter-spacing:-.04em;line-height:1}
.hb .two b,.k .two b{color:#C7E36B}.p .two b{color:#243B35}
.two i{display:block;font-style:normal;font-family:JB;font-size:24px;letter-spacing:.08em;text-transform:uppercase;margin-top:18px;opacity:.75}
.two span{display:block;font-size:36px;line-height:1.3;margin-top:10px}
.code{font-family:JB;font-size:34px;line-height:1.45;white-space:pre;margin-top:46px;padding:32px 36px;background:#ECE8DD;color:#17191C;border-radius:2px}
.src{position:absolute;left:88px;right:88px;bottom:100px;font-family:JB;font-size:22px;line-height:1.4;opacity:.62;border-top:2px solid currentColor;padding-top:20px}
`;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const c of cards) {
    const big = c.big ? `<div class="big"${c.big.length>6?' style="font-size:230px"':''}>${c.big}${c.unit ? `<small>${c.unit}</small>` : ''}</div>` : '';
    const two = c.two ? `<div class="two">${c.two.map(([n, u, s]) => `<div><b>${n}</b><i>${u}</i><span>${s}</span></div>`).join('')}</div>` : '';
    const order = c.two ? two + `<div class="line">${c.line}</div>` : big + `<div class="line">${c.line}</div>` + (c.code ? `<div class="code">${c.code}</div>` : '');
    const html = `<html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="pg ${c.t}"><div class="brand">THINKSAFARI</div><div class="kick">${c.kick}</div>${order}${c.sub ? `<div class="sub">${c.sub}</div>` : ''}<div class="src">${c.src}</div></div></body></html>`;
    const fp = path.join(__dirname, 'out', c.id + '.html'); require('fs').writeFileSync(fp, html); await pg.goto('file://' + fp);
    await pg.evaluate(() => document.fonts.ready);
    const over = await pg.evaluate(() => { const s = document.querySelector('.src').getBoundingClientRect().top; return [...document.querySelectorAll('.pg>*:not(.src)')].some(e => e.getBoundingClientRect().bottom > s - 20) || document.body.scrollWidth > 1080; });
    await pg.screenshot({ path: path.join(__dirname, 'out', c.id + '.png') });
    console.log(c.id, over ? 'OVERFLOW' : 'ok');
  }
  await b.close();
})();
