# Teaching the Historical Sciences: working guide

Static site for K–12 science teachers (case studies for grades 6–12, activities for K–5), by Ron Gray (ron.gray@nau.edu). Live at https://www.teachingthehistoricalsciences.com (GitHub Pages from `main`; domain at Squarespace; `CNAME` file in the repo).

## Ron's rules
- **Never use em dashes** in anything written for Ron or the site.
- Word documents: page numbers at the bottom right.
- Commit with `git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit`, push with `git -c push.negotiate=true push origin HEAD:main`. End commit messages with the attribution lines the session gives.
- Before committing, revert regenerated PDFs and Word files that didn't really change (the tools rewrite all of them).
- Strategies always appear in the book's order, never numbered or grouped: multiple working hypotheses, abduction, reasoning from analogy, consilience of evidence, retrodiction, narrative reasoning, model-based inference.
- Images are self-hosted; free resources only; links verified before adding. Fossil photos lead, restorations are labeled as models. Revised conclusions are framed as good reasoning improved by new evidence.
- Spanish materials are student-facing only (Claude's translation, awaiting native-speaker review). Teacher notes, keys, case and strategy pages stay in English.
- Update the project doc `claude/site-status.md` (short) at the end of a working session, not after every change.

## Build
- `python3 build.py`: all HTML, `sitemap.xml`, `robots.txt`, then the Pagefind search index (`pagefind/`). Spanish pages, card pages and handout HTML are not indexed.
- `python3 make_pdfs.py`: student handouts (`students/*.html` → `downloads/<slug>-student[-es].pdf`). Each must stay 4 pages.
- `python3 tools/make_resource_pdfs.py`: classroom materials PDFs from `resources/*.html`.
- `python3 tools/make_word_files.py`: all Word files (`tools/export_docx_data.py` → `tools/make_docx.js`). Some teacher-note text is duplicated in export_docx_data.py.
- `python3 tools/make_strategy_posters.py`: one-page letter poster per strategy (`downloads/<anchor>-poster.pdf`, thumbs in `assets/img/posters/`), linked from each strategy page and the toolkit hub. Text is shortened from the strategy pages; keep them in step.
- `python3 tools/make_poster.py`, `make_flyer.py`, `make_share_image.py`, `make_strata.py`: poster PDFs, flyer, social share image, rock-column photo crops.
- `python3 tools/make_video.py`: the narrated explainer video (not yet on the site; narration audio in `tools/video-narration.m4a`, untracked).
- Check pages with Playwright screenshots; render Word files with LibreOffice to count pages.

## Where things live
- `build.py`: page template (`page(path, title, body, section, description, lang)`), nav, home page, case finder (`FINDER`), rock column (`STRATA`), header "Español" link.
- `pages.py`: case page template and `TIMES`/`CONV`, In the classroom, Indigenous knowledge. Cases: `case_*.py` (one per case; older cases live in pages.py).
- `case_reasoning.py` (`REASONING`, strategies per case), `case_resources.py` (videos), `strong_answers.py` (`STRONG`, "What a strong answer includes").
- `hs_pages.py` (`STRATEGIES`, toolkit hub), `toolkit_pages.py` (strategy pages; `EXTRA`, `LOOKS`, `TITLES`).
- `cards.py` (evidence cards, templates, EN/ES), `students.py` / `students_es.py` (handouts), `classroom_resources.py` (materials, `RUBRIC`, `BY_RUBRIC`, `TICKETS`), `classroom_es.py` (Spanish sheets, `HYP`, `ES_Q`, `ES_N`), `es_page.py` (/es/ landing page).
- Grades K–5: `elementary.py` (classroom.html hub, elementary/ pages, sheet and poster pages, `es_section()` for /es/) and `elementary_content.py` (all text: `ACTIVITIES` with EN/ES sheet blocks, `KIDS` kid-language toolkit, `NGSS`, `IMG`). The 6–12 classroom page is `classroom-6-12.html` (pages.py `classroom`). Sheet PDFs come from tools/make_resource_pdfs.py, Word from export_docx_data.py; each main sheet must stay one page (cards on page 2). `tools/make_tracks.py` draws the footprint panels.
- `phenomena.py` (phenomena.html): `FIELDS` (subject headings), `PHENOMENA` (short entries shown in pop-ups), `CASES` (cards linking to case pages). Its drawings are generated into `assets/img/phenomena/`; swap in a photo by changing an entry's `img`, `alt` and `credit`. When adding a case, add it to `CASES` too.
- `books.py`: Books page (books.html) and the home page book band (`home_band()`), both from `MODULES`. Titles and launch questions are the book's own; photos and credits are from the book's artwork log. Add a purchase link when the book is on sale (the publishing agreement requires one). Never post a complete module or chapter.
- `about.py`, `reading.py`, `method_page.py`, `extra_pages.py` (PD, Start here, units, research).
- `assets/style.css` (all styles incl. print). Images: `assets/img/`, remote copies in `assets/img/remote/` via `sources.txt` + `manifest.json`; `local_images.py` rewrites URLs at build.

## Images
Claude's workspace can't download from Wikimedia etc. Add the URL to the page source and `assets/img/remote/sources.txt`, then run the "Copy images into the site" Action: `gh api -X POST repos/rongray76/teaching-historical-sciences/actions/workflows/copy-images.yml/dispatches -f ref=main` (it commits; pull afterward). Check Commons licenses with the "Look up Commons images" Action (`commons-lookup.yml`, `-f 'inputs[queries]=...'`, read the log via `gh api .../actions/runs/<id>/logs`).

## Adding a case
Entries in: `TIMES`, `CONV` and the import in pages.py `build()`; `CARDS`; `REASONING`; `STRONG`; `STUDENT` and `ES` (handouts); `TITLES` in toolkit_pages.py; `STRATA` and `FINDER` in build.py; `CROPS` in tools/make_strata.py; `LAYERS` in make_flyer.py and make_share_image.py; `CASE_NAMES` and maybe `UNITS` in extra_pages.py; `PROMPTS` (classroom_resources.py) and `HYP` (classroom_es.py, same age order); `.theme-<slug>` and `.layer.<layer>` CSS plus a home column height (rebalance so the column matches the intro). Update number words ("Nine case studies", "Nueve casos"). Then rerun the PDF and Word tools.
