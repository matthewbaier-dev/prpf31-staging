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

## Information pages (Dec 30, 2026)

- pages.py holds the text for /test-results/, /inheritance/ and /clinical-trials/. build.py turns it into pages.
- The trials page gives study details from ClinicalTrials.gov. Check them again before publishing and at least
  every few months, then update the text and the CHECKED date at the top of pages.py.
- The inheritance diagram is copied from the home page when the site is built, so edit it there.
- When these pages go live, add them to the live site's sitemap.xml.

## Sign-up form and community map (Dec 30, 2026)

- signup.py holds the text for /sign-up/ and /community-map/. build.py turns it into pages.
- ENDPOINT in signup.py is empty, so the form is a preview: it checks the answers, then sends and saves nothing.
  At launch it gets the address of the Foundation's own Google Apps Script.
- assets/community-map.json holds the map's totals. They are made up while "sample" is true, which also shows the
  sample notices. Real totals must follow the rule on the page: no country or state under five.
- _tools/map/make_shapes.mjs made the outlines and the country list in shapes.json. Its header says how to rerun it.
- privacy.html is a draft that goes with the form. It needs a lawyer's review before either is published.
- When these pages go live, add them to the live site's sitemap.xml.
