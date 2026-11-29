# Learning path generator

Not part of the public site. Folders that start with an underscore are left out when GitHub Pages builds the site.

- content.py holds all the text for /learn/: the hub, the five stages, the 33 steps and the seven guides.
- build.py turns it into static pages.

To rebuild after editing content.py, run this from the repo root:

    python3 _tools/learn/build.py .

Styles and progress tracking live in assets/learn.css and assets/learn.js.
