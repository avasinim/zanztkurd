/* Avasin — authenticated progress tracking for the 12-lesson Kelhuri orthography course.
   Lesson content remains public; this control records completion only for enrolled learners. */
(function(){
  "use strict";
  const COURSE_ID="kelhuri-orthography-12";
  const TOTAL=12;
  const path=(location.pathname.split("/").pop()||"").toLowerCase();
  if(!/^kelhuri-orthography-lesson-(0[1-9]|1[0-2])\.html$/.test(path))return;
  const lessonKey=path;
  const root=document.querySelector("main");
  if(!root)return;

  const panel=document.createElement("section");
  panel.className="kelhuri-progress-panel";
  panel.setAttribute("aria-live","polite");
  panel.innerHTML=
    '<h2>پێشکەوتنی خوێندن</h2>'+
    '<p class="kelhuri-progress-status">پشکنینی هەژمار و تۆمارکردن...</p>'+
    '<div class="kelhuri-progress-track" role="progressbar" aria-label="پێشکەوتنی کۆرس" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><span></span></div>'+
    '<p class="kelhuri-progress-count">٠ لە ١٢ وانە تەواو کراوە</p>'+
    '<div class="kelhuri-progress-actions"></div>';
  const footer=root.querySelector("footer");
  if(footer)root.insertBefore(panel,footer);else root.appendChild(panel);

  const style=document.createElement("style");
  style.textContent=
    ".kelhuri-progress-panel{margin:28px 0;padding:20px;border:1px solid #d9e1da;border-right:4px solid #496b58;border-radius:14px;background:#fbfcf8;color:#26382f}"+
    ".kelhuri-progress-panel h2{margin:0 0 8px;font-size:18px}"+
    ".kelhuri-progress-panel p{line-height:1.9;margin:8px 0;color:#52645a}"+
    ".kelhuri-progress-track{height:9px;background:#e5ebe6;border-radius:20px;overflow:hidden;margin:12px 0}"+
    ".kelhuri-progress-track span{display:block;width:0;height:100%;background:#527b62;transition:width .2s ease}"+
    ".kelhuri-progress-actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}"+
    ".kelhuri-progress-actions a,.kelhuri-progress-actions button{display:inline-flex;align-items:center;padding:9px 14px;border:1px solid #cbd7ce;border-radius:9px;background:#fff;color:#29473d;text-decoration:none;font-weight:800;cursor:pointer}"+
    ".kelhuri-progress-actions .primary{background:#29473d;color:#fff}"+
    ".kelhuri-progress-actions button:disabled{opacity:.65;cursor:default}";
  document.head.appendChild(style);

  const status=panel.querySelector(".kelhuri-progress-status");
  const countText=panel.querySelector(".kelhuri-progress-count");
  const bar=panel.querySelector(".kelhuri-progress-track");
  const fill=bar.querySelector("span");
  const actions=panel.querySelector(".kelhuri-progress-actions");
  const dashboard="student-dashboard.html?course="+encodeURIComponent(COURSE_ID);
  const auth="auth.html?next="+encodeURIComponent(location.pathname+location.search);

  function actionLink(href,label,primary){
    const a=document.createElement("a");a.href=href;a.textContent=label;
    if(primary)a.className="primary";
    actions.replaceChildren(a);
  }
  function updateProgress(keys){
    const valid=new Set(keys.filter(k=>/^kelhuri-orthography-lesson-(0[1-9]|1[0-2])\.html$/.test(k)));
    const pct=Math.round(valid.size/TOTAL*100);
    fill.style.width=pct+"%";
    bar.setAttribute("aria-valuenow",String(pct));
    countText.textContent=pct+"٪ · "+valid.size+" لە "+TOTAL+" وانە تەواو کراوە";
    return valid;
  }
  function getClient(){
    if(typeof window.ZANSTI_GET_SUPABASE_CLIENT==="function"){
      const existing=window.ZANSTI_GET_SUPABASE_CLIENT();
      if(existing)return existing;
    }
    if(!window.supabase?.createClient||!window.ZANSTI_SUPABASE?.ready)return null;
    window.ZANSTI_SUPABASE_CLIENT=window.ZANSTI_SUPABASE_CLIENT||window.supabase.createClient(
      window.ZANSTI_SUPABASE.url,window.ZANSTI_SUPABASE.publishableKey
    );
    return window.ZANSTI_SUPABASE_CLIENT;
  }

  async function start(){
    if(typeof window.ZANSTI_WAIT_FOR_SUPABASE==="function"){
      const ready=await window.ZANSTI_WAIT_FOR_SUPABASE();
      if(!ready){
        status.textContent="خزمەتگوزاری هەژمار لەم کاتەدا بەردەست نییە.";
        return;
      }
    }
    const sb=getClient();
    if(!sb){
      status.textContent="خزمەتگوزاری هەژمار لەم کاتەدا بەردەست نییە.";
      return;
    }
    const {data:{session},error:sessionError}=await sb.auth.getSession();
    if(sessionError||!session){
      status.textContent="بۆ تۆمارکردنی پێشکەوتن، سەرەتا بچۆ ژوورەوە.";
      actionLink(auth,"چوونەژوورەوە",true);
      return;
    }
    const {data:owner}=await sb.rpc("is_site_owner");
    const {data:enrollment,error:enrollmentError}=await sb.from("enrollments")
      .select("status").eq("user_id",session.user.id).eq("course_id",COURSE_ID).maybeSingle();
    const enrolled=owner===true||(!enrollmentError&&(enrollment?.status==="active"||enrollment?.status==="completed"));
    if(!enrolled){
      status.textContent=enrollmentError?"نەتوانرا دۆخی تۆمارکردن پشتڕاست بکرێتەوە.":"بۆ پاشەکەوتکردنی پێشکەوتن، سەرەتا لە پەنێڵی قوتابی خۆت تۆمار بکە.";
      actionLink(dashboard,"چوون بۆ پەنێڵی قوتابی",true);
      return;
    }
    const {data:rows,error:progressError}=await sb.from("lesson_progress").select("lesson_key")
      .eq("user_id",session.user.id).eq("course_id",COURSE_ID);
    if(progressError){
      status.textContent="نەتوانرا پێشکەوتنی وانەکان بخوێندرێتەوە.";
      return;
    }
    const completed=updateProgress((rows||[]).map(r=>r.lesson_key));
    if(completed.has(lessonKey)){
      status.textContent="ئەم وانەیە پێشتر وەک تەواوکراو تۆمار کراوە.";
      const done=document.createElement("button");done.type="button";done.disabled=true;done.textContent="✓ تەواوکراوە";
      actions.replaceChildren(done);
      return;
    }
    status.textContent="کاتێک خوێندنەوەی ئەم وانەیەت تەواو کرد، دەتوانیت وەک تەواوکراو نیشانی بدەیت.";
    const button=document.createElement("button");
    button.type="button";button.className="primary";button.textContent="نیشان‌دان وەک وانەی تەواوکراو";
    button.addEventListener("click",async()=>{
      if(button.disabled)return;
      button.disabled=true;button.textContent="پاشەکەوتکردن...";
      let data,error;
      try{
        ({data,error}=await sb.rpc("complete_lesson",{p_course_id:COURSE_ID,p_lesson_key:lessonKey}));
      }catch(requestError){
        button.disabled=false;button.textContent="دووبارە هەوڵدانەوە";
        status.textContent="پەیوەندی بۆ پاشەکەوتکردن سەرکەوتوو نەبوو؛ تکایە دووبارە هەوڵ بدە.";
        console.error("[Avasin] Kelhuri completion request failed",requestError);
        return;
      }
      if(error){
        button.disabled=false;button.textContent="دووبارە هەوڵدانەوە";
        const message=String(error.message||"");
        status.textContent=message.includes("PREVIOUS_LESSON_REQUIRED")
          ?"پێش ئەم وانەیە، وانە پێشووترەکان وەک تەواوکراو نیشان بدە."
          :message.includes("EMAIL_NOT_VERIFIED")
            ?"پێویستە ئیمەیڵ یان ژمارەی مۆبایلەکەت پشتڕاست بکەیتەوە."
            :"پاشەکەوتکردن سەرکەوتوو نەبوو؛ دۆخی هەژمار و تۆمارکردن بپشکنە.";
        console.error("[Avasin] Kelhuri lesson completion failed",{code:error.code,message:error.message});
        return;
      }
      let keys=[...completed,lessonKey];
      try{
        const refreshed=await sb.from("lesson_progress").select("lesson_key")
          .eq("user_id",session.user.id).eq("course_id",COURSE_ID);
        if(!refreshed.error&&refreshed.data)keys=refreshed.data.map(r=>r.lesson_key);
      }catch(refreshError){
        console.warn("[Avasin] Progress saved; refresh unavailable",refreshError);
      }
      updateProgress(keys);
      status.textContent=data?.course_completed?"پیرۆزە! هەموو ١٢ وانەی کۆرسەکەت تەواو کرد.":"وانەکە بە سەرکەوتوویی پاشەکەوت کرا.";
      button.textContent="✓ تەواوکراوە";button.disabled=true;
    });
    actions.replaceChildren(button);
  }
  start().catch(error=>{
    console.error("[Avasin] Kelhuri progress initialization failed",error);
    status.textContent="هەڵەیەک لە پشکنینی پێشکەوتن ڕوویدا؛ تکایە پەڕەکە نوێ بکەرەوە.";
  });
})();
