# Postprint

Open research at the intersection of finance, security, machine learning, mathematics, quantum technology, and space systems.

**Site:** https://svyable.github.io/postprint/ (once GitHub Pages is enabled).

## Hosting

Settings → Pages → Deploy from a branch → main → /docs → Save. No custom workflows, npm, backend, or build step. GitHub manages static Pages publication. The existing repository license is preserved. MathJax is a pinned optional browser dependency for TeX rendering; prose and navigation remain usable without it.

## Layout

- docs/index.html — searchable static catalog
- docs/catalog.json — machine-readable metadata
- docs/agenda/ — proposed research questions
- docs/standards/ — editorial and reproducibility protocol
- docs/papers/<slug>/ — HTML, LaTeX, BibTeX, optional Lean/data/code/PDF
- docs/templates/ — starter paper
- docs/assets/ — shared CSS and small search script

## Publish a record

Copy the template into docs/papers/<slug>/index.html and adjust relative paths. Use a unique PP identifier, factual authorship, dates, version, explicit review and proof status. Add paper.tex and citation.bib; include formal source only when appropriate. Update both the index (including counts) and catalog.json, validate local links, and commit. Do not label a proof verified without running it, or present proposed research as findings. Use Git tags or immutable version directories for prior releases.

Preview: `python3 -m http.server 8000 --directory docs`. Optional local LaTeX and Lean checks do not participate in deployment.

PP-0001 is an editorial demonstration. PP-0002 gives an exact reserve formula for a bounded-delay settlement model, with a prose proof, executable solver, exhaustive oracle and interactive stress demo. The six agenda records remain research proposals; A-001 links to partial progress. No novelty or formal verification claim is made.
