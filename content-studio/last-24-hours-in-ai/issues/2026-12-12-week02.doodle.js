// Last 7 days in AI · Week 02 · doodle format. Render: node weekly-doodle.js issues/2026-12-12-week02.doodle.js
// Experiment W02: 4 stories instead of 6 (shorter carousel → more people reach the end?).
// Facts checked on the source pages on 12 Dec 2026 (00:30 IST). Screenshots in issues/shots-week02/.
module.exports = {
  week: 2, range: '5–11 Dec 2026',
  cover: {
    title: '4 AI Stories That Actually Mattered This Week', size: 104,
    sub: 'Fewer stories, more signal.<br>How many did you catch?',
    doodle: ({ svg, T, st, sf, R, B, Y, K }) => svg(`
      ${[['01', '#fff'], ['02', Y], ['03', '#E2ECFD'], ['04', '#FDE2E2']].map(([n, c], k) => `<rect x="${70 + k * 195}" y="${110 + (k % 2) * 30}" width="165" height="210" rx="18" ${sf(c)} transform="rotate(${[-4, 3, -2, 4][k]} ${152 + k * 195} 215)"/>${T(152 + k * 195, 200 + (k % 2) * 30, n, 54, 800)}<path d="M${100 + k * 195} ${255 + (k % 2) * 30} L${205 + k * 195} ${255 + (k % 2) * 30} M${100 + k * 195} ${285 + (k % 2) * 30} L${180 + k * 195} ${285 + (k % 2) * 30}" ${st} stroke-width="6"/>`).join('')}
      <circle cx="770" cy="90" r="46" ${sf(R)}/>${T(770, 103, '!', 44, 800, 'middle', '#fff')}
      ${T(450, 420, 'less scrolling. same signal.', 28, 700)}`, 460)
  },
  stories: [
    {
      title: 'Your AI Agents Can Finally Share Notes', size: 80,
      text: 'OpenAI, Microsoft, Nvidia and Notion signed an “interoperable context” letter: your documents and skills should move between AI agents. Your chats and memories? Those can stay locked in.',
      doodle: ({ svg, T, st, sf, R, B, Y, K }) => svg(`
        <rect x="40" y="90" width="210" height="150" rx="20" ${sf('#E2ECFD')}/>${T(145, 175, 'AGENT A', 30, 800)}
        <rect x="650" y="90" width="210" height="150" rx="20" ${sf(Y)}/>${T(755, 175, 'AGENT B', 30, 800)}
        <path d="M265 150 L630 150" ${st} marker-end="url(#ah)"/>
        <rect x="370" y="98" width="160" height="70" rx="10" ${sf('#fff')}/>${T(450, 142, 'docs, skills', 24, 800)}
        <rect x="380" y="250" width="140" height="95" rx="14" ${sf(R)}/><path d="M410 250 L410 215 Q410 185 450 185 Q490 185 490 215 L490 250" ${st} stroke-width="8"/>
        ${T(450, 310, 'memories', 24, 800, 'middle', '#fff')}${T(450, 385, 'stay behind', 26, 700)}`, 400),
      shot: 'shots-week02/agents.png', cite: 'TNW, on the letter + Bloomberg report · 7 Dec 2026', real: 3, realNote: 'a letter, not a standard yet'
    },
    {
      title: 'The Shovel Seller Had A Very Good Quarter', size: 80,
      text: 'Everyone’s digging for AI gold. Broadcom sells the shovels: its AI chip revenue jumped 245% in a year to $22.3bn. Asked about 2028, its CEO said: “I’m not answering that question.”',
      doodle: ({ svg, T, st, sf, R, B, K }) => svg(`<path d="M120 300 L780 300" ${st}/>
        <rect x="200" y="235" width="160" height="65" ${sf('#fff')}/>${T(280, 215, 'a year ago', 30, 700)}${T(280, 345, 'Q4 2025', 24, 800)}
        <rect x="540" y="70" width="160" height="230" ${sf(R)}/>${T(620, 50, '$22.3bn', 40, 800)}${T(620, 345, 'Q4 2026', 24, 800)}
        <path d="M400 220 Q470 150 525 125" ${st} marker-end="url(#ah)"/>${T(400, 115, '+245%', 34, 800, 'middle', B)}`, 370),
      shot: 'shots-week02/broadcom.png', cite: 'Broadcom Q4 results, via TNW · 10–11 Dec 2026', real: 5, realNote: 'company’s own results'
    },
    {
      title: 'AI Is Starting To Help Build Its Own Successor', size: 74,
      text: 'Anthropic says its newest internal model sometimes finds an improvement to AI on its own, start to finish. So it now rates the risk from “AI building AI” as uncertain, and misalignment risk as low but rising.',
      doodle: ({ svg, T, st, sf, R, B, Y, K }) => svg(`
        <rect x="70" y="80" width="260" height="200" rx="24" ${sf(Y)}/>${T(200, 170, 'TODAY’S', 32, 800)}${T(200, 210, 'MODEL', 32, 800)}
        <path d="M345 180 L540 180" ${st} marker-end="url(#ah)"/>${T(442, 150, 'helps build', 24, 700)}
        <rect x="560" y="80" width="260" height="200" rx="24" ${sf('#fff')} stroke-dasharray="14 10"/>${T(690, 170, 'THE NEXT', 32, 800)}${T(690, 210, 'ONE?', 32, 800, 'middle', R)}
        ${T(450, 350, 'risk: “uncertain”, in their own words', 26, 700)}`, 380),
      shot: 'shots-week02/risk.png', cite: 'Anthropic, “Updating the alignment and AI R&D risk assessments” · 10 Dec 2026', real: 4, realNote: 'the lab’s own assessment'
    },
    {
      title: 'Your Meetings, Now In Rupees', size: 84,
      text: 'Fireflies.ai, the AI note-taker, says India is its second-largest market. It’s exploring cheaper rupee pricing, and opens preorders in January for a ~$150 card-sized recorder.',
      doodle: ({ svg, T, st, sf, R, B, Y, K }) => svg(`
        <circle cx="230" cy="190" r="120" ${sf(Y)}/>${T(230, 232, '₹', 120, 800)}
        <rect x="500" y="90" width="300" height="190" rx="22" ${sf('#fff')}/>
        <path d="M540 185 l20 -40 l20 70 l20 -90 l20 110 l20 -60 l20 30 l20 -20 l20 10 l20 -5 l20 0" ${st} stroke="${R}"/>
        ${T(650, 255, 'FLY · ~$150', 26, 800)}${T(450, 355, 'cheaper plans: still a plan', 26, 700)}`, 380),
      shot: 'shots-week02/fireflies.png', cite: 'Inc42 interview with CEO Krish Ramineni · 10 Dec 2026', real: 3, realNote: 'plans, not launched'
    },
  ],
  verdict: {
    sub: 'What got the noise this week, and what deserved it.',
    over: [{ t: 'Agent “standards” letters', why: 'A letter isn’t a standard. Yet.' }, { t: 'Far-off AI chip forecasts', why: 'Even the CEO won’t talk about 2028.' }],
    under: [{ t: 'A lab saying “uncertain” out loud', why: 'Rare honesty about its own risk.' }, { t: 'Rupee pricing for AI tools', why: 'In India, price decides adoption.' }],
    ask: 'Disagree? Comment the one you’d swap.'
  },
  take: {
    title: 'Portability is the new pricing.',
    p: ['This week the big four agreed your files and skills should move between AI agents. Your memories didn’t make the cut.',
      'At work, the hardest part of switching tools is never the features. It’s the context you’d have to rebuild.',
      'For Indian AI founders: <b>make leaving easy, and people will trust you enough to stay.</b>']
  },
  quiz: { q: 'Broadcom’s AI chip revenue grew how much in a year?', size: 70, options: ['About 45%', 'About 145%', 'About 245%'], answer: 'C' }
};
