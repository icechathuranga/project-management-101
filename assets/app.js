/* Project Management 101 — shared script.
   Progress + theme persist in localStorage (keys namespaced "pm_" so they never
   collide with the sibling course when both are opened from file://).
   The curriculum itself is injected by the build into assets/curriculum.js as
   window.PM_MODULES; this file is pure logic and never needs regenerating. */
(function(){
"use strict";

var PKEY="pm_progress_v1", TKEY="pm_theme", LKEY="pm_last";
var MODULES = (window.PM_MODULES||[]);
var TOTAL = MODULES.reduce(function(s,m){return s+m.eps.length;},0) || 1;

/* ---- storage helpers (all guarded) ---- */
function loadSet(){try{var s=localStorage.getItem(PKEY);return new Set(s?JSON.parse(s):[]);}catch(e){return new Set();}}
function saveSet(set){try{localStorage.setItem(PKEY,JSON.stringify(Array.from(set)));}catch(e){}}
var done=loadSet();

/* ---- progress bar (present in every header) ---- */
function updateBar(){
  var n=done.size, pct=Math.round(n/TOTAL*100);
  var f=document.getElementById("fill"), t=document.getElementById("progTxt");
  if(f) f.style.width=pct+"%";
  if(t) t.textContent=n+" / "+TOTAL+" lessons";
}

/* ---- lesson checkboxes (hub + lesson pages share class .week-cb[data-week]) ---- */
function syncWeekBoxes(){
  var boxes=document.querySelectorAll(".week-cb");
  for(var i=0;i<boxes.length;i++){
    (function(cb){
      var w=parseInt(cb.getAttribute("data-week"),10);
      cb.checked=done.has(w);
      reflectEp(cb);
      cb.addEventListener("change",function(){
        if(cb.checked) done.add(w); else done.delete(w);
        saveSet(done); updateBar();
        var same=document.querySelectorAll('.week-cb[data-week="'+w+'"]');
        for(var j=0;j<same.length;j++){ same[j].checked=cb.checked; reflectEp(same[j]); }
        refreshModuleCounts();
      });
    })(boxes[i]);
  }
}
function reflectEp(cb){
  var ep=cb.closest(".ep"); if(ep) ep.classList.toggle("done",cb.checked);
  var lab=cb.closest(".ep-check"); if(lab) lab.classList.toggle("done",cb.checked);
}
function refreshModuleCounts(){
  document.querySelectorAll("details.module").forEach(function(det){
    var m=MODULES[parseInt(det.getAttribute("data-mod"),10)]; if(!m) return;
    var c=m.eps.filter(function(e){return done.has(e.w);}).length;
    var sub=det.querySelector(".m-sub"); if(sub) sub.textContent=m.span+" · "+c+"/"+m.eps.length+" done";
  });
}

/* ---- render the hub curriculum (only where #curriculum exists) ---- */
function renderHub(){
  var root=document.getElementById("curriculum"); if(!root) return;
  root.innerHTML="";
  MODULES.forEach(function(m){
    var d=document.createElement("details");
    d.className="module"; d.setAttribute("data-mod",m.n); if(m.n===0) d.open=true;
    var dc=m.eps.filter(function(e){return done.has(e.w);}).length;
    d.innerHTML=
      '<summary>'+
        '<div class="m-badge">'+m.n+'</div>'+
        '<div class="m-meta"><h3><a href="'+m.file+'">'+m.name+'</a></h3>'+
          '<div class="m-sub">'+m.span+' · '+dc+'/'+m.eps.length+' done</div></div>'+
        '<div class="m-phase">'+m.phase+'</div><div class="chev">▶</div>'+
      '</summary>'+
      '<div class="m-body">'+ m.eps.map(function(e){
        return '<div class="ep'+(done.has(e.w)?' done':'')+'">'+
          '<div class="wk"><input type="checkbox" class="cb week-cb" data-week="'+e.w+'" id="hub-w'+e.w+'" aria-label="Mark lesson '+e.w+' complete">'+
          '<label for="hub-w'+e.w+'">Lesson '+e.w+'</label></div>'+
          '<div class="ep-txt"><h4><a href="'+m.file+'#ep-'+e.w+'">'+e.t+'</a></h4><p>'+e.d+'</p></div></div>';
      }).join("") + '</div>';
    root.appendChild(d);
  });
}

/* ---- "continue where you left off" ---- */
function recordVisit(){
  if(window.PM_PAGE && /^lessons\//.test(window.PM_PAGE.href)){
    try{localStorage.setItem(LKEY,JSON.stringify(window.PM_PAGE));}catch(e){}
  }
}
function renderContinue(){
  var el=document.getElementById("continue"); if(!el) return;
  var last=null; try{var s=localStorage.getItem(LKEY); if(s) last=JSON.parse(s);}catch(e){}
  if(last&&last.href){
    el.innerHTML='<a class="btn" href="'+last.href+'">▶ Continue: '+last.title+'</a>';
  }
}

/* ---- generic persisted checklist checkboxes (capstone etc.) ---- */
function persistChecks(){
  var page=(window.PM_PAGE&&window.PM_PAGE.href)||location.pathname;
  var boxes=document.querySelectorAll("input[data-persist]");
  boxes.forEach(function(cb,idx){
    var key="pm_chk:"+page+":"+idx;
    try{cb.checked=localStorage.getItem(key)==="1";}catch(e){}
    cb.addEventListener("change",function(){try{localStorage.setItem(key,cb.checked?"1":"0");}catch(e){}});
  });
}

/* ---- reset ---- */
function wireReset(){
  var r=document.getElementById("reset"); if(!r) return;
  r.addEventListener("click",function(){
    done=new Set(); saveSet(done);
    document.querySelectorAll(".week-cb").forEach(function(cb){cb.checked=false; reflectEp(cb);});
    renderHub(); syncWeekBoxes(); refreshModuleCounts(); updateBar();
  });
}

/* ---- theme toggle ---- */
function wireTheme(){
  try{var t=localStorage.getItem(TKEY); if(t) document.documentElement.setAttribute("data-theme",t);}catch(e){}
  var btn=document.getElementById("theme"); if(!btn) return;
  btn.addEventListener("click",function(){
    var cur=document.documentElement.getAttribute("data-theme");
    var dark=window.matchMedia&&window.matchMedia("(prefers-color-scheme:dark)").matches;
    var next=cur?(cur==="dark"?"light":"dark"):(dark?"light":"dark");
    document.documentElement.setAttribute("data-theme",next);
    try{localStorage.setItem(TKEY,next);}catch(e){}
  });
}

/* ---- active nav highlight ---- */
function markNav(){
  if(!window.PM_PAGE) return;
  var links=document.querySelectorAll(".nav-menu a");
  links.forEach(function(a){
    var href=a.getAttribute("href")||"";
    if(href.replace(/^(\.\.\/)+/,"")===window.PM_PAGE.href) a.setAttribute("aria-current","page");
  });
}

/* ---- audio: show duration when ready, "coming soon" when missing ---- */
function fmtDur(d){ var m=Math.floor(d/60), s=Math.floor(d%60); return m+":"+(s<10?"0":"")+s; }
function wireAudio(){
  var list=document.querySelectorAll("audio");
  for(var i=0;i<list.length;i++){
    (function(a){
      var block=a.closest(".audio-block")||a.parentNode, shown=false;
      function soon(){
        if(shown) return; shown=true;
        a.hidden=true;
        var lab=block.querySelector(".audio-label"); if(lab) lab.hidden=true;
        var chip=document.createElement("span");
        chip.className="audio-soon"; chip.textContent="🎧 Audio coming soon";
        block.appendChild(chip);
      }
      function dur(){
        if(!isFinite(a.duration)||a.duration<=0) return;
        var lab=block.querySelector(".audio-label");
        if(lab && !lab.getAttribute("data-dur")){
          lab.setAttribute("data-dur","1");
          lab.textContent=lab.textContent+" · "+fmtDur(a.duration);
        }
      }
      if(a.error || a.networkState===3){ soon(); return; }
      if(a.readyState>=1) dur();
      a.addEventListener("error", soon);
      a.addEventListener("loadedmetadata", dur);
      setTimeout(function(){ if(!shown && a.readyState<1 && (a.error||a.networkState===3)) soon(); }, 4000);
    })(list[i]);
  }
}

/* ---- boot ---- */
/* ---- play all: chain episodes, auto-advance ---- */
function wirePlayAll(){
  var btn=document.getElementById("play-all"); if(!btn) return;
  var auds=Array.prototype.slice.call(document.querySelectorAll("audio"));
  var bar=btn.closest(".pod-playbar");
  if(!auds.length){ if(bar) bar.hidden=true; return; }
  var now=document.getElementById("now-playing");
  var active=false, idx=0;
  function label(a){
    var ep=a.closest(".pod-ep");
    var n=ep&&ep.querySelector(".pod-num"), t=ep&&ep.querySelector(".pod-title");
    return (n?n.textContent.trim()+" · ":"")+(t?t.textContent.trim():"Episode");
  }
  function playable(a){ return !(a.error||a.networkState===3); }
  function show(on){
    active=on;
    btn.textContent=on?"⏸  Pause":"▶  Play all episodes";
    btn.setAttribute("aria-pressed",on?"true":"false");
    btn.classList.toggle("is-playing",on);
    if(now) now.hidden=!on;
  }
  function only(cur){ for(var k=0;k<auds.length;k++){ if(auds[k]!==cur && !auds[k].paused) auds[k].pause(); } }
  function playAt(i){
    while(i<auds.length && !playable(auds[i])) i++;
    if(i>=auds.length){ show(false); if(now) now.textContent=""; idx=0; return; }
    idx=i; var a=auds[i]; only(a);
    if(now) now.textContent="Now playing — "+label(a);
    try{ a.scrollIntoView({behavior:"smooth",block:"center"}); }catch(e){}
    var p=a.play(); if(p&&p.catch) p.catch(function(){ show(false); });
  }
  for(var i=0;i<auds.length;i++){ (function(a,i){
    a.addEventListener("ended",function(){ if(active) playAt(i+1); });
    a.addEventListener("play",function(){ idx=i; only(a); if(active&&now) now.textContent="Now playing — "+label(a); });
    a.addEventListener("pause",function(){ if(active && !a.ended && idx===i) show(false); });
  })(auds[i],i); }
  btn.addEventListener("click",function(){
    if(active){ if(auds[idx]) auds[idx].pause(); show(false); }
    else { show(true); playAt(idx); }
  });
}

function init(){
  wireTheme(); renderHub(); syncWeekBoxes(); refreshModuleCounts(); updateBar();
  renderContinue(); recordVisit(); persistChecks(); wireReset(); markNav(); wireAudio(); wirePlayAll();
}
if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",init); else init();
})();
