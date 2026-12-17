#!/usr/bin/env python3
"""
Build the Project Management 101 static site.

Single source of truth for the curriculum, navigation and page chrome lives here.
Lesson / tool / reference *content* lives as editable HTML fragments under content/.

    python3 scripts/build.py

regenerates index.html, podcast.html, lessons/*.html, tools/*.html, reference/*.html
and assets/curriculum.js (window.PM_MODULES, consumed by assets/app.js).
It never touches assets/style.css or assets/app.js (hand-written, stable).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

SITE_TITLE = "Project Management 101"
BRAND_SHORT = "PM"
BRAND_FULL = "101"
FOOTER = ('A beginner-friendly self-study course in project management. Work through one lesson '
          'at a time; your progress saves in this browser. ')

# w = global lesson number (1..17) == audio episode number.
MODULES = [
 dict(n=0, name="Foundations", phase="Start", span="Lessons 1–2",
      file="lessons/00-foundations.html", eps=[
   dict(w=1, t="What a project is — and what a project manager does",
        d="Projects vs business-as-usual, the triple constraint, and what success really means."),
   dict(w=2, t="The project life cycle & the big approaches",
        d="Predictive (waterfall) vs agile vs hybrid — and where PMBOK, PRINCE2 and Scrum fit."),
 ]),
 dict(n=1, name="Initiate", phase="Initiate", span="Lessons 3–4",
      file="lessons/01-initiate.html", eps=[
   dict(w=3, t="The business case & project charter",
        d="Why we're doing this, what's in and out, and who signs it off."),
   dict(w=4, t="Stakeholders & communication",
        d="Find them, map power vs interest, and plan who hears what, when."),
 ]),
 dict(n=2, name="Plan — Scope & Schedule", phase="Plan", span="Lessons 5–7",
      file="lessons/02-scope-schedule.html", eps=[
   dict(w=5, t="Scope & the Work Breakdown Structure",
        d="Turn goals into deliverables and tasks — and keep scope creep out."),
   dict(w=6, t="Scheduling: dependencies, critical path & Gantt",
        d="Order the work, find the critical path, and draw a realistic timeline."),
   dict(w=7, t="Estimating, resources & the budget",
        d="Estimate honestly, assign the team, and build a budget baseline."),
 ]),
 dict(n=3, name="Plan — Risk & Quality", phase="Plan", span="Lessons 8–9",
      file="lessons/03-risk-quality.html", eps=[
   dict(w=8, t="Risk management & the risk register",
        d="Spot what could go wrong, rate it, and plan your response before it bites."),
   dict(w=9, t="Quality & procurement basics",
        d="Define “good”, set acceptance criteria, and buy from vendors without surprises."),
 ]),
 dict(n=4, name="Execute & Lead", phase="Execute", span="Lessons 10–12",
      file="lessons/04-execute.html", eps=[
   dict(w=10, t="Leading the team: kickoff, RACI & meetings",
        d="Start strong, make roles clear, and run meetings people don't dread."),
   dict(w=11, t="Keeping everyone aligned: status & communication",
        d="Status reports, stand-ups, and managing stakeholders in flight."),
   dict(w=12, t="Agile in practice: sprints, backlog & the board",
        d="A working taste of Scrum and Kanban you can use on real work."),
 ]),
 dict(n=5, name="Monitor & Control", phase="Monitor", span="Lessons 13–14",
      file="lessons/05-monitor.html", eps=[
   dict(w=13, t="Tracking progress: baselines, milestones & earned value",
        d="Are we ahead or behind, over or under? The simple version of EVM."),
   dict(w=14, t="Change control & issues",
        d="Handle change requests, log issues, and protect the baseline."),
 ]),
 dict(n=6, name="Close & Master It", phase="Close", span="Lessons 15–17",
      file="lessons/06-close.html", eps=[
   dict(w=15, t="Closing the project: handover & lessons learned",
        d="Finish properly — acceptance, handover, a retrospective, and a clean close."),
   dict(w=16, t="Choosing your approach + the PM toolkit",
        d="Match the method to the project; the whole toolkit on one page."),
   dict(w=17, t="Capstone: plan a project end to end",
        d="A full worked example — the office move — then your own."),
 ]),
]

# tools: (slug, icon, title, tag, desc)
TOOLS = [
 ("project-charter","📜","Project Charter","Initiate","One page: why, scope, who, and what success looks like."),
 ("stakeholder-map","👥","Stakeholder Map","Initiate","A register plus a power/interest grid."),
 ("wbs","🧱","Work Breakdown","Plan","Break the work into deliverables and tasks (the WBS)."),
 ("gantt","📊","Gantt & Critical Path","Plan","Schedule tasks, dependencies and the critical path."),
 ("risk-register","⚠️","Risk Register","Plan","Log, rate and respond to risks before they bite."),
 ("budget","💰","Budget Tracker","Plan","Estimate vs actual, line by line."),
 ("raci","🧩","RACI Matrix","Execute","Who is Responsible, Accountable, Consulted, Informed."),
 ("status-report","🗒️","Status Report","Monitor","RAG status, progress, risks and next steps on one page."),
 ("change-log","🔁","Change Log","Monitor","Track change requests, decisions and their impact."),
 ("lessons-learned","🎓","Lessons Learned","Close","Capture what to repeat and what to fix next time."),
]

# reference: (slug, icon, title, desc)
REF = [
 ("roadmap","🧭","The PM Roadmap","The five phases, on one page."),
 ("approaches","🔀","Approaches Map","Waterfall vs Agile vs Hybrid — and when to use each."),
 ("agile","🏃","Agile Cheat Sheet","Scrum roles & events, and Kanban, in brief."),
 ("formulas","🔢","Key Formulas","Estimating and earned value, with worked numbers."),
 ("glossary","📖","Glossary","Every term in plain words."),
 ("resources","🔗","Resources","Reputable free books, standards and guides."),
 ("datasets","🧮","Practice Datasets","The office-move data used in the exercises."),
]

TOTAL = sum(len(m["eps"]) for m in MODULES)

# ---------------------------------------------------------------- chrome
def nav_html(p):
    out = ['<details class="nav"><summary>☰ Contents</summary><div class="nav-menu">']
    out.append('<h5>Course</h5>')
    out.append(f'<a href="{p}index.html">Home / curriculum</a>')
    out.append(f'<a href="{p}podcast.html">🎧 Podcast (audio)</a>')
    out.append('<h5>Lessons</h5>')
    for m in MODULES:
        out.append(f'<a href="{p}{m["file"]}">{m["n"]} · {m["name"]}</a>')
    out.append('<h5>Templates</h5>')
    for slug, icon, title, tag, desc in TOOLS:
        out.append(f'<a href="{p}tools/{slug}.html">{title}</a>')
    out.append('<h5>Reference</h5>')
    for slug, icon, title, desc in REF:
        out.append(f'<a href="{p}reference/{slug}.html">{title}</a>')
    out.append('</div></details>')
    return "".join(out)

def header_html(p):
    return (
      '<a class="skip" href="#main">Skip to content</a>'
      '<header class="bar"><div class="wrap bar-in">'
      f'<a class="brand" href="{p}index.html"><span class="belt"></span>'
      f'<span class="label"><b>{BRAND_SHORT}</b> {BRAND_FULL}</span></a>'
      '<div class="bar-prog"><div class="track"><div class="fill" id="fill"></div></div>'
      '<div class="prog-txt" id="progTxt">0 / ' + str(TOTAL) + ' lessons</div></div>'
      + nav_html(p) +
      '<button class="icon-btn" id="theme" title="Toggle light / dark" aria-label="Toggle theme">◐</button>'
      '</div></header>'
    )

def footer_html(p):
    return ('<footer><div class="wrap"><p>' + SITE_TITLE + ' — ' + FOOTER +
            f'<a href="{p}index.html">Back to the curriculum</a>.</p></div></footer>')

def page(p, title, body, page_href, page_title):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{p}assets/style.css">
</head>
<body>
{header_html(p)}
{body}
{footer_html(p)}
<script src="{p}assets/curriculum.js"></script>
<script>window.PM_PAGE={json.dumps({"href": page_href, "title": page_title})};</script>
<script src="{p}assets/app.js"></script>
</body>
</html>
"""

