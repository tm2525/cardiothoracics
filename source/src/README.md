# Cardiothoracics: one app from four build kits
The site joins the ST4 notes, the cardiac suite (critical care, pacing), Angio and Hilum (3D), with one bar, one search, topic pages and links between them.

## Rebuild
1. Unpack the four build kits so that `kits/st4-build-kit`, `kits/angio-build-kit` and `kits/cardiac-suite-build-kit` exist, and run each kit's own `make.py` (needs `pip install markdown pillow playwright`).
2. Get the Hilum app with its 3D models: `git clone https://github.com/tm2525/hilum` (the Hilum kit has no models). Read only, never push.
3. `python3 src/build.py kits <hilum folder> out` (about 12 seconds). It stops if any topic link is dead.

## Two apps
The build writes `out` (main app) and `out-cards` (the flashcards, their own app since 31 December 2026). Both share `shell.js`; `urls.json` holds each app's address so they can link to each other.

## Files
- `topics.txt`: the 42 topics and their links. Edit this to change what is connected.
- `shell.js`, `shell.css`, `index.html`: the bar, home, topics, cards, search and link panel.
- `link.js`: runs first inside every app; passes links, positions, outside links, downloads and Claude calls to the shell.
- `phone-sizes.json`: the lighter phone models in `hilum/data-phone/`, copied from Hilum's iPhone app `data/` (not in this kit). A missing one falls back to the full model.
- `sw.js`, `manifest.webmanifest`: only for hosting outside Claude.

## Limits
- One Claude app holds 256 MB in one version (files at most 32 MB, 256 files and 64 MB a call). The main app uses about 237 of 256 MiB, so new content needs space: drop names from `phone-sizes.json` or compress `st4/p/figures.json` and `st4/p/_search.json`.
- Saved progress is kept per app address, so progress in the four older apps is not carried over.

