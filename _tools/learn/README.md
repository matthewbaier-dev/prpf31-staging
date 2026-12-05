# Learning path generator

Not part of the public site. Folders that start with an underscore are left out when GitHub Pages builds the site.

- content.py holds all the text for /learn/: the hub, the five stages, the 33 steps and the seven guides.
- build.py turns it into static pages.

To rebuild after editing content.py, run this from the repo root:

    python3 _tools/learn/build.py .

Styles and progress tracking live in assets/learn.css and assets/learn.js.

## Site menu and other pages (Dec 4, 2026)

- The site menu lives in NAV_GROUPS and NAV_LINKS in build.py (Learn, Community, Research & Trials,
  Testing & Care, then About and Questions). The home page has its own copy in index.html: change both.
- build.py also builds the About page (/about/), currently a draft placeholder.
- The Vision Loss Simulator page (vision-loss-simulator/index.html) is now edited by hand. build.py no
  longer rebuilds it (build_vision() is out of date and not called); it only refreshes the page's menu.
