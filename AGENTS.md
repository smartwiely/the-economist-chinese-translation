# Repository instructions

## Economist translation publishing

- Before publishing a new issue, save its actual issue cover as `covers/YYYY-MM-DD.jpg` in this repository. Extract it from that issue's local EPUB/PDF/source package; do not use a generic or unrelated image.
- Add the cover to the issue card in `index.html` and keep the image path as `./covers/YYYY-MM-DD.jpg`.
- Run `python3 scripts/check_covers.py` before committing. Resolve every missing, invalid, unreferenced, or orphaned cover it reports.
- Commit and push the issue HTML, cover, and homepage update together. Verify the live issue page and cover URL return HTTP 200 after deployment.
