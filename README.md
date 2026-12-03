# josephruelas.com

Plain static site for GitHub Pages. No framework, no external requests.

- **Edit text:** change the content at the top of `tools/build.py`, then rebuild.
- **Rebuild:** `SITE_EMAIL=<address to show> python3 tools/build.py`
- **Preview:** `python3 -m http.server` and open http://localhost:8000
- **Styles / behavior:** `assets/style.css`, `assets/main.js`
- **Photos:** `assets/photos/<album>-<nn>-{640,1600}.webp`, listed in `tools/photos.json` (`col` is the left/right column)

The `.html` files are generated; don't edit them by hand.
