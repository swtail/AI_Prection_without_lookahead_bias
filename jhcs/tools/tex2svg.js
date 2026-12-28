// stdin: JSON [{tex, display}] -> stdout: JSON [{svg, w, h, d, err}] in em units (d = depth below baseline)
const path = require('path'), root = path.join(__dirname, '..');
const lib = require(path.join(root, 'node_modules/mathjax'));
(async () => {
  const items = JSON.parse(require('fs').readFileSync(0, 'utf8'));
  const MathJax = await lib.init({ loader: { load: ['input/tex', 'output/svg'] }, output: { font: 'mathjax-stix2' },
    svg: { fontCache: 'none', linebreaks: { inline: false } }, startup: { typeset: false } });
  const A = MathJax.startup.adaptor, out = [];
  for (const { tex, display } of items) {
    const n = await MathJax.tex2svgPromise(tex, { display });
    const s = A.outerHTML(A.tags(n, 'svg')[0]);
    const [, y, w, h] = s.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number);
    const e = s.match(/data-mjx-error="([^"]+)"/);
    out.push({ svg: s.replace(/<svg /, '<svg data-ok="1" '), w: w / 1000, h: h / 1000, d: (y + h) / 1000, err: e ? e[1] : null });
  }
  process.stdout.write(JSON.stringify(out), () => process.exit(0));
})().catch(e => { console.error(e); process.exit(1); });
