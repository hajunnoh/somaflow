// out/의 SVG를 PNG로 바꾼다: node render.js 이름-l:1600x900 ...  글꼴은 pretendard 패키지에서 읽는다
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const font = process.env.PRETENDARD_WOFF2 || require.resolve('pretendard/dist/web/variable/woff2/PretendardVariable.woff2');
(async () => {
  const b = await chromium.launch(), jobs = process.argv.slice(2);
  while (jobs.length) await Promise.all(jobs.splice(0, 12).map(async (j) => {
    const [n, size] = j.split(':'), [w, h] = size.split('x').map(Number), f = path.join(__dirname, 'out', n);
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    fs.writeFileSync(f + '.html', `<!doctype html><meta charset=utf-8><style>@font-face{font-family:'Pretendard Variable';src:url(file://${font}) format('woff2');font-weight:45 920}*{margin:0}svg{display:block}</style>` + fs.readFileSync(f + '.svg', 'utf8'));
    await p.goto('file://' + f + '.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({ path: f + '.png' }); await p.close(); fs.unlinkSync(f + '.html');
  }));
  await b.close();
})();
