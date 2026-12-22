# SVG animation conventions

CSS lives in `tools/template.html` (pages) and `tools/index.py` (index). SVGs only add classes. No scripts.

- `.a-draw`: traces a line once on page load. Put it on `<polyline>`, `<path>`, `<line>` and add `pathLength="1"` to the same element. Needs `stroke`, not `fill`.
- `.a-fade`: fades in once on page load. Works on any element, including `<text>`.
- `--d` (inline style, e.g. `style="--d:.5s"`): start delay for `.a-draw` and `.a-fade`. Order: lines first, labels last. Keep the whole sequence under about 2.5s.
- `--t`: optional duration. Defaults are 1.4s (draw) and .8s (fade). If an element already has a `style`, merge: `style="--d:.9s;stroke:var(--accent)"`.
- `.a-pulse`: opacity breathes slowly. Index cards only, on one accent element per graphic.
- `.a-drift`: moves 3px up and down, slowly. Index cards only, for stars or points. Works on any shape.
- Pages animate only inside `.hero-art`. The index never runs draw or fade: its cards show the finished graphic and use pulse/drift.
- Reduced motion and print show the final state. Browsers without animation support do too.
- Don't add classes to text in the body, only the top graphic. Don't put an id on animated elements (the index prefixes ids per card).
- Pilot: `deep-dives/phy-1.svg`. After editing an SVG, rebuild its page and `python tools/index.py`.
