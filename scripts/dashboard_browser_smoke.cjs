const { chromium } = require("playwright");

const base = "https://avasinim.github.io/zanztkurd";
const query = "?course=kelhuri&smoke=browser";
const hash = "#course-progress";
const failures = [];

(async () => {
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage();
    page.on("pageerror", error => failures.push(`pageerror: ${error.message}`));

    const legacy = await page.goto(base + "/dashboard.html" + query + hash, {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
    if (!legacy || legacy.status() !== 200) {
      failures.push(`legacy HTTP status: ${legacy && legacy.status()}`);
    }
    await page.waitForURL(url =>
      url.pathname.endsWith("/student-dashboard.html") &&
      url.search === query &&
      url.hash === hash,
      { timeout: 10000 }
    ).catch(() => failures.push(`redirect URL mismatch: ${page.url()}`));

    const finalUrl = new URL(page.url());
    if (!finalUrl.pathname.endsWith("/student-dashboard.html")) failures.push("canonical route not reached");
    if (finalUrl.search !== query) failures.push(`query not preserved: ${finalUrl.search}`);
    if (finalUrl.hash !== hash) failures.push(`hash not preserved: ${finalUrl.hash}`);

    const canonical = await page.goto(base + "/student-dashboard.html", {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
    if (!canonical || canonical.status() !== 200) {
      failures.push(`canonical HTTP status: ${canonical && canonical.status()}`);
    }
    const title = await page.title();
    if (!title.includes("پەنێڵی خوێندکار")) failures.push(`unexpected canonical title: ${title}`);

    const noJsContext = await browser.newContext({ javaScriptEnabled: false });
    const noJsPage = await noJsContext.newPage();
    const fallback = await noJsPage.goto(base + "/dashboard.html", {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
    if (!fallback || fallback.status() !== 200) failures.push("legacy fallback HTTP check failed");
    const fallbackLink = noJsPage.locator('a[href="student-dashboard.html"]');
    if (await fallbackLink.count() !== 1) failures.push("legacy no-JavaScript fallback link missing");
    const fallbackTarget = await fallbackLink.getAttribute("href");
    const fallbackLinkCount = await fallbackLink.count();
    if (fallbackTarget !== "student-dashboard.html") failures.push("unexpected fallback target: " + fallbackTarget);
    await noJsContext.close();

    console.log(JSON.stringify({
      legacyFinalUrl: finalUrl.href,
      canonicalTitle: title,
      noJsFallbackLinkCount: fallbackLinkCount,
      failures
    }, null, 2));
    if (failures.length) process.exitCode = 1;
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
