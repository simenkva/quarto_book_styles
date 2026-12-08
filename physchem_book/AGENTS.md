# Agent guide: physchem_book style

This folder is a Quarto book template: the layout, fonts and colors of *Lecture Notes in Physical Chemistry II*, with sample content. `README.md` maps each file to the part of the look it sets; this guide covers what is not obvious from the files, and the rules that keep the style consistent.

## Build and check

- Quarto 1.9 or newer. `quarto render` builds HTML, PDF and EPUB into `_book/`; `quarto preview` serves a live preview. `quarto render --to pdf` builds only the PDF; add `-M keep-tex:true` to keep the `.tex` in the book folder for inspection, and delete it afterwards.
- The PDF needs a TeX distribution with LuaLaTeX (TeX Live or TinyTeX).
- A change is done when `quarto render` prints no warnings (`WARN`, `(W)`) and you have looked at the result. CSS and color changes need a look at both the light and the dark theme.
- Python chunks run in the conda Python that `quarto check jupyter` reports, with matplotlib, NumPy and PyYAML.
- `execute: freeze: auto`: a project-wide `quarto render` reuses stored outputs in `_freeze/` unless the chapter's source changed. Editing `_brand.yml` or `brand_colors.py` does not count. Run `quarto render <chapter>.qmd` to re-execute that chapter.

## Colors

`_brand.yml` holds every color. Never write a hex literal where a palette name works.

- `color.palette` has the scheme's named colors (`apple`, `thunder`, …) and numbered aliases `color-1` … `color-9` that point to them. Use the numbered names everywhere, so a color can be swapped by repointing one alias.
- `color.background` and `color.foreground` take separate `light` and `dark` values: page and text colors of the two themes.
- How to refer to a palette color:

  | Where | How |
  |---|---|
  | `_quarto.yml`, callout colors | `color: color-1` (resolved by the vendored extension, see below) |
  | CSS, HTML only | `var(--brand-color-1)`; these variables do not exist in the EPUB |
  | LaTeX (`pdf-header.tex`, raw LaTeX) | `brand-color-1`, `brand-foreground`, `brand-background`, defined by `pdf-styles.lua` |
  | Pages, including inside `style` attributes | `{{< brand color color-1 >}}`; write `{{{< brand color color-1 >}}}` to show the shortcode literally |
  | Python figures | `brand_colors(mode)["color-1"]` from `brand_colors.py` |

- When you add, remove or renumber palette colors, update the palette table and the callout table in `index.qmd`.

## Dark theme

The HTML edition has a light theme (Flatly) and a dark theme (Darkly plus `dark.scss`). Quarto's behavior here is easy to get wrong:

- **Quarto never sets `data-bs-theme="dark"`.** It toggles the body classes `quarto-light` and `quarto-dark` and swaps stylesheets. Write dark-only CSS with `.quarto-dark …` (or put it in `dark.scss`, which only the dark theme loads). Selectors on `[data-bs-theme="dark"]` never match; the ones in `styles.css` are harmless leftovers.
- **Bootstrap's own dark-mode colors are never applied**, for the same reason. The `scss:rules` section of `dark.scss` recomputes the subtle backgrounds, borders, emphasis text, secondary and tertiary backgrounds, Quarto's callout headers and `kbd`, mixing toward the page background (`$body-bg`) instead of black. A new tinted element in the dark theme should follow the same recipe, e.g. `mix($body-bg, $color, 80%)`, not `shade-color` or `darken`.
- **Darkly overrides `color.background.dark` and `color.foreground.dark`.** In the assembled SCSS, the `scss:defaults` of theme files (`dark.scss`, then Darkly) come before the `_brand.yml` colors, and the first `!default` wins. So `dark.scss` repeats the two dark values as hex literals. These are the only sanctioned color literals: change them together with `_brand.yml`.
- In `scss:defaults` of a theme file, brand variables (`$brand-thunder`, `$background`) are undefined and the build fails. In `scss:rules`, all variables are available.
- SVG images are inverted in the dark theme. Mark other images, SVGs or canvases that need inverting with a parent `.dark-invert`. Python figures must stay PNG (see below).

## EPUB

The EPUB has no Bootstrap, no brand CSS variables and no MathJax. `epub_styles.css` is its whole stylesheet.

- Anything visible that you add to `styles.css` probably needs an EPUB counterpart in `epub_styles.css`.
- A new font weight must go in four places: `_brand.yml`, the `@font-face` rules in `epub_styles.css`, `epub-fonts` in `_quarto.yml`, and an `.otf`/`.ttf` copy in `fonts/` for the PDF (see PDF below).
- Dark mode in the EPUB follows the reader's `prefers-color-scheme`, as far as the reading app passes it on.
- Math is rendered as MathML in the bundled STIX Two Math.

## PDF

The PDF is built with LuaLaTeX and KOMA-Script (`scrreprt`), A4, 11 pt. Text, headings and math use the same typefaces as HTML.