def frag(path):
    fp = os.path.join(CONTENT, path)
    if not os.path.exists(fp):
        return f'<p style="color:var(--warn)">[missing content fragment: {path}]</p>'
    with open(fp, encoding="utf-8") as f:
        return f.read().strip()

def wrap_prose(p, inner):
    return (f'<main class="wrap" id="main"><article class="prose">'
            f'<a class="lead-back" href="{p}index.html">← Course home</a>\n{inner}\n'
            f'</article></main>')

def write(relpath, text):
    fp = os.path.join(ROOT, relpath)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(text)
    return relpath

# ---------------------------------------------------------------- pages
def build_curriculum_js():
    data = [dict(n=m["n"], name=m["name"], phase=m["phase"], span=m["span"],
                 file=m["file"], eps=[dict(w=e["w"], t=e["t"], d=e["d"]) for e in m["eps"]])
            for m in MODULES]
    js = "/* generated by scripts/build.py — do not edit by hand */\nwindow.PM_MODULES=" + \
         json.dumps(data, ensure_ascii=False) + ";\n"
    return write("assets/curriculum.js", js)

def build_index():
    steps = ["Initiate", "Plan", "Execute", "Monitor", "Close"]
    srow = "".join(f'<i class="{"on" if i==1 else ""}"></i>' for i in range(len(steps)))
    tool_cards = "".join(
        f'<a class="card" href="tools/{slug}.html"><h4>{icon} {title}</h4>'
        f'<p>{desc}</p></a>' for slug, icon, title, tag, desc in TOOLS)
    ref_cards = "".join(
        f'<a class="card" href="reference/{slug}.html"><h4>{icon} {title}</h4>'
        f'<p>{desc}</p></a>' for slug, icon, title, desc in REF)
    body = f"""<main class="wrap" id="main">
  <section class="hero">
    <div class="steps-row" aria-hidden="true" title="Initiate · Plan · Execute · Monitor · Close">{srow}</div>
    <div class="eyebrow">Self-study course · work at your own pace</div>
    <h1>Project management,<br>from idea to done</h1>
    <p class="lede">A practical, beginner's course in running projects — scope, schedule, budget, risk, a team and stakeholders — the disciplined way, so your projects land on time and on purpose. In plain language, with one real project you plan the whole way through.</p>
    <div class="cta-row">
      <a class="btn primary" href="lessons/00-foundations.html">Start Lesson 1 →</a>
      <a class="btn" href="podcast.html">🎧 Listen to the course</a>
      <a class="btn" href="reference/roadmap.html">The roadmap</a>
      <span id="continue"></span>
    </div>
    <div class="facts">
      <div class="fact"><b>{TOTAL}</b><span>short lessons</span></div>
      <div class="fact"><b>{len(MODULES)}</b><span>modules</span></div>
      <div class="fact"><b>{len(TOOLS)}</b><span>tools you’ll use</span></div>
      <div class="fact"><b>1</b><span>project you’ll plan</span></div>
    </div>
  </section>
  <hr class="div">
  <section>
    <div class="sec-head"><div class="eyebrow">The rhythm</div><h2>How each lesson works</h2>
      <p>Every lesson has the same four parts, so you never feel lost. No special software — a notebook or a spreadsheet is plenty.</p></div>
    <div class="steps">
      <div class="step"><div class="num">01</div><h4>Listen / read</h4><p>The idea in plain, spoken words. Read it, or play the audio episode.</p></div>
      <div class="step"><div class="num">02</div><h4>Key terms</h4><p>Every new word defined the first time you meet it. Nothing assumed.</p></div>
      <div class="step"><div class="num">03</div><h4>Do this</h4><p>A small hands-on exercise with a ready-made template or dataset.</p></div>
      <div class="step"><div class="num">04</div><h4>Self-check</h4><p>Three quick questions with hidden answers, so you know it stuck.</p></div>
    </div>
  </section>
  <section>
    <div class="callout"><div class="eyebrow">The project you’ll plan</div>
      <h3>Relocating the company to a new office</h3>
      <p>One ordinary project threads through every lesson — moving the company to a new building. You’ll watch it go from a one-line idea to a charter, a scope, a schedule with a critical path, a budget, a risk register, a running team and a clean close — so the tools connect into one story. The exercises then let you plan a project of your own.</p></div>
  </section>
  <section>
    <div class="sec-head"><div class="eyebrow">The curriculum</div><h2>{TOTAL} lessons, {len(MODULES)} modules</h2>
      <p>Open a module to see its lessons, or click its name to start reading. Tick each lesson as you finish — your progress saves automatically and follows you to every page.</p></div>
    <div id="curriculum"></div>
    <p style="margin-top:14px; font-size:12.5px; color:var(--faint)">Progress is stored only in this browser on this device. <button class="reset" id="reset">Reset all progress</button></p>
  </section>
  <section>
    <div class="sec-head"><div class="eyebrow">Fill-in tools</div><h2>Templates</h2>
      <p>Open a template, copy it, and use it on your own project. Each links back to the lesson that explains it.</p></div>
    <div class="grid2">{tool_cards}</div>
  </section>
  <section>
    <div class="sec-head"><div class="eyebrow">Reference</div><h2>Cheat sheets &amp; more</h2>
      <p>One-page references, every term defined, reputable further reading, and the practice data.</p></div>
    <div class="grid3">{ref_cards}</div>
  </section>
</main>"""
    return write("index.html", page("", SITE_TITLE, body, "index.html", "Home"))

