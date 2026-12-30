// _codes/NN.html → ../NN.jpg (1080×1080)
// 사용: node render.js   (puppeteer 필요: npm i puppeteer)
const path = require("path");
const fs = require("fs");
const puppeteer = require("puppeteer");

(async () => {
  const dir = __dirname;
  const out = path.resolve(dir, "..");
  const pages = fs.readdirSync(dir).filter((f) => /^\d{2}\.html$/.test(f)).sort();
  const browser = await puppeteer.launch();
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1080, deviceScaleFactor: 1 });
  for (const f of pages) {
    await page.goto("file://" + path.join(dir, f), { waitUntil: "networkidle0" });
    await page.evaluate(() => document.fonts.ready);
    // 커서 깜빡임 고정
    await page.addStyleTag({ content: ".cursor{animation:none!important}" });
    const file = path.join(out, f.replace(".html", ".jpg"));
    await page.screenshot({ path: file, type: "jpeg", quality: 95 });
    console.log("rendered", path.basename(file));
  }
  await browser.close();
})();
