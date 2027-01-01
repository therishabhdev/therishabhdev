
from xml.sax.saxutils import escape


# =========================================
# 1. Dashboard Color Configuration
# =========================================

NAVY = "#10172D"

CARD_DARK = "#17213A"
CARD_LIGHT = "#1C2945"

WHITE = "#FFFFFF"
SECONDARY = "#C4CEE2"

BORDER = "#34415F"


# =========================================
# 2. Programming Language Configuration
# =========================================

LANGUAGE_CONFIG = {

    "HTML": {
        "logo": "html5/html5-original.svg",
        "color": "#E34F26"
    },

    "CSS": {
        "logo": "css3/css3-original.svg",
        "color": "#1572B6"
    },

    "JavaScript": {
        "logo": "javascript/javascript-original.svg",
        "color": "#F7DF1E"
    },

    "TypeScript": {
        "logo": "typescript/typescript-original.svg",
        "color": "#3178C6"
    },

    "Python": {
        "logo": "python/python-original.svg",
        "color": "#3776AB"
    },

    "Java": {
        "logo": "java/java-original.svg",
        "color": "#ED8B00"
    },

    "PHP": {
        "logo": "php/php-original.svg",
        "color": "#777BB4"
    },

    "C": {
        "logo": "c/c-original.svg",
        "color": "#A8B9CC"
    },

    "C++": {
        "logo": "cplusplus/cplusplus-original.svg",
        "color": "#00599C"
    },

    "C#": {
        "logo": "csharp/csharp-original.svg",
        "color": "#239120"
    },

    "Shell": {
        "logo": "bash/bash-original.svg",
        "color": "#4EAA25"
    },

    "Go": {
        "logo": "go/go-original.svg",
        "color": "#00ADD8"
    },

    "Ruby": {
        "logo": "ruby/ruby-original.svg",
        "color": "#CC342D"
    },

    "Rust": {
        "logo": "rust/rust-original.svg",
        "color": "#CE422B"
    },

    "Kotlin": {
        "logo": "kotlin/kotlin-original.svg",
        "color": "#7F52FF"
    },

    "Swift": {
        "logo": "swift/swift-original.svg",
        "color": "#F05138"
    }
}


# =========================================
# 3. SVG Text Component
# =========================================

def text_element(
    x,
    y,
    value,
    size=16,
    color=WHITE,
    weight="normal"
):

    safe_value = escape(str(value))

    return (
        f'<text x="{x}" y="{y}" '
        f'font-family="Arial, Helvetica, sans-serif" '
        f'font-size="{size}" '
        f'font-weight="{weight}" '
        f'fill="{color}">'
        f'{safe_value}'
        f'</text>'
    )


# =========================================
# 4. SVG Rounded Rectangle Component
# =========================================

def rounded_rect(
    x,
    y,
    width,
    height,
    fill,
    radius=12,
    stroke="none"
):

    return (
        f'<rect x="{x}" y="{y}" '
        f'width="{width}" '
        f'height="{height}" '
        f'rx="{radius}" '
        f'fill="{fill}" '
        f'stroke="{stroke}" />'
    )


# =========================================
# 5. Technology Logo Card
# =========================================

def language_card(x, y, language):

    config = LANGUAGE_CONFIG.get(language)

    if not config:
        return ""

    logo_url = (
        "https://cdn.jsdelivr.net/gh/devicons/"
        "devicon/icons/"
        + config["logo"]
    )

    card_width = 96
    card_height = 64

    parts = []

    # White logo card

    parts.append(
        rounded_rect(
            x,
            y,
            card_width,
            card_height,
            WHITE,
            radius=9
        )
    )

    # Technology logo

    parts.append(
        f'<image href="{logo_url}" '
        f'x="{x + 34}" '
        f'y="{y + 6}" '
        f'width="28" '
        f'height="28" '
        f'preserveAspectRatio="xMidYMid meet" />'
    )

    # Technology name

    label = escape(language)

    parts.append(
        f'<text x="{x + card_width / 2}" '
        f'y="{y + 52}" '
        f'text-anchor="middle" '
        f'font-family="Arial, Helvetica, sans-serif" '
        f'font-size="11" '
        f'font-weight="bold" '
        f'fill="#17213A">'
        f'{label}'
        f'</text>'
    )

    return "".join(parts)