def build_podcast():
    rows = ['<article class="prose"><a class="lead-back" href="index.html">← Course home</a>'
            '<h1>🎧 The Podcast</h1>'
            '<p>Every lesson of the course as an audio episode — listen on the go, then open the '
            'lesson to do the exercise. Each episode is the lesson rewritten for the ear, read by '
            'a natural neural voice. Episodes that aren’t generated yet show as '
            '<strong>coming soon</strong> and start playing automatically once added.</p>',
            '<div class="pod-playbar"><button class="btn primary" id="play-all" type="button" aria-pressed="false">▶&nbsp; Play all episodes</button><span class="pod-nowplaying" id="now-playing" hidden></span></div>']
    rows.append('<div class="pod-group"><h3>Welcome</h3>'
                '<div class="pod-ep"><div class="pod-head"><span class="pod-num">Intro</span>'
                '<a class="pod-title" href="lessons/00-foundations.html">Welcome &amp; how the course works</a></div>'
                '<div class="audio-block"><span class="audio-label">🎧 Listen</span>'
                '<audio controls preload="metadata" src="podcast/00-intro.mp3"></audio></div></div></div>')
    for m in MODULES:
        eps = []
        for e in m["eps"]:
            num = f'{e["w"]:02d}'
            eps.append(
                f'<div class="pod-ep"><div class="pod-head"><span class="pod-num">Episode {e["w"]}</span>'
                f'<a class="pod-title" href="{m["file"]}#ep-{e["w"]}">{e["t"]}</a></div>'
                f'<div class="audio-block"><span class="audio-label">🎧 Listen</span>'
                f'<audio controls preload="metadata" src="podcast/episode-{num}.mp3"></audio></div></div>')
        rows.append(f'<div class="pod-group"><h3>Module {m["n"]} · {m["name"]}</h3>' + "".join(eps) + '</div>')
    rows.append("</article>")
    body = '<main class="wrap" id="main">' + "".join(rows) + "</main>"
    return write("podcast.html", page("", "Podcast · " + SITE_TITLE, body, "podcast.html", "Podcast"))

def build_lessons():
    made = []
    for m in MODULES:
        href = m["file"]
        slug = os.path.splitext(os.path.basename(href))[0]
        inner = frag(f"lessons/{slug}.html")
        body = wrap_prose("../", inner)
        made.append(write(href, page("../", f'{m["name"]} · {SITE_TITLE}', body, href, m["name"])))
    return made

def build_simple(group, items):
    made = []
    for it in items:
        slug, title = it[0], it[2]
        inner = frag(f"{group}/{slug}.html")
        body = wrap_prose("../", inner)
        href = f"{group}/{slug}.html"
        made.append(write(href, page("../", f"{title} · {SITE_TITLE}", body, href, title)))
    return made

def main():
    made = [build_curriculum_js(), build_index(), build_podcast()]
    made += build_lessons()
    made += build_simple("tools", TOOLS)
    made += build_simple("reference", REF)
    print(f"Built {len(made)} files:")
    for r in made:
        print("  ", r)

if __name__ == "__main__":
    main()
