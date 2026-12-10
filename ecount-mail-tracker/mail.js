// Live ECOUNT webmail session in headless Chromium: direct login at wmail.ecount.com, then runs JS command files.
// Usage: node mail.js <workdir>   (password only from env ECOUNT_MAIL_PW; never written to disk)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const W = process.argv[2] || '.';
const CMD = path.join(W, 'cmd.js'), OUT = path.join(W, 'out.txt');
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const E = process.env.ECOUNT_MAIL || 'thomlee@sghealthcare.com';
const P = process.env.ECOUNT_MAIL_PW;
const LIFETIME_MIN = Number(process.env.EC_LIFETIME_MIN || 25);
(async () => {
  if (!P) { fs.writeFileSync(OUT, 'FATAL no ECOUNT_MAIL_PW in environment'); return; }
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'ko-KR' });
  const p = await ctx.newPage();
  const st = { failed: new Set(), dialogs: [] };
  ctx.on('requestfailed', r => { try { st.failed.add(new URL(r.url()).host); } catch {} });
  p.on('dialog', async d => { st.dialogs.push(d.type() + ': ' + d.message().slice(0, 120)); await d.dismiss(); });
  await p.goto('https://wmail.ecount.com', { timeout: 30000, waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(3000);
  await p.fill('#email', E);
  await p.fill('#passwd', P);
  await p.click('#save');
  await p.waitForTimeout(12000);
  const body = await p.evaluate(() => document.body.innerText.replace(/\s+/g, ' ').slice(0, 300)).catch(() => '');
  const stillLogin = await p.locator('#passwd:visible').count();
  fs.writeFileSync(OUT, 'READY ' + new URL(p.url()).host + new URL(p.url()).pathname + ' | TITLE=' + (await p.title()) +
    ' | LOGINFORM=' + stillLogin + ' | 2FA=' + /추가 보안 인증|인증코드|인증번호/.test(body) +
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
})().catch(e => fs.writeFileSync(OUT, 'FATAL ' + e.message.split('\n')[0]));