## Web version (GitHub Pages) and the edited notes
- `python3 src/build.py kits <hilum clone> web --web` makes a copy whose two apps link to each other by relative address; put `web-cards` inside it as `cards/`. It holds no claude.ai links.
- `st4-changes/` holds the ST4 kit files changed or added on 31 December 2026 (pulmonary valve page, cards, chart, out-of-date lines). Copy them over the ST4 kit and run its `make.py` before building.
- 1 January 2027: guideline update. `st4-changes/` also holds 20 notes files, 14 card files and two corrected drawings. What was checked, how each source was read, and what could not be opened is on the notes' Guideline check page.
- 1 January 2027, later: EACTS 2026 lung volume reduction (read in full, Thoracic 14) and the surgical sections of ACC/AHA 2025 acute coronary syndromes (Cardiac 5), with one new drawing and 11 new cards. Source files are in `st4-changes/`. The papers themselves are not in this repository.
- 1 January 2027: lung ultrasound. New notes page `k30` with its own drawings file (`figs_k30.py`) and 16 cards.
- 1 January 2027, pictures: 14 new drawings (`figs_jan1.py`) for sections that had none, and six 3D tours (`tours-add.js`, `tours-add-sources.json`) that reuse Hilum's own models, so they add no model files. `build.py` appends them to `hilum/scenes.js` and `hilum/data/opd.json`. Its HILUM argument can also be `hilum/` from this repository, so no clone is needed.
- 1 January 2027: arch options in acute type A dissection (hemiarch, AMDS, antegrade stent graft, zone 2 arch, frozen elephant trunk). New section at the end of `c6add.md`, four drawings (`figs_arch.py`), 13 cards and a short table in `k2.md`.
- 1 January 2027: reading echo and CT. Five new notes pages (`k31` TTE, `k32` TOE views, `k33` Doppler, `k34` heart CT, `k35` chest CT), drawings in `figs_img.py`, 69 cards and 33 name-the-label picture cards. The CT slices in `st4-src/ctimg/` are cut from the 3D Slicer sample scans in `hilum/data` by `ctimg/imgs.py`; their licence sits beside them and must stay with them.
- 1 January 2027: Papers tab. `papers.js` asks PubMed for new papers in the reader's browser each time the tab opens, so it needs no key, server or rebuild. Journals, subjects and boosts are at the top of that file and come from the Lit Radar kit. `papers.json` is a saved list of titles for when PubMed can't be reached (no signal, or the copy inside Claude, which can't call other sites). Refresh it with `node papers-saved.js <address of the served app> papers.json` before updating that copy. Never save abstracts there.
- 1 January 2027: cardioplegia by operation, and circulatory arrest. New notes page `k36`, two drawings (`figs_k36.py`) and 24 cards, with links from `k4` and `c14`. Each claim links to its source, and the page ends with its own reference list. To add a claim, put the link beside it and the full reference in that list.
- 1 January 2027: cannula maps. New notes page `k37`, 49 drawings from one parametrised heart (`figs_k37.py`: `PARTS` are the devices, `MAPS` has one entry per operation) and 23 cards. `placements/placements_D60.json` also puts each map in its own topic page. A placement heading can now be a level 3 heading.
- 1 January 2027: Lab tab. `lab/` holds modules ported from the owner's own Ostium app (`tm2525/ostium`, read only): moving TOE views, 69 dissections, suturing, root and mitral reconstruction, ECMO and flow simulators, CT viewer with STL export, bronchoscopy, case preparation and a timed viva room. They read the 3D models in `hilum/data`, so `lab/` adds about 9 MB and no model files. `lab/go.js` tells the shell where it is. The list of modules is `LAB` in `shell.js` (plain JSON, `build.py` reads it for the search index); the letter `l:` in `topics.txt` links a topic to a lab page.
- 1 January 2027: notes pages `k38` (danger anatomy, 18 cards) and `k39` (advanced gaps, 23 cards). Ostium's anatomical statements were checked against the papers first; only what the papers support went in. Each page's list says which sources were read in full and which as abstracts.
- 1 January 2027: landmark trials. New notes pages `k41` (coronary and valve, 23 sections), `k42` (infection, rhythm, aorta, blood, support, children, 20 sections) and `k43` (lung, pleura, oesophagus, thymus, 27 sections): question, result, weaknesses and a viva line for each trial, with 82 cards and three forest charts (`figs_trials.py`). `k23` stays the one-line table of every trial. Most papers were read as abstracts only; each page's list says which. To add a trial, copy the layout of a section, link the paper beside each number and add it to the list at the end of the page.
- 1 January 2027: UK syllabus check (ISCP version 2, August 2026). New notes page `k40` links all 527 syllabus lines to the notes that cover them, in our own short wording. `k44` (basic science, 22 cards, one drawing in `figs_k44.py`) and `k45` (bedside skills, 23 cards) fill the gaps the check found. `k40.md` came from a hand-made match, kept in `source/st4-changes/syllabus-map/` (`map.txt` is line number to notes sections, `lab.txt` is the wording). If a linked section is renamed, edit the link in `k40.md`; the notes check reports dead links.
- Private copy inside Claude: one version holds at most 512 files as well as 256 MiB (505 files and 254 MiB on 1 January 2027). Without `--web`, `build.py` therefore joins the lab's modules, data and pictures into a few files. It needs esbuild (`npm i esbuild`, then `ESBUILD=<path to node_modules/.bin/esbuild>`). Chunk names change with each build: remove the old `lab/chunk-*.mjs` when republishing.
- 1 January 2027, Ostium wording check: every statement in `lab/` that came from Ostium was compared with the app's own referenced text or with its source. 30 operation steps and 8 risk or check lines, 24 of the 47 exposure notes, 8 echo views and 8 dissection texts were changed; each dissection now shows its sources beside the text. `lab/evidence.json` says for each exposure what the source says and whether the full text, a passage or only the abstract was read. No consultant check.
