# Layla — identity, character and video package

A brand package for an Arabic children's character, built end to end: logo lockups, a character with
four poses (SVG plus PNG), an identity board, a six-scene video master, Arabic captions and the
timing sheet used to cut the film.

## What is here
- `identity/` — logo lockups (light/dark, SVG and PNG), the identity board, and the character
  `Yasmin` in four poses as editable SVG with matching PNG renders.
- `video/` — six scene stills (`layla-scene-01..06.png`).
- `layla-captions.md` — the Arabic caption set.
- `layla-video-timing.md` — scene timings.
- `brand-layla-mohamed-hesham.pdf` — the brand book.
- Python scripts (`*.py`) that generate the artwork and the PDF.

## Rebuild
The generators are plain Python 3 with Pillow; the SVGs keep live Arabic text and need the bundled font
installed to render as designed. The PDF is image-based so Arabic always displays correctly, and is not
text-editable.
