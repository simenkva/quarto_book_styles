"""Colors from _brand.yml, for figures made in Python chunks.

    from brand_colors import brand_colors

    c = brand_colors("dark")
    c["color-1"]          # "#3eaf3e"
    c["background"]       # page color of the dark theme
    c["foreground"]       # text color of the dark theme
    c["link"]             # link color (typography.link.color)
    c["headings"]         # heading color (typography.headings.color)
    c["section-number"]   # numbers in headings: headings mixed with the page
                          # color (defaults.bootstrap.defaults.section-number-mix)

make_brand_styles.py uses the same function to pass the colors to the HTML
themes, the EPUB and the PDF, so this is the one place they are computed.

The colors are read from _brand.yml in the folder of this file, the same
source Quarto builds the stylesheets from. (Quarto also passes the brand to
the kernel through QUARTO_EXECUTE_INFO, but it reuses a running kernel across
renders, so that file can be stale or already deleted.)
"""

from pathlib import Path

import yaml

BRAND_FILE = Path(__file__).parent / "_brand.yml"


def mix(color, other, weight):
    """Mix two hex colors like Sass mix(): weight is the share of color, 0 to 1."""
    a = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(other[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(
        f"{round(x * weight + y * (1 - weight)):02x}" for x, y in zip(a, b)
    )


def brand_colors(mode="light"):
    """Return the palette and theme colors of a mode as hex strings.

    mode is "light" or "dark".

    Palette names that point to other names (color-1: apple) are resolved, and
    colors given per mode (background: {light: ..., dark: ...}) are taken for
    the requested mode. A typography color given once is for the light theme;
    in the dark theme, the light text and page colors flip to the dark ones.
    """
    with open(BRAND_FILE) as f:
        brand = yaml.safe_load(f)
    color = brand.get("color", {})
    palette = color.get("palette", {})

    def resolve(name):
        seen = set()
        while name in palette and name not in seen:
            seen.add(name)
            name = palette[name]
        return name

    def theme_color(value, for_mode):
        if isinstance(value, dict):
            value = value.get(for_mode)
        return resolve(value) if value else None

    colors = {name: resolve(name) for name in palette}
    for key, value in color.items():
        if key != "palette" and theme_color(value, mode):
            colors[key] = theme_color(value, mode)

    # The dark color for each light text or page color.
    flip = {}
    if mode == "dark":
        for key in ("foreground", "background"):
            light = theme_color(color.get(key), "light")
            if light and key in colors:
                flip[light] = colors[key]

    typography = brand.get("typography") or {}
    for element in ("link", "headings"):
        settings = typography.get(element) or {}
        value = settings.get("color") if isinstance(settings, dict) else None
        if isinstance(value, dict):
            value = theme_color(value, mode)
        elif value:
            value = resolve(value)
            value = flip.get(value, value)
        if value:
            colors[element] = value
    colors.setdefault("headings", colors.get("foreground"))

    bootstrap = (brand.get("defaults") or {}).get("bootstrap") or {}
    share = (bootstrap.get("defaults") or {}).get("section-number-mix")
    if share is not None and colors.get("headings") and colors.get("background"):
        share = float(str(share).rstrip("%")) / 100
        colors["section-number"] = mix(colors["background"], colors["headings"], share)
    return colors
