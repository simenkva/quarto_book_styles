# physchem_book style

The layout, fonts and colors of *Lecture Notes in Physical Chemistry II*. The content is only a sample showing each element.

Render with Quarto 1.9 or newer:

```sh
quarto preview      # live preview
quarto render       # HTML, PDF and EPUB in _book/
```

AI coding agents: read `AGENTS.md` (Claude Code loads it through `CLAUDE.md`).

## What sets the look

| File | Role |
|---|---|
| `_quarto.yml` | Book layout, Flatly (light) / Darkly (dark) themes, MathJax 4, PDF and EPUB settings, callout colors and icons |
| `_brand.yml` | Color palette (the book's named colors, the numbered `color-1` … `color-9` that point to them, and `recommended-badge`); Bootstrap theme colors `primary`, `success`, `info`, `warning`, which also color the built-in callouts; page and text colors (thunder on white in light mode, white on thunder in dark mode); fonts: STIX Two Text body (1rem, line height 1.6), Roboto Condensed headings (weight 500); link and heading colors; `section-number-mix`, the share of page color in the heading numbers |
| `make_brand_styles.py` | Run before each render: writes the colors from `brand_colors.py` into `_brand-light.scss`, `_brand-dark.scss`, `_brand-epub.css` and `_brand-pdf.tex` (generated, not in git), because Flatly and Darkly would otherwise override them, and the EPUB and PDF get no brand colors from Quarto |
| `dark.scss` | Computes dark-mode tints (callout headers, borders, subtle backgrounds) by mixing toward the page background instead of black |
| `theme-rules.scss` | Rules for both HTML themes: section numbers in headings, and the Recommended badge colors, mixed from `recommended-badge` and each theme's page and text colors |
| `brand_colors.py` | Reads the colors of `_brand.yml` per mode, flips single-valued heading and link colors for the dark theme and mixes the heading-number color: for Python figures and for `make_brand_styles.py` |
| `fonts/` | Local fonts and their licenses (both SIL Open Font License 1.1): `.woff2` for HTML and EPUB, `.otf`/`.ttf` copies for the PDF |
| `pdf-header.tex` | PDF preamble: heading font and colors, section-number color, code wrapping, Recommended badge, color swatches |
| `pdf-styles.lua` | PDF counterparts of HTML-only styling: badge spans, swatches, font specimens |
| `styles.css` | MathML font, margin-note stacking, SVG inversion in dark mode (`.dark-invert` for other visuals), figure max width, `.block-center`, `.swatch`, recommended-exercise badge layout |
| `math_spacing.css` | Spacing around display math |
| `mathjax-config.html` | MathJax STIX 2 output font |
| `lightbox-math.html` | Keeps typeset math in lightbox figure captions |
| `epub_styles.css` | EPUB font faces, dark-mode SVG inversion, light or dark version of figures drawn for both themes |
| `recommended-exercises.lua` | Adds a "Recommended" badge to `:::{#exr-… .recommended}` exercises (HTML and PDF) |
| `_extensions/simenkva/custom-callout/` | Vendored [custom-callout](https://github.com/simenkva/custom-callout) extension, changed locally so that a callout `color` can be a palette name from `_brand.yml`, and so that custom callouts get their colors and icons in the PDF |
| `icons/` | Callout icons (PNG used, SVG sources kept) |

## Callouts

| Callout | Color |
|---|---|
| `:::fact` | `color-1` (apple, `#3eaf3e`) |
| `:::visualization` | `color-2` (cerise, `#e0479e`) |
| `:::learning-goals` | `color-3` (dark-melrose, `#8b81ff`) |
| `:::preparations` | `color-3` (dark-melrose, `#8b81ff`) |

Use the numbered color names everywhere: `color: color-1` in `_quarto.yml`, `var(--brand-color-1)` in CSS (HTML only) and `{{< brand color color-1 >}}` in pages.

The HTML edition loads MathJax from jsDelivr; everything else is local.
