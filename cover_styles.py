"""Selectable cover styles shared by settings, conversion, and the desktop UI."""

DEFAULT_COVER_STYLE = "orbital"
COVER_STYLES = {
    "circle": "Circle",
    "orbital": "Orbital",
    "botanical": "Botanical",
}


def normalize_cover_style(style: object) -> str:
    if isinstance(style, str) and style in COVER_STYLES:
        return style
    return DEFAULT_COVER_STYLE
