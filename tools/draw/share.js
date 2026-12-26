// 목록 쪽(질문 모음, 움직임 노트, …)의 공유 그림을 다시 그린다: node share.js   글자는 share/ 폴더의 HTML에서 고친다
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const font = process.env.PRETENDARD_WOFF2 || require.resolve('pretendard/dist/web/variable/woff2/PretendardVariable.woff2');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const f of fs.readdirSync(path.join(__dirname, 'share')).filter((f) => f.endsWith('.html'))) {
    await p.goto('file://' + path.join(__dirname, 'share', f));
    await p.addStyleTag({ content: `@font-face{font-family:P;src:url(file://${font});font-weight:45 920}` });
    await p.evaluate(() => Promise.all([400, 500, 600, 700].map((w) => document.fonts.load(`${w} 30px P`, '가Q')))); await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(__dirname, '../../public/images', f.replace('.html', '.jpg')), type: 'jpeg', quality: 90 });
    console.log(f.replace('.html', '.jpg'));
  }
  await b.close();
})();
