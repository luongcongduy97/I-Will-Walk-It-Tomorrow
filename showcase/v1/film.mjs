// Records the shots from the running game, one frame at a time. The game never sees a real clock: requestAnimationFrame, performance.now and CSS animations are all stepped by hand.
// node film.mjs --preview            five small frames per shot, one contact sheet
// node film.mjs [--only S05,S08]     full recording into OUT/clips/<id>/00000.jpg
import http from 'http'; import fs from 'fs'; import path from 'path'; import { execFileSync } from 'child_process'; import { createRequire } from 'module'; import { fileURLToPath } from 'url';
import { SHOTS, W, H, FPS, HANDLE } from './shots.mjs'; import { KIT, ACTS } from './acts.mjs';
const here = path.dirname(fileURLToPath(import.meta.url)), arg = k => { const i = process.argv.indexOf('--' + k); return i < 0 ? null : process.argv[i + 1] || true; };
const OUT = process.env.OUT || path.join(here, 'out'), PRE = process.argv.includes('--preview'), only = arg('only') ? arg('only').split(',') : null, JOBS = +(arg('jobs') || 1), part = +(arg('part') || 0);
let pw; try { pw = await import('playwright'); } catch { pw = createRequire('/opt/node22/lib/node_modules/')('playwright'); } const chromium = pw.chromium || pw.default.chromium;
// The numbers on the footprints are drawn for a camera far above; the film goes close, so the served copy gets the same numbers four times sharper. The game file itself is not touched.
const html = fs.readFileSync(path.join(here, '../../index.html'), 'utf8').replace("atlas(90, 10, 64, (g, i, n) =>", "atlas(90, 10, 256, (g, i, n) =>").replace('700 ${i > 9 ? 40 : 46}px "Atkinson', '700 ${i > 9 ? 160 : 184}px "Atkinson').replace("g.fillText(i, n / 2, n / 2 + 3); }); at.colorSpace", "g.fillText(i, n / 2, n / 2 + 12); }); at.colorSpace"), srv = http.createServer((q, r) => { r.setHeader('content-type', 'text/html'); r.end(html); }).listen(0);
const list = SHOTS.filter(s => !only || only.includes(s.id)).filter((s, i) => JOBS < 2 || i % JOBS === part);
const CLOCK = () => {
  let now = 1000, q = [], id = 0, s = 7; const T = window.__T = { v: 0 };
  Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; T.seed = n => { s = n; };
  window.requestAnimationFrame = f => { q.push([++id, f]); return id; }; window.cancelAnimationFrame = i => { q = q.filter(a => a[0] !== i); }; performance.now = () => now;
  T.run = dt => { now += dt * 1000; const l = q; q = []; for (const [, f] of l) f(now); };              // dt: seconds of game time
  const at = new WeakMap(); T.css = dt => { for (const a of document.getAnimations()) { if (!at.has(a)) { at.set(a, 0); try { a.pause(); } catch (e) {} } const t = at.get(a) + dt * 1000; at.set(a, t); const e = a.effect && a.effect.getComputedTiming().endTime; try { if (t >= e) a.finish(); else a.currentTime = t; } catch (e) {} } };
};
const PW = PRE ? 960 : W, PH = PRE ? 540 : H;
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--hide-scrollbars', '--disable-gpu-vsync'] });
let sheet = [];
for (const s of list) {
  const t0 = Date.now(), page = await browser.newPage({ viewport: { width: PW, height: PH } }); page.on('pageerror', e => console.log(s.id, 'PAGE ERROR', e.message)); page.setDefaultTimeout(240000); if (PRE) page.on('console', m => { if (m.type() === 'log' || m.type() === 'error') console.log(s.id, m.text().slice(0, 200)); });
  await page.addInitScript(CLOCK); await page.addInitScript(() => { try { localStorage.setItem('walk-tomorrow.options', JSON.stringify({ gfx: 'high', mute: true, calm: false })); } catch (e) {} });
  await page.goto(`http://localhost:${srv.address().port}/?debug&webgl`); await page.waitForFunction(() => { if (!window.__walk) return false; return true; }, null, { polling: 100 });
  await page.evaluate(() => document.fonts.ready); await page.evaluate(KIT, { scale: PW / 1920 }); await page.evaluate(`window.__ACT = (${ACTS[s.id].toString()})`);
  await page.evaluate(d => { __F.D = d; __F.act = __ACT(__F, __walk); __F.begin(); }, s.dur);
  const N = Math.round(s.dur * FPS), next = SHOTS[SHOTS.indexOf(s) + 1], total = PRE ? N : N + (next && next.cut === 'roll' ? HANDLE : 0), dir = path.join(OUT, PRE ? 'preview' : 'clips', s.id); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const cdp = await page.context().newCDPSession(page), want = PRE ? [0, .25, .5, .75, .98].map(u => Math.round(u * (N - 1))) : null;
  if (PRE) console.log(s.id, 'start', await page.evaluate(() => __F.log()));
  for (let i = 0; i < total; i++) {
    const draw = !want || want.includes(i); await page.evaluate(([i, d]) => __F.frame(i, d), [i, draw]); if (!draw) continue;
    const { data } = await cdp.send('Page.captureScreenshot', { format: 'jpeg', quality: PRE ? 88 : 95, optimizeForSpeed: true }); const f = path.join(dir, String(i).padStart(5, '0') + '.jpg'); fs.writeFileSync(f, Buffer.from(data, 'base64')); if (PRE) sheet.push(f);
  }
  if (PRE) console.log(s.id, await page.evaluate(() => __F.log()));
  fs.mkdirSync(path.join(OUT, 'events'), { recursive: true }); fs.writeFileSync(path.join(OUT, 'events', s.id + '.json'), await page.evaluate(() => JSON.stringify(__F.evs)));
  console.log(s.id, PRE ? 'preview' : total + ' frames', ((Date.now() - t0) / 1000).toFixed(0) + ' s'); await page.close();
}
await browser.close(); srv.close();
if (PRE && sheet.length) { const rows = list.length, args = sheet.flatMap(f => ['-i', f]); const lay = sheet.map((f, i) => `${i % 5 * 480}_${Math.floor(i / 5) * 270}`).join('|');
  execFileSync('ffmpeg', ['-v', 'error', '-y', ...args, '-filter_complex', sheet.map((f, i) => `[${i}]scale=480:270,drawtext=text='${path.basename(path.dirname(f))}':x=8:y=8:fontsize=26:fontcolor=white:box=1:boxcolor=black@.6[v${i}]`).join(';') + ';' + sheet.map((f, i) => `[v${i}]`).join('') + `xstack=inputs=${sheet.length}:layout=${lay}`, '-frames:v', '1', '-q:v', '3', path.join(OUT, `sheet${JOBS > 1 ? part : ''}.jpg`)]); console.log('sheet', rows, 'rows'); }