- LaTeX cannot read `.woff2`. `fonts/` has lossless OpenType copies (`.otf` for STIX, `.ttf` for Roboto Condensed), loaded by file name in the `pdf` format of `_quarto.yml` and in `pdf-header.tex`. To make a copy: `fontTools.ttLib.TTFont(path)`, set `font.flavor = None`, save. Only the `.woff2` files and licenses are copied to the website (`project.resources`).
- Inline `style` attributes do nothing in LaTeX. `pdf-styles.lua` (at `post-render`, after shortcodes are resolved) translates the ones the book uses: font specimens, `.swatch` spans and `.exercise-recommended` spans. A new kind of inline styling needs a case there.
- Recommended exercises: at `post-render`, exercises are raw LaTeX and their classes are gone. So `recommended-exercises.lua` also runs at `pre-ast`, where it puts `\recommendedexercisetrue` before the exercise. `pdf-header.tex` redefines amsthm's `\thmhead` to print the badge after the number. (amsthm resets `\thmnumber` for every theorem, so patching that does not work.)
- Custom callouts: Quarto's LaTeX callouts take color and icon from its internal table `callout_attrs`, and give unknown types gray and an info icon. The extension registers each custom type there, reaching the module through `package.loaded["modules/callouts"]` (filters cannot see `_quarto`). The icon is a LaTeX command that places the PNG; a callout can set `pdf: icon:` to use another image. If a Quarto update moves that module, PDF callouts turn gray but the build still works.
- Figures drawn for both themes appear in their light version. Matplotlib figures should set `"pdf.fonttype": 42` so their fonts embed as TrueType, not Type 3.
- Margin notes put the PDF in a narrow-text layout with a wide margin, which Quarto sets up automatically.
- Check the result: `pdffonts _book/*.pdf` lists embedded fonts (expect STIX Two Text and Math, Roboto Condensed, and no Type 3). `pdftoppm -r 70 -png` renders pages to images.

## Python figures

Every figure made in Python is drawn twice, once per theme. The callout "Coding a figure for both themes" in `chapter.qmd` has a template. The rules:

- Take every color from `c = brand_colors(mode)`: `c["color-N"]` for data, `c["foreground"]` for text and axes, `c["background"]` for the figure. Matplotlib's defaults assume a white page.
- Draw `"light"` first and `"dark"` second in the same chunk, and mark the chunk `#| renderings: [light, dark]`.
- Put the label and caption on a `::: {#fig-…}` div around the chunk. With `#| label: fig-…` on the chunk, Quarto turns the two drawings into subfigures and the light/dark switch fails.
- Keep PNG output; the dark theme would invert SVG.
- `brand_colors.py` reads `_brand.yml` next to itself. Do not switch it to `QUARTO_EXECUTE_INFO`: Quarto reuses the Jupyter kernel across renders, so that file can be stale or deleted.
- Chunks import the helper from the working directory, which is the chapter's folder. A chapter in a subfolder needs the book folder on `sys.path`.
- Use STIX fonts in figures (`font.family: STIXGeneral`, `mathtext.fontset: stix`) to match the book.

## Callouts and exercises

- Custom callouts (`:::fact`, `:::visualization`, `:::learning-goals`, `:::preparations`) are defined under `custom-callout` in `_quarto.yml`: title, palette color, PNG icon for HTML, EPUB and PDF. A new callout needs an entry there and an icon in `icons/`. Keep the SVG source next to the PNG.
- `_extensions/simenkva/custom-callout/` is vendored with two local changes in `customcallout.lua`: `resolveColor` turns palette names into colors, and `generatePdfStyles` registers custom callouts with Quarto's LaTeX callouts (colors and icons). Updating the extension from upstream drops these changes unless upstream has them.
- Exercises use `:::{#exr-name}`. Add `.recommended` to get the badge, which `recommended-exercises.lua` adds in HTML and PDF (see PDF above); the EPUB has no badge.

## Math and figures in HTML

- MathJax 4 is loaded from jsDelivr with the STIX Two font (`mathjax-config.html`). It is the only resource not bundled with the book.
- `lightbox-math.html` puts the typeset caption into the lightbox, because Quarto passes captions to it as plain text.
- Figures are limited to the text column width (`img.figure-img` in `styles.css`).
- `math_spacing.css` targets MathML display math, which no edition currently uses (HTML uses MathJax CHTML; the EPUB does not load this file).

## Verifying visual changes

- Compiled CSS: `_book/site_libs/bootstrap/bootstrap-*.min.css` (light) and `bootstrap-dark-*.min.css` (dark). Grep these for `--bs-…` or `--brand-…` values to check what a theme actually got.
- To see the assembled SCSS with its layer order: `QUARTO_SAVE_SCSS=/some/dir/out quarto render index.qmd --to html` (the folder must exist).
- Headless screenshots of the dark theme: Quarto's script resets the body class on load, so neither forcing the class nor swapping the stylesheet is enough. Copy the page, add `<script>addEventListener("load", () => { if (!document.body.classList.contains("quarto-dark")) quartoToggleColorScheme(); });</script>` before `</body>`, screenshot the copy, then delete it.
- EPUB: unzip `_book/*.epub` and check `EPUB/text/*.xhtml` and the stylesheets.

## Documentation to keep in sync

- `index.qmd` is the style overview the book opens with: font specimens, palette, callouts, layout. Update it when the style changes.
- `README.md` lists every file and its role. Add new files there.
