"""Colors from _brand.yml, for figures made in Python chunks.

    from brand_colors import brand_colors

    c = brand_colors("dark")
    c["color-1"]      # "#3eaf3e"
    c["background"]   # page color of the dark theme
    c["foreground"]   # text color of the dark theme
    c["link"]         # link color (typography.link.color)

The colors are read from _brand.yml in the folder of this file, the same
source Quarto builds the stylesheets from. (Quarto also passes the brand to
the kernel through QUARTO_EXECUTE_INFO, but it reuses a running kernel across
renders, so that file can be stale or already deleted.)
"""

from pathlib import Path

import yaml

BRAND_FILE = Path(__file__).parent / "_brand.yml"


def brand_colors(mode="light"):
    """Return the palette and theme colors of a mode as hex strings.

    mode is "light" or "dark".

    Palette names that point to other names (color-1: apple) are resolved, and
    theme colors given per mode (background: {light: ..., dark: ...}) are
    taken for the requested mode.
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

    colors = {name: resolve(name) for name in palette}
    for key, value in color.items():
        if key == "palette":
            continue
        if isinstance(value, dict):
            value = value.get(mode)
        if value:
            colors[key] = resolve(value)

    link = (brand.get("typography") or {}).get("link") or {}
    link_color = link.get("color") if isinstance(link, dict) else None
    if isinstance(link_color, dict):
        link_color = link_color.get(mode)
    if link_color:
        colors["link"] = resolve(link_color)
    return colors
