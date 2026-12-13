// Masks a Nakhoda demo copy for screenshots. Inject window.__NAMES = {company:[],Customer:[],Supplier:[],Employee:[],"Sales Person":[],Lead:[]}
// plus patterns:[[regexSource, replacement]] (loaded from a file outside this repo) before evaluating this script, then call window.__mask() before each screenshot.
(() => {
  const N = window.__NAMES || {};
  const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const rules = [];
  const add = (list, label) => [...new Set(list || [])].filter((n) => n && n.length >= 5).sort((a, b) => b.length - a.length)
    .forEach((n, i) => rules.push([new RegExp(esc(n), "gi"), label === "Company" ? "CoaleTech Demo" : `${label} ${String(i + 1).padStart(3, "0")}`]));
  (N.patterns || []).forEach(([p, t]) => rules.push([new RegExp(p, "gi"), t]));
  add(N.company, "Company"); add(N.Customer, "Customer"); add(N.Supplier, "Supplier"); add(N.Employee, "Employee");
  add(N["Sales Person"], "Sales rep"); add(N.Lead, "Lead");
  rules.push([/\b[\w.+-]+@[\w-]+(\.[\w-]+)+/gi, "user@example.com"], [/\+?\d[\d ()-]{9,}\d/g, (m) => (/^\d{4}-\d{2}-\d{2}/.test(m) ? m : "000 000 0000")]);
  const fix = (s) => rules.reduce((a, [r, t]) => a.replace(r, t), s);
  const ATTRS = ["title", "alt", "aria-label", "data-value", "placeholder"];
  const run = () => {
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) { const v = fix(n.nodeValue); if (v !== n.nodeValue) n.nodeValue = v; }
    document.querySelectorAll("input,textarea").forEach((e) => { const v = fix(e.value || ""); if (v !== e.value) e.value = v; });
    document.querySelectorAll(ATTRS.map((a) => `[${a}]`).join(",")).forEach((e) => ATTRS.forEach((a) => { const v = e.getAttribute(a); if (v && fix(v) !== v) e.setAttribute(a, fix(v)); }));
    document.title = fix(document.title);
  };
  window.__mask = run;
  if (!window.__maskObs) {
    let t; window.__maskObs = new MutationObserver(() => { clearTimeout(t); t = setTimeout(window.__mask, 30); });
    window.__maskObs.observe(document.documentElement, { childList: true, subtree: true, characterData: true });
  }
  run();
})();
