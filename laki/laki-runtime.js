/* Avasin Laki protected lesson completion controller.
   Loaded only by generated protected lesson shells. It never writes local progress;
   completion is recorded exclusively by the server-authoritative complete_lesson RPC. */
(() => {
  "use strict";
  const shell = document.querySelector("[data-laki-course-id][data-laki-lesson-key]");
  const content = document.querySelector(".lesson-content[data-lesson-key]");
  const completion = document.getElementById("lakiCompletion");
  if (!shell || !content || !completion || completion.dataset.initialized === "true") return;
  completion.dataset.initialized = "true";

  const courseId = shell.dataset.lakiCourseId || "";
  const lessonKey = shell.dataset.lakiLessonKey || "";
  const courseMatch = /^laki-course-[12]$/.exec(courseId);
  const lessonMatch = /^laki-course-([12])-lesson-(\d{2})\.html$/.exec(lessonKey);
  if (!courseMatch || !lessonMatch || courseMatch[1] !== lessonMatch[1]) return;

  const courseNumber = Number(lessonMatch[1]);
  const lessonNumber = Number(lessonMatch[2]);
  const maximum = courseNumber === 1 ? 9 : 40;
  if (!Number.isInteger(lessonNumber) || lessonNumber < 1 || lessonNumber > maximum) return;

  const status = document.createElement("p");
  status.className = "laki-completion-status";
  status.setAttribute("role", "status");
  status.setAttribute("aria-live", "polite");
  const button = document.createElement("button");
  button.type = "button";
  button.className = "laki-completion-button";
  button.textContent = "وانەکە تەواو بکە";
  completion.append(status, button);

  let ready = false;
  function showWhenLoaded() {
    if (ready || content.getAttribute("aria-busy") !== "false") return;
    if (content.querySelector(".lesson-content-error") || !content.textContent.trim()) return;
    ready = true;
    completion.hidden = false;
    observer.disconnect();
  }
  const observer = new MutationObserver(showWhenLoaded);
  observer.observe(content, { attributes: true, childList: true, subtree: true });
  showWhenLoaded();

  button.addEventListener("click", async () => {
    if (button.disabled) return;
    if (typeof window.markLessonComplete !== "function") {
      status.textContent = "پەیوەندی بە سیستەمی پاشەکەوتکردنی وانە ئامادە نییە.";
      return;
    }
    button.disabled = true;
    button.textContent = "لە سیستەمدا پاشەکەوت دەکرێت...";
    status.textContent = "";
    const result = await window.markLessonComplete(courseId, lessonKey);
    if (!result || result.ok !== true) {
      button.disabled = false;
      button.textContent = "دووبارە هەوڵ بدەوە";
      status.textContent = "تەواوبوونی وانەکە پاشەکەوت نەکرا. چوونەژوورەوە و دەستگەیشتنت بپشکنە.";
      return;
    }
    button.textContent = "✓ وانەکە تەواو کرا";
    status.textContent = lessonNumber < maximum
      ? "وانەکە لە سیستەمدا تۆمار کرا. ئێستا دەتوانیت بچیتە وانەی دواتر."
      : "هەموو وانەکانی ئەم ڕەشنووسە تەواو کراون.";
    if (lessonNumber < maximum) {
      const next = document.createElement("a");
      next.className = "laki-next-lesson";
      next.href = courseId + "-lesson-" + String(lessonNumber + 1).padStart(2, "0") + ".html";
      next.textContent = "چوون بۆ وانەی دواتر ←";
      completion.append(next);
    }
  });
})();
