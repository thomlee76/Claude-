const rows = p.locator('tbody tr:visible').filter({ hasText: '2026년' });
const n = await rows.count(); st.out = [];
const grab = () => p.evaluate(() => { const d = [...document.querySelectorAll('.ui-dialog')].filter(x => x.offsetParent).pop(); if (!d) return ''; let t = d.innerText; d.querySelectorAll('iframe').forEach(f => { try { t += '\n' + f.contentDocument.body.innerText; } catch (e) {} }); return t; });
for (let i = 0; i < Math.min(n, 20); i++) {
  const r = rows.nth(i);
  const cells = await r.locator('td').allInnerTexts();
  const head = cells.map(c => c.trim().replace(/\s+/g, ' ')).filter(Boolean).join(' | ');
  let body = '';
  try {
    await r.locator('td').nth(4).locator('a').first().click({ timeout: 6000 });
    for (let k = 0; k < 24; k++) { await p.waitForTimeout(500); body = await grab(); if (body.length > 300) break; }
    await p.waitForTimeout(700); body = await grab();
    await p.locator('button:visible', { hasText: /^닫기$/ }).last().click({ timeout: 5000 });
    await p.waitForTimeout(600);
  } catch (e) { body = 'ERR ' + e.message.split('\n')[0]; }
  st.out.push('##### ' + (i + 1) + ' ' + head + '\n' + body.replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n').slice(0, 3500));
}
return 'rows ' + n + ' saved ' + st.out.length + ' dialogs ' + await p.locator('.ui-dialog:visible').count() + ' pages ' + ctx.pages().length + ' url ' + p.url().slice(0,50);
