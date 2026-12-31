#!/usr/bin/env python3
"""Builds the PRPF31 Academy pages into the staging repo."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import content as C
import pages as P
import signup as S

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/prpf31-staging"
BASE = "https://prpf31.org"

TYPE = {
    "video": ("Video", "Watch"),
    "reading": ("Reading", "Read"),
    "interactive": ("Interactive", "Try it"),
    "audio": ("Audio", "Listen"),
    "course": ("Course", "Open the course"),
    "paper": ("Research paper", "Read the paper"),
    "guide": ("Our guide", "Read our guide"),
}

ICON = {
    "video": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10.5 9.2l4.6 2.8-4.6 2.8z" fill="currentColor" stroke="none"/>',
    "reading": '<path d="M3.5 5.5h5.5a3 3 0 0 1 3 3v11a2.5 2.5 0 0 0-2.5-2.5h-6z"/><path d="M20.5 5.5h-5.5a3 3 0 0 0-3 3v11a2.5 2.5 0 0 1 2.5-2.5h6z"/>',
    "interactive": '<path d="M6 3.5l12.5 6.2-5.6 1.6-2.4 5.5z"/><path d="M13.2 11.5l5 5"/>',
    "audio": '<path d="M4 15.5V12a8 8 0 0 1 16 0v3.5"/><rect x="3" y="14" width="4.5" height="6.5" rx="1.5"/><rect x="16.5" y="14" width="4.5" height="6.5" rx="1.5"/>',
    "course": '<path d="M2 9.5l10-5 10 5-10 5z"/><path d="M6 11.5v4.8c3.4 2.3 8.6 2.3 12 0v-4.8"/><path d="M21 10v5"/>',
    "paper": '<path d="M6 2.5h8.5l4 4v15H6z"/><path d="M14 2.5v4.5h4.5"/><path d="M9 12h6.5M9 15.5h6.5"/>',
    "guide": '<path d="M2 12s3.8-6.5 10-6.5S22 12 22 12s-3.8 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "ext": '<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5.2l3.2 2"/>',
    "steps": '<path d="M4 6h3M4 12h3M4 18h3M10 6h10M10 12h10M10 18h10"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "back": '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    "path": '<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.5 6H15a3.5 3.5 0 0 1 0 7H9a3.5 3.5 0 0 0 0 7h6.5"/>',
    "people": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M15.6 14.3c3 .1 5.4 2.4 5.4 5.7"/>',
}

def icon(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICON[name]}</svg>'

def esc(s):
    return html.escape(s, quote=False)

def attr(s):
    return html.escape(s, quote=True)

def is_ext(url):
    return url.startswith("http")

NEWTAB = '<span class="vh"> (opens in a new tab)</span>'

def link(text, url, cls=""):
    c = f' class="{cls}"' if cls else ""
    if is_ext(url):
        return f'<a{c} href="{attr(url)}" target="_blank" rel="noopener">{text}{NEWTAB}</a>'
    return f'<a{c} href="{attr(url)}">{text}</a>'

def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    def rep(m):
        return link(m.group(1), html.unescape(m.group(2)))
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", rep, s)
    return s

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def markup(text):
    out = []
    for block in [b.strip("\n") for b in text.strip().split("\n\n") if b.strip()]:
        lines = block.split("\n")
        if block.startswith("## "):
            h = block[3:].strip()
            out.append(f'<h2 id="{slugify(h)}">{esc(h)}</h2>')
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in lines):
            out.append('<ol class="num">' + "".join(f"<li>{inline(re.sub(r'^\d+\. ', '', l))}</li>" for l in lines) + "</ol>")
        elif block.startswith("> "):
            out.append(f'<p class="callout">{inline(" ".join(l[2:] if l.startswith("> ") else l for l in lines))}</p>')
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)

# ---------- shared chrome ----------

NAV_GROUPS = [
    ("learn", "Learn", [("/learn/", "PRPF31 Academy"), ("/#what-is-prpf31", "PRPF31 Explained"), ("/#symptoms", "Symptoms"), ("/inheritance/", "Inheritance"), ("/vision-loss-simulator/", "Vision Loss Simulator")]),
    ("community", "Community", [("/#community", "Our Private Group"), ("/sign-up/", "Sign Up"), ("/community-map/", "Community Map"), ("/#why-organize", "Why We Organize")]),
    ("research", "Research &amp; Trials", [("/#why-prpf31-is-different", "Why PRPF31 Is Different"), ("/#treatment-research", "Research"), ("/#which-trials", "Which Trials Fit You"), ("/clinical-trials/", "Clinical Trials")]),
    ("care", "Testing &amp; Care", [("/#genetic-testing", "Genetic Testing"), ("/test-results/", "Understanding a Test Result"), ("/#next-steps", "Next Steps")]),
]
NAV_LINKS = [("about", "/about/", "About"), ("faq", "/#faq", "Questions")]
CURRENT = ' aria-current="page"'

def nav(current="learn", path=None):
    """Site menu. The group or link named by `current` is marked, and so is the item for `path`.
    The home page carries its own copy of this menu in index.html: keep the two the same."""
    g = []
    for gid, label, items in NAV_GROUPS:
        lis = "".join(f'<li><a href="{h}"{CURRENT if h == path else ""}>{t}</a></li>' for h, t in items)
        cur = " is-current" if gid == current else ""
        g.append(f'''        <div class="menu-group">
          <button type="button" class="group-toggle{cur}" aria-expanded="false" aria-controls="menu-{gid}">{label}</button>
          <p class="group-label" id="menu-{gid}-label">{label}</p>
          <ul class="group-list" id="menu-{gid}" aria-labelledby="menu-{gid}-label">{lis}</ul>
        </div>''')
    for lid, href, label in NAV_LINKS:
        if lid == current:
            g.append(f'        <div class="menu-group menu-single"><a class="group-link is-current" href="{href}" aria-current="page">{label}</a></div>')
        else:
            g.append(f'        <div class="menu-group menu-single"><a class="group-link" href="{href}">{label}</a></div>')
    return "\n".join(g)

def refresh_nav(path, current):
    """Swap in the current menu on a page that is maintained by hand rather than built here."""
    full = os.path.join(OUT, path.lstrip("/"), "index.html")
    html = open(full).read()
    start = html.index('<div class="menu-panel" id="menu-panel">\n') + len('<div class="menu-panel" id="menu-panel">\n')
    end = html.index('\n      </div>\n    </nav>', start)
    with open(full, "w") as f:
        f.write(html[:start] + nav(current, path) + html[end:])

def page(title, desc, path, hero, body, extra_head="", full_title=None, strip=True, current="learn", title_suffix=" | PRPF31 Academy", extra_script=""):
    canonical = BASE + path
    return f'''<!doctype html>
<html lang="en" data-total="{len(ALL_STEPS)}" data-stage-starts="{",".join(str(st["steps"][0]["n"]) for st in C.STAGES)}">
<head>
<meta name="robots" content="noindex, nofollow">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full_title or (title + title_suffix))}</title>
<meta name="description" content="{attr(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PRPF31.org">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{attr(full_title or title)}">
<meta property="og:description" content="{attr(desc)}">
<meta property="og:image" content="https://prpf31.org/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/newsreader-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/learn.css">
<script>document.documentElement.classList.add('js');</script>
{extra_head}</head>
<body>
<div class="staging-banner">Staging preview of unpublished changes. The live site is <a href="https://prpf31.org">prpf31.org</a>.</div>
<a class="skip" href="#main">Skip to main content</a>

<div class="sitebar">
  <div class="wrap sitebar-inner">
    <a class="site-name" href="/"><img class="site-icon" src="/assets/logo-icon.svg" width="32" height="32" alt="">PRPF31<span>.org</span><span class="vh"> home</span></a>
    <a class="bar-cta" href="/sign-up/"{CURRENT if path == "/sign-up/" else ""}>Sign Up</a>
    <nav class="sitenav" aria-label="Site">
      <button type="button" class="menu-toggle" aria-expanded="false" aria-controls="menu-panel"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 6h18M3 12h18M3 18h18"/></svg>Menu</button>
      <div class="menu-panel" id="menu-panel">
{nav(current, path)}
      </div>
    </nav>
  </div>
</div>
{course_strip(path) if strip else ""}
{hero}

<main id="main" tabindex="-1">
{body}
</main>

<footer>
  <div class="wrap">
    <p>This site is for general information and is not medical advice. Please talk with a retina specialist or genetic counselor about your own situation.</p>
    <p>Links to other websites open in a new tab.</p>
    <p>&copy; 2026 PRPF31.org &middot; <a href="/privacy.html">Privacy</a> &middot; <a href="mailto:hello@prpf31.org">hello@prpf31.org</a></p>
  </div>
</footer>
<script src="/assets/learn.js" defer></script>
{extra_script}</body>
</html>
'''

def hero(crumbs, eyebrow, h1, lede, meta="", extra=""):
    cr = ""
    if crumbs:
        parts = []
        for i, (t, u) in enumerate(crumbs):
            if u:
                parts.append(f'<li><a href="{u}">{t}</a></li>')
            else:
                parts.append(f'<li aria-current="page">{t}</li>')
        cr = f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(parts)}</ol></nav>'
    return f'''<header class="lp-hero">
  <div class="wrap lp-hero-inner">
    {cr}
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    {meta}
    {extra}
  </div>
</header>'''

def pills(items):
    return '<ul class="pills">' + "".join(f'<li>{icon(i)}<span>{t}</span></li>' for i, t in items) + "</ul>"

def progress(stage_n, steps, label="steps done"):
    ids = ",".join(str(s) for s in steps)
    total = len(steps)
    return f'''<div class="progress" data-progress data-steps="{ids}">
      <div class="progress-bar" role="progressbar" aria-label="Progress in chapter {stage_n}" aria-valuemin="0" aria-valuemax="{total}" aria-valuenow="0"><span style="width:0%"></span></div>
      <p class="progress-text"><span data-done>0</span> of {total} {label}</p>
    </div>'''

def course_strip(path):
    ids = ",".join(str(s["n"]) for s in ALL_STEPS)
    total = len(ALL_STEPS)
    label = "Your progress" if path == "/learn/" else '<a href="/learn/">PRPF31 Academy</a>'
    return f'''<div class="course-progress">
  <div class="wrap cp-inner" data-progress data-steps="{ids}">
    <p class="cp-label">{label}</p>
    <div class="progress-bar" role="progressbar" aria-label="Progress through the whole course" aria-valuemin="0" aria-valuemax="{total}" aria-valuenow="0"><span style="width:0%"></span></div>
    <p class="progress-text"><span data-done>0</span> of {total} steps done</p>
  </div>
</div>'''

def stage_done_block(st):
    ids = ",".join(str(s["n"]) for s in st["steps"])
    n = st["n"]
    if n < len(C.STAGES):
        nx = C.STAGES[n]
        rest = f'Next: <a href="/learn/{nx["slug"]}/">Chapter {nx["n"]}, {esc(nx["title"])}</a>'
        last = ""
    else:
        rest = 'A few earlier steps are still open: <a href="/learn/" data-next-open>continue where you left off</a>.'
        last = " data-last"
    return f'<div class="stage-done" data-stage-done="{ids}"{last} role="status" hidden><p>{icon("check")}<span><strong>Chapter {n} done.</strong> {rest}</span></p></div>'

def course_done_block():
    total = len(ALL_STEPS)
    return f'''<div class="course-done" data-course-done role="status" hidden>
    <h2>You've Finished PRPF31 Academy</h2>
    <p>You've ticked off all {total} steps. Keep the Conversation Toolkit handy for appointments and come back to the Going Deeper sections whenever you want more.</p>
    <p>If anything was unclear or missing, please tell us at <a href="mailto:hello@prpf31.org">hello@prpf31.org</a>.</p>
  </div>'''

def stepper(current):
    items = []
    for st in C.STAGES:
        cur = st["n"] == current
        ids = ",".join(str(s["n"]) for s in st["steps"])
        a = ' aria-current="step"' if cur else ""
        items.append(f'<li class="{"is-current" if cur else ""}" data-stage-steps="{ids}"><a href="/learn/{st["slug"]}/"{a}><span class="dot">{st["n"]}</span><span class="lbl">{esc(st["title"])}</span></a></li>')
    return f'<nav class="stepper" aria-label="Chapters"><ol>{"".join(items)}</ol></nav>'

def done_toggle(n, title):
    return f'''<label class="done"><input type="checkbox" data-step="{n}"><span class="done-box">{icon("check")}</span><span class="done-text">Mark as done</span><span class="vh">: step {n}, {esc(title)}</span></label>'''

def step_card(s, stage):
    kind, verb = TYPE[s["type"]]
    note = f'<p class="step-note">{inline(s["note"])}</p>' if s.get("note") else ""
    ext = icon("ext", "ic ic-sm") if is_ext(s["url"]) else icon("arrow", "ic ic-sm")
    btn = link(f'{verb}{ext}<span class="vh">: {esc(s["title"])}</span>', s["url"], "btn-step")
    return f'''<li class="step t-{s["type"]}" id="step-{s["n"]}">
        <div class="step-num" aria-hidden="true">{s["n"]}</div>
        <div class="step-body">
          <p class="step-meta"><span class="badge b-{s["type"]}">{icon(s["type"])}{kind}</span><span class="src">{esc(s["source"])}</span><span class="time">{icon("clock", "ic ic-sm")}{esc(s["time"])}</span></p>
          <h3><span class="vh">Step {s["n"]}: </span>{esc(s["title"])}</h3>
          <p class="step-why">{inline(s["why"])}</p>
          {note}
          <div class="step-actions">{btn}{done_toggle(s["n"], s["title"])}</div>
        </div>
      </li>'''

def optional_card(o):
    kind, verb = TYPE[o["type"]]
    note = f'<p class="step-note">{inline(o["note"])}</p>' if o.get("note") else ""
    if o["url"]:
        ext = icon("ext", "ic ic-sm") if is_ext(o["url"]) else icon("arrow", "ic ic-sm")
        act = '<div class="step-actions">' + link(f'{verb}{ext}<span class="vh">: {esc(o["title"])}</span>', o["url"], "btn-step btn-ghost") + "</div>"
    else:
        act = '<p class="soon">Coming soon</p>'
    return f'''<li class="opt">
        <p class="step-meta"><span class="badge b-{o["type"]}">{icon(o["type"])}{kind}</span><span class="src">{esc(o["source"])}</span><span class="time">{icon("clock", "ic ic-sm")}{esc(o["time"])}</span></p>
        <h3>{esc(o["title"])}</h3>
        <p class="step-why">{inline(o["why"])}</p>
        {note}
        {act}
      </li>'''

def terms_block(terms):
    rows = "".join(f'<div class="term"><dt>{esc(t)}</dt><dd>{inline(d)}</dd></div>' for t, d in terms)
    return f'<dl class="terms">{rows}</dl>'

def checks_block(checks):
    out = []
    for i, (q, a) in enumerate(checks, 1):
        out.append(f'<details class="check"><summary><span class="q-num">{i}</span><span class="q">{esc(q)}</span><span class="plus" aria-hidden="true"></span></summary><div class="answer"><p><strong>Answer.</strong> {inline(a)}</p></div></details>')
    return '<div class="checks">' + "".join(out) + "</div>"

def write(path, text):
    full = os.path.join(OUT, path.lstrip("/"))
    if full.endswith("/"):
        full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(text)
    return full

# ---------- pages ----------

ALL_STEPS = [s for st in C.STAGES for s in st["steps"]]
STEP_STAGE = {s["n"]: st for st in C.STAGES for s in st["steps"]}

def build_hub():
    total_steps = len(ALL_STEPS)
    meta = pills([("layers", "5 chapters"), ("steps", f"{total_steps} steps"), ("clock", "About 8 hours")])
    actions = f'''<div class="hero-actions">
      <a class="btn btn-primary" href="/learn/chapter-1/#step-1" data-continue>Start with step 1{icon("arrow", "ic ic-sm")}</a>
      <a class="btn btn-secondary" href="#chapters">See the five chapters</a>
    </div>'''
    h = hero(None, C.EYEBROW, esc(C.TITLE), esc(C.HUB["lede"]), meta, actions)
    intro = "".join(f"<p>{inline(p)}</p>" for p in C.HUB["intro"])
    how_icons = ["path", "layers", "check"]
    how = "".join(f'<li class="how-card">{icon(how_icons[i], "ic ic-lg")}<h3>{esc(t)}</h3><p>{inline(d)}</p></li>' for i, (t, d) in enumerate(C.HUB["how"]))
    road = []
    for st in C.STAGES:
        first, last = st["steps"][0]["n"], st["steps"][-1]["n"]
        ids = ",".join(str(s["n"]) for s in st["steps"])
        road.append(f'''<li class="road-item" data-stage-steps="{ids}">
        <div class="road-dot" aria-hidden="true"><span>{st["n"]}</span></div>
        <div class="road-card">
          <p class="road-kicker">Chapter {st["n"]} &middot; Steps {first} to {last}</p>
          <h3><a href="/learn/{st["slug"]}/">{esc(st["title"])}</a></h3>
          <p>{esc(st["summary"])}</p>
          <p class="road-meta">{icon("clock", "ic ic-sm")}{esc(st["time"])} <span class="sep" aria-hidden="true">&middot;</span> {len(st["steps"])} steps</p>
          {progress(st["n"], [s["n"] for s in st["steps"]])}
        </div>
      </li>''')
    guides = []
    for g in C.GUIDES:
        st = STEP_STAGE[g["step"]]
        guides.append(f'<li><a href="/learn/{g["slug"]}/"><span class="g-step">Step {g["step"]}</span><span class="g-title">{esc(g["title"])}</span><span class="g-lede">{esc(g["lede"])}</span></a></li>')
    body = f'''
<div class="wrap lp-main">
  {course_done_block()}
  <section class="lp-section intro" aria-labelledby="who-h">
    <h2 id="who-h">Who This Is For</h2>
    {intro}
  </section>

  <section class="lp-section" aria-labelledby="how-h">
    <h2 id="how-h">How It Works</h2>
    <ul class="how-grid">{how}</ul>
  </section>

  <section class="lp-section" id="chapters" aria-labelledby="chapters-h">
    <h2 id="chapters-h">The Five Chapters</h2>
    <ol class="roadmap">
      {"".join(road)}
    </ol>
  </section>

  <section class="lp-section" aria-labelledby="guides-h">
    <h2 id="guides-h">Our Short Guides</h2>
    <p>Seven of the steps are short guides we wrote ourselves, for topics where we couldn't find a good plain explanation elsewhere. You'll meet each one in its place along the way.</p>
    <ul class="guide-list">{"".join(guides)}</ul>
  </section>

  <section class="lp-section" aria-labelledby="note-h">
    <h2 id="note-h">Before You Start</h2>
    <p class="callout">{esc(C.HUB["note"])}</p>
    <p class="reset-row"><button type="button" class="btn-text" data-reset>Clear my progress on this device</button></p>
  </section>
</div>'''
    write("/learn/", page(C.TITLE, C.HUB["lede"], "/learn/", h, body, full_title=C.FULL_TITLE))

def build_stage(st):
    n = st["n"]
    steps = [s["n"] for s in st["steps"]]
    meta = pills([("clock", st["time"]), ("steps", f'{len(steps)} steps, {steps[0]} to {steps[-1]}')])
    h = hero([(C.SHORT, "/learn/"), (f"Chapter {n}", None)], f"Chapter {n} of 5", esc(st["title"]), esc(st["outcome"]), meta, progress(n, steps, "steps done in this chapter"))
    cards = "\n      ".join(step_card(s, st) for s in st["steps"])
    opt = ""
    if st["optional"]:
        opt = f'''
  <section class="lp-section" aria-labelledby="opt-h">
    <h2 id="opt-h">Going Deeper</h2>
    <p>These are optional, for anyone who wants to go further before moving on.</p>
    <ul class="opt-list">
      {"".join(optional_card(o) for o in st["optional"])}
    </ul>
  </section>'''
    prev_st = C.STAGES[n - 2] if n > 1 else None
    next_st = C.STAGES[n] if n < len(C.STAGES) else None
    pager = '<nav class="pager" aria-label="Previous and next chapter">'
    if prev_st:
        pager += f'<a class="pager-prev" href="/learn/{prev_st["slug"]}/"><span class="pager-dir">{icon("back", "ic ic-sm")}Previous chapter</span><span class="pager-title">Chapter {prev_st["n"]}: {esc(prev_st["title"])}</span></a>'
    else:
        pager += f'<a class="pager-prev" href="/learn/"><span class="pager-dir">{icon("back", "ic ic-sm")}Back to</span><span class="pager-title">Course overview</span></a>'
    if next_st:
        pager += f'<a class="pager-next" href="/learn/{next_st["slug"]}/"><span class="pager-dir">Next chapter{icon("arrow", "ic ic-sm")}</span><span class="pager-title">Chapter {next_st["n"]}: {esc(next_st["title"])}</span></a>'
    else:
        pager += f'<a class="pager-next" href="/learn/"><span class="pager-dir">Finished{icon("arrow", "ic ic-sm")}</span><span class="pager-title">Back to the overview</span></a>'
    pager += "</nav>"
    body = f'''
<div class="wrap lp-main">
  {stepper(n)}
  <section class="lp-section" aria-labelledby="why-h">
    <h2 id="why-h">Why This Chapter</h2>
    <p>{inline(st["why"])}</p>
  </section>

  <section class="lp-section" aria-labelledby="steps-h">
    <h2 id="steps-h">The Steps</h2>
    <ol class="steps-list">
      {cards}
    </ol>
    {stage_done_block(st)}{course_done_block() if n == len(C.STAGES) else ""}
  </section>
{opt}
  <section class="lp-section" aria-labelledby="terms-h">
    <h2 id="terms-h">Words to Know</h2>
    {terms_block(st["terms"])}
  </section>

  <section class="lp-section" aria-labelledby="check-h">
    <h2 id="check-h">Check Yourself</h2>
    <p>Think of your answer first, then open each question to compare.</p>
    {checks_block(st["checks"])}
  </section>

  {pager}
</div>'''
    write(f'/learn/{st["slug"]}/', page(f'Chapter {n}: {st["title"]}', st["outcome"], f'/learn/{st["slug"]}/', h, body))

def tests_block(tests):
    out = []
    for name, shows, like, why in tests:
        out.append(f'''<li class="test">
        <h3 id="{slugify(name)}">{esc(name)}</h3>
        <dl>
          <div><dt>What it shows</dt><dd>{inline(shows)}</dd></div>
          <div><dt>What it's like</dt><dd>{inline(like)}</dd></div>
          <div><dt>Why it matters</dt><dd>{inline(why)}</dd></div>
        </dl>
      </li>''')
    return '<ul class="tests">' + "".join(out) + "</ul>"

def glossary_block(items):
    items = sorted(items, key=lambda x: x[0].lower())
    letters = []
    groups = {}
    for t, d in items:
        L = t[0].upper()
        groups.setdefault(L, []).append((t, d))
    jump = '<nav class="az" aria-label="Glossary letters"><ul>' + "".join(f'<li><a href="#g-{L.lower()}">{L}</a></li>' for L in groups) + "</ul></nav>"
    secs = []
    for L, rows in groups.items():
        dl = "".join(f'<div class="term"><dt>{esc(t)}</dt><dd>{inline(d)}</dd></div>' for t, d in rows)
        secs.append(f'<h3 class="az-letter" id="g-{L.lower()}">{L}</h3><dl class="terms terms-wide">{dl}</dl>')
    return jump + "".join(secs)

def build_guide(g):
    st = STEP_STAGE[g["step"]]
    step = next(s for s in st["steps"] if s["n"] == g["step"])
    meta = pills([("clock", step["time"] + " read"), ("guide", "Written by PRPF31.org")])
    h = hero([(C.SHORT, "/learn/"), (f"Chapter {st['n']}", f"/learn/{st['slug']}/"), (f"Step {g['step']}", None)],
             f"Our Guide &middot; Step {g['step']} of {len(ALL_STEPS)}", esc(g["title"]), esc(g["lede"]), meta)
    parts = [markup(g["body"])]
    if g.get("tests"):
        parts.append(tests_block(g["tests"]))
    if g.get("after"):
        parts.append(markup(g["after"]))
    if g.get("glossary"):
        parts.append('<h2 id="glossary">Glossary</h2>')
        parts.append(glossary_block(g["glossary"]))
    src = ""
    if g["sources"]:
        lis = "".join(f'<li>{link(esc(t), u)}</li>' for t, u in g["sources"])
        src = f'<section class="sources" aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ol>{lis}</ol></section>'
    nxt_n = g["step"] + 1
    if nxt_n <= len(ALL_STEPS):
        nst = STEP_STAGE[nxt_n]
        nstep = next(s for s in nst["steps"] if s["n"] == nxt_n)
        nxt = f'<a class="pager-next" href="/learn/{nst["slug"]}/#step-{nxt_n}"><span class="pager-dir">Next step{icon("arrow", "ic ic-sm")}</span><span class="pager-title">Step {nxt_n}: {esc(nstep["title"])}</span></a>'
    else:
        nxt = f'<a class="pager-next" href="/learn/"><span class="pager-dir">Finished{icon("arrow", "ic ic-sm")}</span><span class="pager-title">Back to the overview</span></a>'
    back = f'<a class="pager-prev" href="/learn/{st["slug"]}/#step-{g["step"]}"><span class="pager-dir">{icon("back", "ic ic-sm")}Back to</span><span class="pager-title">Chapter {st["n"]}: {esc(st["title"])}</span></a>'
    body = f'''
<div class="wrap lp-main">
  <article class="guide">
    {"".join(parts)}
    {src}
    <div class="guide-done">
      <p>Finished this guide?</p>
      {done_toggle(g["step"], g["title"])}
    </div>
    {stage_done_block(st)}{course_done_block() if st["n"] == len(C.STAGES) else ""}
  </article>
  <nav class="pager" aria-label="Back to the chapter and next step">{back}{nxt}</nav>
</div>'''
    write(f'/learn/{g["slug"]}/', page(g["title"], g["lede"], f'/learn/{g["slug"]}/', h, body))

def build_vision():
    # Out of date: the live page is vision-loss-simulator/index.html, edited by hand since Dec 4, 2026.
    # Kept for reference only; not called.
    path = "/vision-loss-simulator/"
    title = "PRPF31 Vision Loss Simulator"
    lede = "See how PRPF31 retinitis pigmentosa (RP11) can change what someone sees in everyday places. Use the controls under each picture to change what it shows."
    h = hero([("Home", "/"), ("Vision Loss Simulator", None)], "Interactive", esc(title), esc(lede))
    day, night = "/assets/img/crossing-day", "/assets/img/crossing-night"
    alts = {
        "day": "A street crossing seen from the curb. Three short bollards stand at the start of a zebra crosswalk that leads to a shop front. A cyclist and a car approach from the left and a blue tram approaches from the right.",
        "night": "The same crossing at night. Street lamps, shop windows and the tram are lit and the wet road reflects the lights. The cyclist in dark clothes, the car and the bollards are dark shapes.",
        "rp_day": "The same crossing with narrowed side vision. The edges are dark, so the cyclist, the car, the tram and the bollards at the sides are hard or impossible to see. The controls below change the simulation.",
        "rp_night": "The same crossing at night with RP. Only the lights stand out: the cyclist, the car, the tram and the bollards fade into the darkness. The controls below change the simulation.",
    }
    def pic(src, alt, cls, extra=""):
        return f'<picture class="{cls}"><source type="image/webp" srcset="{src}.webp"><img class="sim-photo{extra}" src="{src}.jpg" width="1200" height="800" decoding="async"{" loading=\"lazy\"" if cls == "night" else ""} alt="{attr(alt)}"></picture>'
    street = f"""<figure class="sim-scene" id="scene-street">
      <svg class="sim-defs" width="0" height="0" aria-hidden="true" focusable="false">
        <filter id="rp-night" color-interpolation-filters="sRGB"><feComponentTransfer><feFuncR type="gamma" amplitude="0.85" exponent="5.4" offset="0"/><feFuncG type="gamma" amplitude="0.85" exponent="5.4" offset="0"/><feFuncB type="gamma" amplitude="0.85" exponent="5.4" offset="0"/></feComponentTransfer><feColorMatrix type="saturate" values="0.8"/></filter>
        <filter id="cat-glare" x="-25%" y="-25%" width="150%" height="150%" color-interpolation-filters="sRGB">
          <feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.2126 0.7152 0.0722 0 0" result="lum"/>
          <feComponentTransfer in="lum" result="mask"><feFuncA type="table" tableValues="0 0 0 0 0 0 0.05 0.35 0.8 1"/></feComponentTransfer>
          <feComposite in="SourceGraphic" in2="mask" operator="in" result="bright"/>
          <feGaussianBlur in="bright" stdDeviation="4" result="g1"/>
          <feGaussianBlur in="bright" stdDeviation="14" result="g2"/>
          <feGaussianBlur in="bright" stdDeviation="40" result="g3"/>
          <feMerge result="glow"><feMergeNode in="g3"/><feMergeNode in="g2"/><feMergeNode in="g2"/><feMergeNode in="g1"/></feMerge>
          <feComponentTransfer in="glow"><feFuncR type="linear" slope="1.5"/><feFuncG type="linear" slope="1.5"/><feFuncB type="linear" slope="1.5"/></feComponentTransfer>
        </filter>
      </svg>
      <div class="sim-pair">
        <div>
          <p class="sim-label">Typical Vision</p>
          {pic(day, alts["day"], "day")}
          {pic(night, alts["night"], "night")}
        </div>
        <div>
          <p class="sim-label">Vision With RP</p>
          <div class="sim-view">
            {pic(day, alts["rp_day"], "day", " sim-base")}
            {pic(night, alts["rp_night"], "night", " sim-base sim-nightbase")}
            <img class="sim-layer sim-cblur day" src="{day}.jpg" alt="" aria-hidden="true">
            <img class="sim-layer sim-cblur night" src="{night}.jpg" loading="lazy" alt="" aria-hidden="true">
            <img class="sim-layer sim-bloom night" src="{night}.jpg" loading="lazy" alt="" aria-hidden="true">
            <img class="sim-layer sim-glare day" src="{day}.jpg" alt="" aria-hidden="true">
            <img class="sim-layer sim-glare night" src="{night}.jpg" loading="lazy" alt="" aria-hidden="true">
            <div class="sim-layer sim-blur" aria-hidden="true"></div>
            <div class="sim-layer sim-dark" aria-hidden="true"></div>
          </div>
          <div class="sim-control">
            <label class="sim-control-label" for="street-range">Side vision loss</label>
            <div class="sim-range-row"><span aria-hidden="true">Less</span><input class="sim-range" data-sim="side" type="range" id="street-range" min="0" max="100" step="1" value="50"><span aria-hidden="true">More</span></div>
            <p class="sim-level" data-sim="side" aria-hidden="true">Moderate loss</p>
            <div class="sim-checks">
              <label class="sim-check"><input type="checkbox" data-sim-toggle="night" data-sim-scope="scene">At night</label>
              <label class="sim-check"><input type="checkbox" data-sim-toggle="cataract">Add a cataract</label>
            </div>
            <div class="sim-night-control">
              <label class="sim-control-label" for="street-night">Night blindness</label>
              <div class="sim-range-row"><span aria-hidden="true">Less</span><input class="sim-range" data-sim="night" type="range" id="street-night" min="0" max="100" step="1" value="60"><span aria-hidden="true">More</span></div>
              <p class="sim-level" data-sim="night" aria-hidden="true">Moderate night blindness</p>
            </div>
          </div>
        </div>
      </div>
    </figure>"""
    mimg = "/assets/img/meeting-day"
    malt = "A meeting room seen from the doorway. A smiling woman in a navy sweater stands in front of a long table and reaches out to shake hands, with her hand held low in front of her. A yellow wet floor sign stands on the floor to the left. A wall of windows behind her looks out onto trees."
    malt_rp = "The same room with narrowed side vision. Her face and smile can be seen, but her outstretched hand and the wet floor sign are lost in the dark edges. The controls below change the simulation."
    malt_bright = "The same room with bright windows behind her. The windows glare and she appears as a dark outline, so her face is hard to make out. The controls below change the simulation."
    bimg = "/assets/img/meeting-bright"
    room = f"""<figure class="sim-scene" id="scene-room">
      <div class="sim-pair">
        <div>
          <p class="sim-label">Typical Vision</p>
          <picture><source type="image/webp" srcset="{mimg}.webp"><img class="sim-photo" src="{mimg}.jpg" width="1200" height="800" loading="lazy" decoding="async" alt="{attr(malt)}"></picture>
        </div>
        <div>
          <p class="sim-label">Vision With RP</p>
          <div class="sim-view" data-scale="0.78" style="--cx: 47%; --cy: 37%; --r: 27.8%;">
            <picture class="lit"><source type="image/webp" srcset="{mimg}.webp"><img class="sim-photo sim-base" src="{mimg}.jpg" width="1200" height="800" loading="lazy" decoding="async" alt="{attr(malt_rp)}"></picture>
            <picture class="dazzle"><source type="image/webp" srcset="{bimg}.webp"><img class="sim-photo sim-base" src="{bimg}.jpg" width="1200" height="800" loading="lazy" decoding="async" alt="{attr(malt_bright)}"></picture>
            <img class="sim-layer sim-cblur lit" src="{mimg}.jpg" loading="lazy" alt="" aria-hidden="true">
            <img class="sim-layer sim-cblur dazzle" src="{bimg}.jpg" loading="lazy" alt="" aria-hidden="true">
            <img class="sim-layer sim-glare lit" src="{mimg}.jpg" loading="lazy" alt="" aria-hidden="true">
            <img class="sim-layer sim-glare dazzle" src="{bimg}.jpg" loading="lazy" alt="" aria-hidden="true">
            <div class="sim-layer sim-blur" aria-hidden="true"></div>
            <div class="sim-layer sim-dark" aria-hidden="true"></div>
          </div>
          <div class="sim-control">
            <label class="sim-control-label" for="room-range">Side vision loss</label>
            <div class="sim-range-row"><span aria-hidden="true">Less</span><input class="sim-range" data-sim="side" type="range" id="room-range" min="0" max="100" step="1" value="50"><span aria-hidden="true">More</span></div>
            <p class="sim-level" data-sim="side" aria-hidden="true">Moderate loss</p>
            <div class="sim-checks">
              <label class="sim-check"><input type="checkbox" data-sim-toggle="bright">Bright windows</label>
              <label class="sim-check"><input type="checkbox" data-sim-toggle="cataract">Add a cataract</label>
            </div>
          </div>
        </div>
      </div>
    </figure>"""
    sources = [
        ("American Academy of Ophthalmology, EyeNet: Use straylight to plan cataract surgery in retinal dystrophy patients.", "https://www.aao.org/eyenet/article/use-straylight-to-plan-cataract-surgery"),
        ("MSD Manual Professional Version: Cataract.", "https://msdmanuals.com/professional/eye-disorders/cataract/cataract"),
        ("MedlinePlus: Retinitis pigmentosa.", "https://medlineplus.gov/genetics/condition/retinitis-pigmentosa/"),
        ("Factors influencing contrast sensitivity function in eyes with mild cataract. Journal of Clinical Medicine, 2021.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8038429/"),
        ("RNIB: Light sensitivity (photophobia).", "https://www.rnib.org.uk/eye-health/eye-conditions/light-sensitivity"),
        ("Photoaversion in retinitis pigmentosa. British Journal of Ophthalmology, 1989.", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1041666/"),
        ("CNIB: Tips for interacting with people who are blind or partially sighted.", "https://www.cnib.ca/en/node/341"),
        ("Lighthouse Guild: Practical tips for people experiencing low vision.", "https://lighthouseguild.org/?p=16057"),
        ("Michigan Medicine: Vision problems, living with poor eyesight.", "https://uofmhealth.org/health-library/uq2622"),
        ("Guide Dogs Victoria: How to guide someone with low vision.", "https://vic.guidedogs.com.au/resources/about-low-vision/how-to-guide-someone"),
        ("American Printing House for the Blind: Tips for inclusive interactions.", "https://www.aph.org/tips-for-inclusive-interactions"),
    ]
    lis = "".join(f'<li>{link(esc(t), u)}</li>' for t, u in sources)
    body = f'''
<div class="wrap lp-main">
  <section class="lp-section" aria-labelledby="street-h">
    <h2 id="street-h">Crossing a Street</h2>
    <p>As side vision narrows, the way ahead can look clear while a tram, a car and a cyclist approach unseen from the sides.</p>
    {street}
    <p>Night vision is usually the first thing RP affects, because the rods that work in dim light are lost first. Tick At night, then use the night blindness slider to see how a cyclist in dark clothes, a car, a tram or a bollard can disappear while only their lights stand out.</p>
    <p>Cataracts are common in RP. A cataract scatters light inside the eye, so bright lights dazzle: glare spreads out from them, and the rest of the scene looks darker and loses contrast. The type seen most often in RP also blurs the center of vision, especially in bright light. Cataracts can be treated with surgery, so they're worth asking about at check-ups.</p>
  </section>

  <section class="lp-section" aria-labelledby="room-h">
    <h2 id="room-h">Walking Into a Meeting</h2>
    <p>Someone reaching out to shake hands holds their hand low, below the area a person with RP can still see while looking at their face. A wet floor sign by the door can go unseen the same way, even though it's bright yellow.</p>
    {room}
    <p>If someone with RP doesn't take your hand, they probably haven't seen it.</p>
    <p>Bright windows can turn a person into a dark outline. Many people with RP find bright light uncomfortable and see less contrast than other people, even without a cataract. A cataract makes it worse by spreading glare from the window across the person's face. Tick Bright windows to see the effect.</p>
  </section>

  <section class="lp-section" aria-labelledby="around-h">
    <h2 id="around-h">What This Means for the People Around Us</h2>
    <p>RP is easy to miss from the outside. Many of us read, use our phones and look people in the eye, so friends and colleagues are often surprised when we miss a handshake, bump into a chair or walk past someone who waved. The scenes above show why: what's straight ahead can be clear while things to the side, low down or in dim light are missing altogether. As RP progresses, the area we can see gets smaller.</p>
    <p>Some of what we miss can be dangerous, like a cyclist coming up from the side or a step down in a dim restaurant. That's why it helps when the people around us keep an eye out on our behalf, especially at street crossings, on stairs and in the dark. These habits help:</p>
    <ul>
      <li>Say hello and your name when you come up to us, then let us offer a hand first.</li>
      <li>Push chairs in, close drawers and cabinet doors and keep doors fully open or fully closed.</li>
      <li>Mention what we might not see: a step, a low sign, a bag on the floor or a bike coming up beside us.</li>
      <li>In dim places, offer your arm. Please ask before taking ours.</li>
      <li>Take the seat facing the window, so the light falls on your face instead of behind it.</li>
      <li>Tell us when you're leaving, so we're not left talking to an empty space.</li>
    </ul>
    <p>Most of us manage well and want to stay independent, so if you're not sure whether to help, just ask.</p>
  </section>

  <section class="lp-section" aria-labelledby="about-h">
    <h2 id="about-h">About the Simulator</h2>
    <p>These pictures are a simplified view. Real vision with RP varies a great deal from person to person. Your retina specialist can explain what your own test results show.</p>
    <p>To learn more about RP and PRPF31, start with <a href="/learn/">PRPF31 Academy</a>, our free course.</p>
  </section>

  <section class="lp-section sources" aria-labelledby="src-h">
    <h2 id="src-h">Sources</h2>
    <ol>{lis}</ol>
  </section>
</div>'''
    write(path, page(title, lede, path, h, body, extra_head='<link rel="stylesheet" href="/assets/sim.css">\n', strip=False, current="about", title_suffix=" | PRPF31.org", extra_script='<script src="/assets/sim.js" defer></script>\n'))

def build_about():
    # Approved by Matthew and published Dec 15, 2026 (Jordan and Michele reviewed it Dec 14 and 15).
    path = "/about/"
    title = "About the PRPF31 Foundation"
    lede = "The nonprofit behind PRPF31.org, founded by three families living with PRPF31 retinitis pigmentosa."
    h = hero([("Home", "/"), ("About", None)], "About", esc(title), esc(lede))
    body = '''<div class="wrap lp-main">
  <section class="lp-section" aria-labelledby="who-h">
    <h2 id="who-h">Who We Are</h2>
    <p>The PRPF31 Foundation was founded in 2026 by three families living with PRPF31 retinitis pigmentosa (RP11): the Baier, Bergstein and Dudley families. It is a California nonprofit public benefit corporation and runs PRPF31.org, a free, independent community for people and families living with PRPF31 RP, run by patients for patients.</p>
  </section>

  <section class="lp-section" aria-labelledby="mission-h">
    <h2 id="mission-h">Our Mission</h2>
    <p>To bring together people and families affected by PRPF31 wherever they live, help them understand the condition and take part in research, and work with researchers, clinicians and other foundations to move PRPF31 toward treatments.</p>
  </section>

  <section class="lp-section" aria-labelledby="do-h">
    <h2 id="do-h">What We Do</h2>
    <ul>
      <li>Plain-language guides to PRPF31, RP and genetic testing, including <a href="/learn/">PRPF31 Academy</a> – a free online course – and the <a href="/vision-loss-simulator/">Vision Loss Simulator</a>.</li>
      <li>A <a href="/#community">private Facebook group</a> where patients and families can find and support each other.</li>
      <li>Outreach to RP communities in several languages.</li>
      <li>Bringing families and researchers together, so the people living with PRPF31 have a voice in research.</li>
    </ul>
  </section>

  <section class="lp-section" aria-labelledby="ind-h">
    <h2 id="ind-h">Independence</h2>
    <p>The PRPF31 Foundation is independent. We serve everyone affected by PRPF31, not any one family, company or organization, and we make our own decisions. The Foundation does not sell anything and does not take money from companies.</p>
  </section>

  <section class="lp-section" aria-labelledby="contact-h">
    <h2 id="contact-h">Contact</h2>
    <p>Questions or ideas? Email us at <a href="mailto:hello@prpf31.org">hello@prpf31.org</a> or <a href="https://www.facebook.com/profile.php?id=61595063795062">message us on Facebook</a>.</p>
  </section>
</div>'''
    write(path, page(title, lede, path, h, body, strip=False, current="about", title_suffix=" | PRPF31.org"))

def home_figure(fid):
    """Copy a diagram from the home page so there is only one version of it to maintain."""
    src = open(os.path.join(OUT, "index.html")).read()
    m = re.search(r'<figure class="dia" id="' + re.escape(fid) + r'">.*?</figure>', src, re.S)
    assert m, fid
    return m.group(0)

def studies_block(studies):
    out = []
    for name, rows in studies:
        dl = "".join(f'<div><dt>{esc(k)}</dt><dd>{inline(v)}</dd></div>' for k, v in rows)
        out.append(f'<li class="test"><h3 id="{slugify(name)}">{esc(name)}</h3><dl>{dl}</dl></li>')
    return '<ul class="tests">' + "".join(out) + "</ul>"

def build_info_page(p):
    """Standalone pages for people arriving from a search: test results, inheritance and trials. Text is in pages.py."""
    makers = {"md": markup, "terms": terms_block, "studies": studies_block, "figure": home_figure}
    parts = [makers[kind](val) for kind, val in p["body"]]
    items = [("guide", "Written by the PRPF31 Foundation")]
    if p.get("pill"):
        items.insert(0, ("clock", p["pill"]))
    h = hero([("Home", "/"), (esc(p["title"]), None)], p["eyebrow"], esc(p["title"]), esc(p["lede"]), pills(items))
    lis = "".join(f'<li>{link(esc(t), u)}</li>' for t, u in p["sources"])
    body = f'''
<div class="wrap lp-main">
  <article class="guide">
    {"".join(parts)}
    <section class="sources" aria-labelledby="src-h"><h2 id="src-h">Sources</h2><ol>{lis}</ol></section>
  </article>
</div>'''
    write(p["path"], page(p["title"], p["desc"], p["path"], h, body, full_title=p["full_title"], strip=False, current=p["nav"]))

def build_signup():
    """The sign-up form and the community map. Text and forms are in signup.py."""
    t, d = "Sign Up and Be Counted", "Sign up to hear about PRPF31 (RP11) research, studies and trials and be counted on the community map. For people and families living with retinitis pigmentosa 11, anywhere in the world."
    h = hero([("Home", "/"), ("Sign Up", None)], "Community", t, "For people and families living with PRPF31 (RP11), anywhere in the world. It takes about two minutes.", pills([("guide", "Run by the PRPF31 Foundation")]))
    write("/sign-up/", page(t, d, "/sign-up/", h, S.signup_body(), full_title=t + " | PRPF31.org", strip=False, current="community", extra_script='<script src="/assets/signup.js" defer></script>\n'))
    t, d = "PRPF31 Community Map", "Where people and families living with PRPF31 retinitis pigmentosa (RP11) have signed up, by country and US state."
    h = hero([("Home", "/"), ("Community Map", None)], "Community", t, "Where people and families living with PRPF31 (RP11) have signed up, by country and US state.")
    write("/community-map/", page(t, d, "/community-map/", h, S.map_body(), full_title=t + " | PRPF31.org", strip=False, current="community", extra_script='<script src="/assets/community-map.js" defer></script>\n'))

def build_old_vision_redirect():
    # The simulator first went live at /what-rp-can-look-like/; keep that address working.
    new = BASE + "/vision-loss-simulator/"
    write("/what-rp-can-look-like/", f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>PRPF31 Vision Loss Simulator | PRPF31.org</title>
<link rel="canonical" href="{new}">
<meta http-equiv="refresh" content="0; url=/vision-loss-simulator/">
<script>location.replace("/vision-loss-simulator/" + location.hash);</script>
</head>
<body>
<p>This page has moved to the <a href="/vision-loss-simulator/">PRPF31 Vision Loss Simulator</a>.</p>
</body>
</html>
''')

def build_old_stage_redirects():
    # Chapters were called stages when the course first went live; keep the old addresses working.
    for st in C.STAGES:
        old = f"/learn/stage-{st['n']}/"
        new = f"/learn/{st['slug']}/"
        write(old, f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>Chapter {st['n']}: {esc(st['title'])} | PRPF31 Academy</title>
<link rel="canonical" href="{BASE}{new}">
<meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}" + location.hash);</script>
</head>
<body>
<p>This page has moved to <a href="{new}">Chapter {st['n']}: {esc(st['title'])}</a>.</p>
</body>
</html>
''')

if __name__ == "__main__":
    build_hub()
    for st in C.STAGES:
        build_stage(st)
    for g in C.GUIDES:
        build_guide(g)
    # The simulator page is now edited by hand (Dec 4, 2026), so build_vision() is out of date and no longer
    # runs; only its menu is refreshed here.
    refresh_nav("/vision-loss-simulator/", "learn")
    build_about()
    for p in P.PAGES:
        build_info_page(p)
    build_signup()
    build_old_vision_redirect()
    build_old_stage_redirects()
    # sanity: every guide URL used in steps exists
    slugs = {"/learn/" + g["slug"] + "/" for g in C.GUIDES}
    for s in ALL_STEPS:
        if s["type"] == "guide":
            assert s["url"] in slugs, s["url"]
    assert [s["n"] for s in ALL_STEPS] == list(range(1, len(ALL_STEPS) + 1))
    print("built", 4 + len(P.PAGES) + len(C.STAGES) + len(C.GUIDES), "pages into", OUT)
