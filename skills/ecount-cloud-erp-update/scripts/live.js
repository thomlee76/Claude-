// Live ECOUNT session in headless Chromium. Logs in once, then executes JS command files.
// Usage: EC_P='<password>' node live.js <workdir>
// Company code / ID: ECOUNT_COMPANY_CODE / ECOUNT_ID env (or EC_C / EC_I). Password is never written to disk.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const W = process.argv[2] || '.';
const CMD = path.join(W, 'cmd.js'), OUT = path.join(W, 'out.txt');
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const C = process.env.EC_C || process.env.ECOUNT_COMPANY_CODE;
const I = process.env.EC_I || process.env.ECOUNT_ID;
const P = process.env.EC_P;
const LIFETIME_MIN = Number(process.env.EC_LIFETIME_MIN || 28);
(async () => {
  if (!C || !I || !P) { fs.writeFileSync(OUT, 'FATAL missing company code / ID / password env'); return; }
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, locale: 'ko-KR' });
  const p = await ctx.newPage();
  const st = { failed: new Set(), dialogs: [], mail: null };
  ctx.on('requestfailed', r => { try { st.failed.add(new URL(r.url()).host); } catch {} });
  p.on('dialog', async d => { st.dialogs.push(d.type() + ': ' + d.message()); await d.dismiss(); });
  await p.goto('https://login.ecount.com/Login/KR/', { timeout: 30000, waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(4000);
  await p.fill('#com_code', C);
  await p.fill('#id', I);
  await p.fill('#passwd', P);
  await p.locator('#loginck').check({ force: true }).catch(() => {});   // 저장 [Code, ID]
  // #logintimeinck (출근체크) is deliberately NOT touched.
  await p.click('#save');
  await p.waitForTimeout(12000);
  const body = await p.evaluate(() => document.body.innerText.replace(/\s+/g, ' ').slice(0, 400)).catch(() => '');
  const err = await p.evaluate(() => ({ c: document.querySelector('#error_code')?.value, m: document.querySelector('#error_msg')?.value })).catch(() => ({}));
  fs.writeFileSync(OUT, 'READY ' + new URL(p.url()).host + new URL(p.url()).pathname +
    ' | 2FA=' + body.includes('추가 보안 인증') + ' | ERR=' + JSON.stringify(err) +
    ' | BLOCKED=' + [...st.failed].join(',') + ' | DIALOGS=' + st.dialogs.join('|'));
  const end = Date.now() + LIFETIME_MIN * 60 * 1000;
  while (Date.now() < end) {
    if (fs.existsSync(CMD)) {
      const code = fs.readFileSync(CMD, 'utf8'); fs.unlinkSync(CMD);
      let res;
      try { res = await (new AsyncFunction('p', 'ctx', 'st', code))(p, ctx, st); } catch (e) { res = 'ERR ' + e.message.split('\n')[0]; }
      fs.writeFileSync(OUT, typeof res === 'string' ? res : JSON.stringify(res));
      if (code.includes('//QUIT')) break;
    }
    await new Promise(r => setTimeout(r, 500));
  }
  await b.close();
})().catch(e => fs.writeFileSync(OUT, 'FATAL ' + e.message));
