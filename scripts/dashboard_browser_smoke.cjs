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

    const fallbackResponse = await fetch(base + "/dashboard.html", { redirect: "manual" });
    const fallbackHtml = await fallbackResponse.text();
    if (fallbackResponse.status !== 200) failures.push("legacy fallback HTTP status: " + fallbackResponse.status);
    const fallbackLinkCount = fallbackHtml.split('href="student-dashboard.html"').length - 1;
    if (fallbackLinkCount !== 1) failures.push("legacy no-JavaScript fallback link count in original HTTP HTML: " + fallbackLinkCount);
    const fallbackTarget = fallbackLinkCount === 1 ? "student-dashboard.html" : null;
    if (fallbackTarget !== "student-dashboard.html") failures.push("unexpected fallback target: " + fallbackTarget);

    console.log(JSON.stringify({
      navigationSequence: navigations,
      finalUnauthenticatedUrl: finalUrl.href,
      signInReturnTarget: authNext,
      unauthenticatedPageTitle: authTitle,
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
