// Payroll Africa docs (gardaworld bench): shows the client companies (Garda ...) as "CoaleTech ..." in screenshots by rewriting the live DOM.
// Inside tab.run, after the page has loaded (and again after every navigation):
//   const src = await Bun.file("/Users/mac/ERPNext/coale_docs/.authoring/mask-payroll.js").text();
//   await page.evaluate(src);
// It masks text nodes, input values, placeholder/title/alt/aria-label attributes, the document title and
// same-origin iframes (print previews), then keeps a MutationObserver running so Vue re-renders stay masked.
// Always call `await page.evaluate(() => window.__mask())` just before each screenshot.
(() => {
  const MAP = [[/GARDA\s*WORLD/gi, "CoaleTech"], [/GARDA/g, "COALETECH"], [/\bGarda\b/g, "CoaleTech"], [/ - (GAG|GMZ|GA|GB|GD|GK|GM|GN|GR|GT|GU|GZ)\b/g, " - CT"], [/\b[AP]\d{9}[A-Z]\b/g, "P000000000A"]];
  const fix = (s) => MAP.reduce((a, [r, t]) => a.replace(r, t), s);
  const ATTRS = ["title", "alt", "aria-label", "data-value", "placeholder"];
  const run = (doc) => {
    if (!doc.body) return;
    const w = doc.createTreeWalker(doc.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) { const v = fix(n.nodeValue); if (v !== n.nodeValue) n.nodeValue = v; }
    doc.querySelectorAll("input,textarea").forEach((e) => { const v = fix(e.value || ""); if (v !== e.value) e.value = v; });
    doc.querySelectorAll(ATTRS.map((a) => `[${a}]`).join(",")).forEach((e) => ATTRS.forEach((a) => { const v = e.getAttribute(a); if (v && fix(v) !== v) e.setAttribute(a, fix(v)); }));
    doc.title = fix(doc.title);
    doc.querySelectorAll("iframe").forEach((f) => { try { run(f.contentDocument); } catch (_) {} });
  };
  window.__mask = () => run(document);
  if (!window.__maskObs) {
    let t; window.__maskObs = new MutationObserver(() => { clearTimeout(t); t = setTimeout(window.__mask, 30); });
    window.__maskObs.observe(document.documentElement, { childList: true, subtree: true, characterData: true });
  }
  window.__mask();
})();
