"""Pass _brand.yml colors to the places that cannot read it themselves.

Quarto runs this script before every render (project.pre-render in
_quarto.yml). It writes:

    _brand-light.scss   theme defaults for Flatly (light theme)
    _brand-dark.scss    theme defaults for Darkly (dark theme)
    _brand-epub.css     link, heading, section number and badge colors for
                        the EPUB

Why: Flatly and Darkly set their own page, text, link and heading colors, and Quarto
reads those before the colors of _brand.yml, so the theme's values win. A
theme file listed after the Bootswatch theme wins over it, but cannot refer to
brand variables, which are not defined yet at that point. So the values are
written out here. The generated files are not under version control; edit
_brand.yml, not them.
"""

from pathlib import Path

from brand_colors import brand_colors

HERE = Path(__file__).parent
HEADER = "Generated from _brand.yml by make_brand_styles.py. Do not edit."


def theme_scss(mode):
    c = brand_colors(mode)
    return "\n".join([
        "/*-- scss:defaults --*/",
        "",
        f"// {HEADER}",
        f"$body-bg: {c['background']};",
        f"$body-color: {c['foreground']};",
        f"$link-color: {c['link']};",
        f"$headings-color: {c['headings']};",
        *([
            # Bootstrap darkens links on hover by mixing in black; on the
            # dark page, lighten them toward the text color instead.
            "$link-hover-color: mix($body-color, $link-color, 25%);",
        ] if mode == "dark" else []),
        "",
    ])


def mix(color, other, weight):
    """Sass mix(): weight is the share of color, from 0 to 1."""
    a = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(
        f"{round(x * weight + y * (1 - weight)):02x}" for x, y in zip(a, b)
    )


HEADINGS = "h1, h2, h3, h4, h5, h6"
NUMBERS = ", ".join(
    f"{h} {n}" for h in HEADINGS.split(", ")
    for n in (".header-section-number", ".chapter-number")
)


def epub_colors(mode):
    """Link and heading colors of one mode. A color equal to the text color
    is left out, so that it follows the reading app's text color."""
    c = brand_colors(mode)
    rules = [f"a,\na:visited {{\n  color: {c['link']};\n}}"]
    if c["headings"] != c["foreground"]:
        rules.append(f"{HEADINGS} {{\n  color: {c['headings']};\n}}")
    return rules


def epub_css():
    c = brand_colors("light")
    badge = c.get("recommended-badge", c["foreground"])
    dark = "\n".join(
        "  " + line for rule in epub_colors("dark") for line in rule.split("\n")
    )
    return "\n".join([
        f"/* {HEADER} */",
        "",
        "/* Light values, and dark values when the reading app asks for dark. */",
        *(rule + "\n" for rule in epub_colors("light")),
        "@media (prefers-color-scheme: dark) {",
        dark,
        "}",
        "",
        *([
            f"{NUMBERS} {{",
            f"  color: {c['section-number']};",
            "}",
            "",
        ] if "section-number" in c else []),
        "/* As in theme-rules.scss, for the light theme. */",
        ".exercise-recommended {",
        "  display: inline-block;",
        "  padding: 0.15em 0.5em;",
        "  border: 1px solid currentColor;",
        "  border-radius: 0.45em;",
        f"  background-color: {mix(badge, c['background'], 0.5)};",
        f"  color: {mix(badge, c['foreground'], 0.3)};",
        "  font-size: 0.75em;",
        "  font-weight: 600;",
        "}",
        "",
    ])


def write(name, text):
    path = HERE / name
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


if __name__ == "__main__":
    write("_brand-light.scss", theme_scss("light"))
    write("_brand-dark.scss", theme_scss("dark"))
    write("_brand-epub.css", epub_css())
