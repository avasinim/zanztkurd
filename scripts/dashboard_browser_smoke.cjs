const { chromium } = require("playwright");

const base = "https://avasinim.github.io/zanztkurd";
const query = "?course=kelhuri&smoke=browser";
const hash = "#course-progress";
const failures = [];

(async () => {
  const browser = await chromium.launch({ headless: true });
  try {
    const page = await browser.newPage();
    const navigations = [];
    page.on("framenavigated", frame => {
      if (frame === page.mainFrame()) navigations.push(frame.url());
    });
    page.on("pageerror", error => failures.push(`pageerror: ${error.message}`));

    const legacy = await page.goto(base + "/dashboard.html" + query + hash, {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
    if (!legacy || legacy.status() !== 200) {
      failures.push(`legacy HTTP status: ${legacy && legacy.status()}`);
    }

    const requestedDashboard = new URL(base + "/student-dashboard.html" + query + hash).href;
    if (!navigations.includes(requestedDashboard)) {
      failures.push("legacy page did not navigate to canonical dashboard with original query/hash: " + navigations.join(" -> "));
    }

    const finalUrl = new URL(page.url());
    const authNext = finalUrl.searchParams.get("next");
    if (!finalUrl.pathname.endsWith("/auth.html")) {
      failures.push("unauthenticated visitor was not sent to the sign-in page: " + finalUrl.href);
    }
    if (authNext !== "student-dashboard.html") {
      failures.push("sign-in return target mismatch: " + authNext);
    }

    const authTitle = await page.title();
    if (!authTitle.includes("چوونەژورەوە")) {
      failures.push("unexpected unauthenticated page title: " + authTitle);
    }

    const noJsContext = await browser.newContext({ javaScriptEnabled: false });
    const noJsPage = await noJsContext.newPage();
    const fallback = await noJsPage.goto(base + "/dashboard.html", {
      waitUntil: "domcontentloaded",
      timeout: 30000
    });
    if (!fallback || fallback.status() !== 200) failures.push("legacy fallback HTTP check failed");
    const fallbackHtml = fallback ? await fallback.text() : "";
    const fallbackLinks = [...fallbackHtml.matchAll(/<a\\b[^>]*href=["']student-dashboard\\.html["'][^>]*>/gi)];
    if (fallbackLinks.length !== 1) failures.push("legacy no-JavaScript fallback link count in original HTML: " + fallbackLinks.length);
    const fallbackTarget = fallbackLinks.length === 1 ? "student-dashboard.html" : null;
    if (fallbackTarget !== "student-dashboard.html") failures.push("unexpected fallback target: " + fallbackTarget);
    await noJsContext.close();

    console.log(JSON.stringify({
      navigationSequence: navigations,
      finalUnauthenticatedUrl: finalUrl.href,
      signInReturnTarget: authNext,
      unauthenticatedPageTitle: authTitle,
      noJsFallbackLinkCount: fallbackLinks.length,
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
