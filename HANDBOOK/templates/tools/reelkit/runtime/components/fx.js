// Seam-loop helper: replays the opening scene(s) on a clock that ends exactly on frame 0, so the last frame hands over to the
// first without a visible jump. {replay: [scene ids], fade: [a, b] (scene-local, the cross-fade in), clock: "loop" (t - DUR) | "zero" (frozen frame 0)}
import { seg } from '../core.js';
export function seam(t, p, R) {
  const a = p.fade ? seg(t, p.fade[0], p.fade[1]) : 1; if (a <= 0) return;
  const abs = p.clock === 'zero' ? 0 : R.abs - R.dur;
  R.ctx.save(); R.replay(p.replay || [], abs, a * R.ctx.globalAlpha); R.ctx.restore();
}
