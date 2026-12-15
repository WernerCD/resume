# Chris Werner - resume site

A one-page web resume, published with GitHub Pages (planned address: wernercd.com).

## Pages
| Page | What it is |
|---|---|
| `site/index.html` | the resume: summary, skills, experience, education, certifications; Print button saves a PDF |
| `site/changes.html` | what changed, newest first |
| `site/404.html` | not-found page |

All three are **generated**. Never edit them by hand.

## Edit the content
1. Change `data-src/resume.json` (resume text) or `data-src/changes.json` (change log).
2. `python tools/build_site.py` writes the pages.
3. `python tools/check_site.py` must say `check_site OK`. CI runs it (with `build_site --check`) before every deploy.

`base` in `resume.json` is the path the site is served from: `/` for the custom domain.

## Rules
- Public page: no email address and no phone number (check_site fails on either). Contact goes through LinkedIn.
- The Word resume is the master; this site follows it.

## Deploy
Push to `main`. `.github/workflows/pages.yml` checks the site, stamps `?v=dev` with the commit id and deploys `site/`.
