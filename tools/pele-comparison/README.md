# Pele against mermaid.js on the Portal's real diagrams (comparison only)

Nothing here is used by the Portal. It renders 33 real Mermaid sources with both libraries on one page and records, for each, drew or failed, the time, and the size of the SVG.

- `corpus/` : 32 sources exactly as Egeria sent them (`mermaidGraph` and the named graph fields) from the quickstart Portal, plus one the Portal builds itself (governance-metrics). `index.json` records endpoint, field, element and type. Coco is a published demo; nothing in it looks like a credential or a personal email.
- `vendor/mermaid-11.17.2.min.js` is the Portal's own `portal-vendor/mermaid@11` file; `vendor/pele-1.13.0.min.js` is Pele 1.13.0 (MIT), the published `dist/pele.global.js`. They are kept here only for the comparison, not under `portal-vendor`.
- `compare.html` : mermaid.js is called as the Portal calls it (`securityLevel: 'strict'`, the Portal's shape-label escaping); Pele gets the source unchanged. A source either library cannot draw is tried again with its size limits raised.

Run: `cd tools/pele-comparison && python3 serve.py`, then open `http://127.0.0.1:8931/compare.html`; with `?save=1` the page writes `results.json` here (the committed one is one cold run). `?draw=0` times without inserting the SVG, `?only=<kind>` filters. `window.__results` holds the rows. Timings are from one run in one browser.
