# physchem_book style

The layout, fonts and colors of *Lecture Notes in Physical Chemistry II*. The content is only a sample showing each element.

Render with Quarto 1.9 or newer:

```sh
quarto preview      # live preview
quarto render       # HTML and EPUB in _book/
```

## What sets the look

| File | Role |
|---|---|
| `_quarto.yml` | Book layout, Flatly (light) / Darkly (dark) themes, MathJax 4, EPUB settings, callout colors and icons |
| `_brand.yml` | Fonts: STIX Two Text body (1rem, line height 1.6), Roboto Condensed headings (weight 500) |
| `fonts/` | Local `.woff2` files and their licenses (both SIL Open Font License 1.1) |
| `styles.css` | MathML font, margin-note stacking, SVG inversion in dark mode (`.dark-invert` for other visuals), figure max width, `.block-center`, recommended-exercise badge |
| `math_spacing.css` | Spacing around display math |
| `mathjax-config.html` | MathJax STIX 2 output font |
| `lightbox-math.html` | Keeps typeset math in lightbox figure captions |
| `epub_styles.css` | EPUB font faces and dark-mode SVG inversion |
| `recommended-exercises.lua` | Adds a "Recommended" badge to `:::{#exr-… .recommended}` exercises |
| `_extensions/simenkva/custom-callout/` | Vendored [custom-callout](https://github.com/simenkva/custom-callout) extension |
| `icons/` | Callout icons (PNG used, SVG sources kept) |

## Callouts

| Callout | Color |
|---|---|
| `:::fact` | `#3EAF3E` |
| `:::visualization` | `#E0479E` |
| `:::learning-goals` | `#8B81FF` |
| `:::preparations` | `#8B81FF` |

The HTML edition loads MathJax from jsDelivr; everything else is local.
