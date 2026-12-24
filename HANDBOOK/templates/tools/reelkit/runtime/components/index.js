// Component registry: the "type" names used in timeline.json.
import * as F from './fields.js';
import * as M from './math.js';
import * as G from './graph.js';
import * as U from './ui.js';
import * as C from './captions.js';
import * as X from './fx.js';
import * as P from './prison.js';
import * as LA from './lineart.js';
import * as PL from './paperlab.js';
import * as SIM from './sim.js';
import * as CL from './collage.js';
import * as DOC from './doc.js';
import * as DFX from './docfx.js';
import * as KIN from './kinetic.js';
import * as EX from './explain.js';
import * as NB from './notebook.js';
export const REG = {
  // background fields + full-frame effects
  'bg.grid': F.grid, 'bg.studio': F.studio, 'bg.space': F.space, 'bg.night': F.night, 'bg.plate': F.plate, 'bg.fill': F.fill,
  'fx.lift': F.lift, 'fx.vignette': F.vignette, 'fx.grain': F.grain, 'fx.strobe': F.strobe, 'fx.smoke': F.smoke, 'fx.embers': F.embers,
  // maths
  'formula.strip': M.strip, 'formula': M.formula, 'math': U.mathLabel,
  // diagram
  'node': G.node, 'wire': G.wire, 'pulse': G.pulse, 'layers': G.layers, 'layers.mini': G.mini, 'heatmap': G.heatmap,
  'vector': G.vector, 'scatter': G.scatter, 'typewriter': G.typewriter, 'path': G.path, 'dot': G.dotC,
  // UI
  'chat': U.chat, 'counter': U.counter, 'bars': U.bars, 'progress': U.progress, 'pill': U.pill, 'source': U.source,
  'brackets': U.brackets, 'figma.box': U.figmaBox, 'card': U.card, 'image.card': U.imageCard, 'footage': U.footage,
  'title': U.title, 'text.parts': U.textParts, 'text': U.label,
  // captions + loop
  'captions': C.captions, 'seam': X.seam,
  // digital prison (dark CG): orb / prop swarm, terminal quote card, date tag
  'orbs': P.orbs, 'terminal': P.terminal, 'datetag': P.datetag,
  // line art (lineart-black): stick figures, drawn-on icons and strokes, typed serif caption, scatter + fits, tree, clusters, meter, chips, marker headline
  'stick': LA.stick, 'icon': LA.icon, 'stroke': LA.stroke, 'caption.type': LA.captype, 'scatter.fit': LA.scatterfit, 'tree': LA.tree,
  'clusters': LA.clusters, 'meter': LA.meter, 'chip': LA.chip, 'marker': LA.marker, 'bg.paper': LA.paper,
  // paper lab (studio-dark): bevelled 3D-ish explainer props
  'book.stack': PL.books, 'crowd': PL.crowd, 'hourglass': PL.hourglass, 'chapter.pill': PL.chapter, 'bg.band': PL.band, 'paper.page': PL.page,
  'keycaps': PL.keycaps, 'tubes': PL.tubes, 'trend': PL.trend, 'rack': PL.rack, 'cubes': PL.cubes, 'gauge': PL.gauge, 'experts': PL.experts,
  'dotgrid': PL.dotgrid, 'stat.pair': PL.statpair, 'app.chat': PL.appchat, 'rank.list': PL.ranklist, 'size.compare': PL.sizecmp,
  // simulations (@simulateitnow look)
  'sim.collapse': SIM.collapse,
  'col.set': CL.set, 'col.prop': CL.prop, 'col.bwplate': CL.bwplate, 'col.phone': CL.phone, 'col.cursor': CL.cursor,
  'col.head': CL.head, 'col.doodle': CL.doodle, 'col.doc': CL.doc, 'col.choices': CL.choices,
  'col.stack': CL.stack, 'col.bighead': CL.bighead, 'col.mascot': CL.mascot, 'col.dock': CL.dock, 'col.bubble': CL.bubble, 'col.crt': CL.crt,
  'col.folders': CL.folders, 'col.stairs': CL.stairs, 'col.hover': CL.hover, 'col.patternlock': CL.patternlock, 'col.bankphone': CL.bankphone, 'col.cutout': CL.cutout, 'col.icon3d': CL.icon3d,
  'doc.media': DOC.media, 'doc.halftone': DOC.halftone, 'doc.word': DOC.word, 'doc.trans': DOC.trans, 'doc.grid': DOC.grid, 'doc.pill': DOC.pill,
  'doc.wall': DOC.wall, 'doc.hud': DOC.hud, 'doc.pay': DOC.pay, 'doc.photo': DOC.photo, 'doc.paper': DOC.paper, 'doc.feed': DOC.feed, 'doc.frame': DOC.frame,
  // doc look effects (docfx.js, r13 @attentioncompound look)
  'doc.strobe': DFX.strobe, 'doc.beamcard': DFX.beamcard, 'doc.handlecard': DFX.handlecard, 'doc.torn': DFX.torn, 'doc.sticker': DFX.sticker,
  'doc.vhs': DFX.vhs, 'doc.money': DFX.money, 'doc.logo': DFX.logo, 'doc.records': DFX.records, 'doc.ruler': DFX.ruler, 'doc.hudframe': DFX.hudframe,
  'doc.fishwall': DFX.fishwall, 'doc.band': DFX.band,
  // kinetic-type look (kinetic.js, r16 @prasoonnnnnnnn ref)
  'kin.sentence': KIN.sentence, 'kin.scramble': KIN.scramble, 'kin.echo': KIN.echo, 'kin.track': KIN.track, 'kin.receipt': KIN.receipt, 'kin.chart': KIN.chart,
  // explain look (explain.js, r21b @jai4z ref): paper, halftone cut-outs, condensed heads, caption chips, red card, stamps, receipts
  'ex.paper': EX.paper, 'ex.head': EX.head, 'ex.caps': EX.caps, 'ex.cut': EX.cut, 'ex.red': EX.red, 'ex.stamp': EX.stamp, 'ex.box': EX.box,
  'ex.big': EX.big, 'ex.people': EX.people, 'ex.doc': EX.doc, 'ex.tag': EX.tag, 'ex.clip': EX.clip, 'ex.list': EX.list, 'ex.quote': EX.quote, 'ex.flyers': EX.flyers, 'ex.tl': EX.tl,
  // notebook look (notebook.js, r23 @drharis.rana ref): wall, lined sheets, typewriter, polaroids, tapes, clippings, arrows, charts
  'nb.wall': NB.wall, 'nb.sheet': NB.sheet, 'nb.type': NB.type, 'nb.big': NB.big, 'nb.tape': NB.tape, 'nb.polaroid': NB.polaroid, 'nb.clip': NB.clip,
  'nb.arrow': NB.arrow, 'nb.chart': NB.chart, 'nb.price': NB.price, 'nb.search': NB.search, 'nb.answer': NB.answer, 'nb.links': NB.links, 'nb.disc': NB.disc, 'nb.pic': NB.pic, 'nb.net': NB.net, 'nb.ring': NB.ring,
  'slabs': PL.slabs, 'slab.bars': PL.slabbars, 'recipe.grid': PL.recipe, 'link.list': PL.linklist, 'captions.cards': PL.capcards,
};
