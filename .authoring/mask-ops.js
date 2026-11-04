// GuardaOps / Journey Management / K9SMS docs (gardaworld and karmobs benches): renders client names as "CoaleTech" in screenshots.
// Same procedure as mask-payroll.js: page.evaluate(src) after every navigation, page.evaluate(() => window.__mask()) right before each capture
// (capture.mjs `shot()` does both).
(() => {
  const MAP = [[/GARDA\s*WORLD/gi, "CoaleTech"], [/GARDA/g, "COALETECH"], [/\bGarda\b/g, "CoaleTech"], [/KARMOBS/g, "COALETECH"], [/\bKarmobs\b/gi, "CoaleTech"], [/ - (GAG|GMZ|GA|GB|GD|GK|GM|GN|GR|GT|GU|GZ|K)\b/g, " - CT"], [/\b[AP]\d{9}[A-Z]\b/g, "P000000000A"], [/[A-Za-z0-9._%+-]+@(?!coale\.tech)[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g, "user@example.com"]];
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
