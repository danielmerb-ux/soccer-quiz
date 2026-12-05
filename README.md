# Soccer Spacing Quiz

A picture quiz that teaches young soccer players (about age 8, U8–U10) how to spread out, find open space and play their position. 100 questions across 7 topics; each round picks 10 at random from the topics you choose.

**Play it:** https://danielmerb-ux.github.io/soccer-quiz/

## Install it like an app

- **iPhone / iPad (Safari):** open the link, tap **Share**, then **Add to Home Screen**.
- **Android (Chrome):** open the link and tap **Install app** on the start screen, or use the browser menu → **Install app** / **Add to Home screen**.
- **Computer (Chrome / Edge):** click the install icon in the address bar.

Once it has been opened, it works offline, which is handy at the field.

## Files

| File | What it does |
|---|---|
| `index.html` | The whole quiz: questions, drawings and game logic |
| `manifest.webmanifest` | App name, colors and icons so it can be installed |
| `sw.js` | Service worker that caches everything for offline use |
| `icons/` | App icons (`tools/make_icons.py` regenerates them) |

## Adding or editing questions

All questions live in the `#quiz-data` JSON block inside `index.html`, and the authoring guide at the top of that file explains the field coordinates, player types, topics and writing style. In short:

1. Add a question object to `#quiz-data` (unique `id`, a `topic` from `meta.topics`, `prompt`, `fields`, `options`, `answer`, `explain`).
2. Bump `version` and add a `changelog` line in `#quiz-meta`.
3. Bump `CACHE_VERSION` in `sw.js` so installed copies update.
4. Commit and push to `main`; GitHub Pages republishes automatically within a minute or two.
