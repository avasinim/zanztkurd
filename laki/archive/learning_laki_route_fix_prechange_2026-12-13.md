# Pre-change backup — Laki route in learning.html

- Date: 2026-12-13
- Branch: `feat/avasin-laki-pathway-activation-2026-12-12`
- File: `learning.html`
- Original blob SHA: `8c9fa4d89d5c248dcfa5f8b3ea5cacbb0d5ec028`
- Purpose: Preserve the exact handler before routing the South Ring Laki choice directly to the Laki pathway landing page.

## Original handler excerpt

```javascript
   if(choice==="kurmanji"){
    const courses=document.getElementById("learningKurmanjiCourses");
    const shouldOpen=courses.hidden;
    courses.hidden=!shouldOpen;
    button.setAttribute("aria-expanded",String(shouldOpen));
    status.hidden=true;
    return;
   }
   document.querySelectorAll("[data-learning-choice]").forEach(function(other){other.setAttribute("aria-pressed",String(other===button));});
```

This is a targeted source excerpt backup, not a full-file snapshot. The complete original file remains recoverable from blob `8c9fa4d89d5c248dcfa5f8b3ea5cacbb0d5ec028` in Git history.
