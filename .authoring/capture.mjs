// Screenshot helper (Playwright, headless Chromium). Usage in a node script run with `node x.mjs`:
//   import { open, shot, elShot } from "/Users/mac/ERPNext/coale_docs/.authoring/capture.mjs";
//   const [b, p] = await open("http://127.0.0.1:8044", "docs-bot1@coale.tech", 1440, 900);   // logs in with /tmp/docsbot.pw
//   await p.goto(BASE + "/desk/<slug>", { waitUntil: "load" }); await p.waitForSelector(".layout-main-section");
//   await shot(p, "/Users/mac/ERPNext/coale_docs/<app>/images/<name>.png");            // whole viewport (or {fullPage:true})
//   await elShot(p, ".layout-main-section", "/.../<name>.png");                          // one element
//   await b.close();
// shot()/elShot() apply .authoring/mask-ops.js (client names -> CoaleTech) before capturing. Screenshots are written
// asynchronously by the OS: if you read a PNG immediately and get "not found", wait a few seconds and retry.
import { chromium } from "/Users/mac/ERPNext/coaletecherp/apps/wiki/node_modules/playwright-core/index.mjs";
import fs from "fs";
const MASK = fs.readFileSync("/Users/mac/ERPNext/coale_docs/.authoring/mask-ops.js", "utf8");
export async function open(base, user, vw = 1440, vh = 900) {
  const b = await chromium.launch({ executablePath: "/Users/mac/Library/Caches/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-mac-x64/chrome-headless-shell" });
  const p = await (await b.newContext({ viewport: { width: vw, height: vh }, colorScheme: "light" })).newPage();
  const r = await p.request.post(base + "/api/method/login", { form: { usr: user, pwd: fs.readFileSync("/tmp/docsbot.pw", "utf8").trim() } });
  if (!r.ok()) throw new Error("login failed " + r.status());
  p.setDefaultTimeout(60000);
  return [b, p];
}
const prep = async (p) => { await p.evaluate(MASK); await p.waitForTimeout(600); await p.evaluate(() => window.__mask()); };
export const shot = async (p, path, opts = {}) => { await prep(p); await p.screenshot({ path, ...opts }); };
export const elShot = async (p, selector, path) => { await prep(p); await (await p.$(selector)).screenshot({ path }); };
