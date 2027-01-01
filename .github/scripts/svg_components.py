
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
        "color": "#E34F26",
        "mark": "5"
    },

    "CSS": {
        "color": "#1572B6",
        "mark": "3"
    },

    "JavaScript": {
        "color": "#F7DF1E",
        "mark": "JS"
    },

    "TypeScript": {
        "color": "#3178C6",
        "mark": "TS"
    },

    "Python": {
        "color": "#3776AB",
        "mark": "Py"
    },

    "Java": {
        "color": "#ED8B00",
        "mark": "J"
    },

    "PHP": {
        "color": "#777BB4",
        "mark": "PHP"
    },

    "C": {
        "color": "#A8B9CC",
        "mark": "C"
    },

    "C++": {
        "color": "#00599C",
        "mark": "C++"
    },

    "C#": {
        "color": "#239120",
        "mark": "C#"
    },

    "Shell": {
        "color": "#4EAA25",
        "mark": ">_"
    },

    "Go": {
        "color": "#00ADD8",
        "mark": "Go"
    },

    "Ruby": {
        "color": "#CC342D",
        "mark": "Rb"
    },

    "Rust": {
        "color": "#CE422B",
        "mark": "Rs"
    },

    "Kotlin": {
        "color": "#7F52FF",
        "mark": "K"
    },

    "Swift": {
        "color": "#F05138",
        "mark": "Sw"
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
# 5. Embedded Technology Vector Marks
# =========================================

def technology_icon(language, color):

    # All marks are drawn directly using SVG.
    # No external images or CDN requests.

    icons = {

        "HTML": """
            <path d="M3 1 H25 L23 24 L14 28 L5 24 Z"
                  fill="#E34F26"/>
            <path d="M8 7 H21 L20.5 10 H11 L11.5 13 H20
                     L19 21 L14 23 L9 21 L8.5 17 H12
                     L12.5 19 L14 19.5 L16 19 L16.5 16 H9 Z"
                  fill="#FFFFFF"/>
        """,

        "CSS": """
            <path d="M3 1 H25 L23 24 L14 28 L5 24 Z"
                  fill="#1572B6"/>
            <path d="M8 7 H21 L20.5 10 H11 L11.5 13 H20
                     L19 21 L14 23 L9 21 L8.5 17 H12
                     L12.5 19 L14 19.5 L16 19 L16.5 16 H9 Z"
                  fill="#FFFFFF"/>
        """,

        "JavaScript": """
            <rect x="1" y="1" width="26" height="26"
                  rx="2" fill="#F7DF1E"/>
            <text x="24" y="23" text-anchor="end"
                  font-size="13" font-weight="bold"
                  fill="#171717">JS</text>
        """,

        "TypeScript": """
            <rect x="1" y="1" width="26" height="26"
                  rx="2" fill="#3178C6"/>
            <text x="24" y="23" text-anchor="end"
                  font-size="12" font-weight="bold"
                  fill="#FFFFFF">TS</text>
        """,

        "Python": """
            <path d="M14 1 C8 1 7 3 7 7 V11 H17 V13 H5
                     C2 13 1 16 1 19 C1 23 4 25 8 25
                     H11 V20 C11 16 14 14 18 14
                     H22 V9 C22 4 19 1 14 1 Z"
                  fill="#3776AB"/>
            <path d="M14 27 C20 27 21 25 21 21 V17 H11
                     V15 H23 C26 15 27 12 27 9
                     C27 5 24 3 20 3 H17 V8
                     C17 12 14 14 10 14 H6 V19
                     C6 24 9 27 14 27 Z"
                  fill="#FFD43B"/>
            <circle cx="12" cy="6" r="1.3" fill="#FFFFFF"/>
            <circle cx="16" cy="22" r="1.3" fill="#FFFFFF"/>
        """,

        "Java": """
            <path d="M14 2 C9 7 20 8 12 13
                     C7 16 12 19 16 17
                     C11 15 12 14 16 11
                     C22 7 12 6 14 2 Z"
                  fill="#ED8B00"/>
            <path d="M5 19 Q14 23 23 19
                     L21 24 Q14 27 7 24 Z"
                  fill="#5382A1"/>
            <path d="M6 26 Q14 29 22 26"
                  fill="none" stroke="#5382A1"
                  stroke-width="2"/>
        """,

        "PHP": """
            <ellipse cx="14" cy="14" rx="13" ry="9"
                     fill="#777BB4"/>
            <text x="14" y="18" text-anchor="middle"
                  font-size="9" font-weight="bold"
                  fill="#FFFFFF">PHP</text>
        """,

        "C": """
            <circle cx="14" cy="14" r="13"
                    fill="#A8B9CC"/>
            <text x="14" y="20" text-anchor="middle"
                  font-size="19" font-weight="bold"
                  fill="#FFFFFF">C</text>
        """,

        "C++": """
            <circle cx="14" cy="14" r="13"
                    fill="#00599C"/>
            <text x="14" y="19" text-anchor="middle"
                  font-size="12" font-weight="bold"
                  fill="#FFFFFF">C++</text>
        """,

        "C#": """
            <circle cx="14" cy="14" r="13"
                    fill="#239120"/>
            <text x="14" y="19" text-anchor="middle"
                  font-size="13" font-weight="bold"
                  fill="#FFFFFF">C#</text>
        """,

        "Shell": """
            <rect x="1" y="3" width="26" height="22"
                  rx="3" fill="#263238"/>
            <path d="M6 10 L11 14 L6 18"
                  fill="none" stroke="#4EAA25"
                  stroke-width="2.5"/>
            <path d="M14 19 H22"
                  stroke="#FFFFFF" stroke-width="2"/>
        """,

        "Go": """
            <path d="M3 9 H18 C24 9 27 12 25 17
                     C23 22 19 23 12 23 H4
                     C1 23 1 20 3 17 L7 13 H20"
                  fill="#00ADD8"/>
            <circle cx="10" cy="16" r="2"
                    fill="#FFFFFF"/>
            <circle cx="17" cy="16" r="2"
                    fill="#FFFFFF"/>
        """,

        "Ruby": """
            <path d="M2 9 L9 2 H20 L27 9 L14 27 Z"
                  fill="#CC342D"/>
            <path d="M9 2 L14 27 L2 9 Z"
                  fill="#EF7770"/>
            <path d="M20 2 L14 27 L27 9 Z"
                  fill="#A91F28"/>
        """,

        "Rust": """
            <circle cx="14" cy="14" r="11"
                    fill="none" stroke="#CE422B"
                    stroke-width="5"/>
            <text x="14" y="19" text-anchor="middle"
                  font-size="13" font-weight="bold"
                  fill="#CE422B">R</text>
        """,

        "Kotlin": """
            <path d="M2 2 H26 L14 14 L26 26 H2 Z"
                  fill="#7F52FF"/>
            <path d="M2 2 H14 L2 14 Z"
                  fill="#E44857"/>
            <path d="M14 14 L26 2 V26 Z"
                  fill="#0095D5"/>
        """,

        "Swift": """
            <path d="M3 5 Q11 12 19 15
                     Q13 7 10 3
                     Q20 8 25 18
                     Q27 24 21 27
                     Q14 29 6 22
                     Q12 25 17 23
                     Q10 18 3 5 Z"
                  fill="#F05138"/>
        """
    }

    if language in icons:
        return icons[language]

    # Fallback for any future technology.

    mark = escape(
        LANGUAGE_CONFIG.get(language, {}).get("mark", "?")
    )

    return (
        f'<text x="14" y="20" '
        f'text-anchor="middle" '
        f'font-size="14" '
        f'font-weight="bold" '
        f'fill="{color}">{mark}</text>'
    )


# =========================================
# 6. Technology Logo Card
# =========================================

def language_card(x, y, language):

    config = LANGUAGE_CONFIG.get(language)

    if not config:
        return ""

    color = config["color"]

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

    # Embedded technology icon

    icon = technology_icon(language, color)

    parts.append(
        f'<svg x="{x + 34}" y="{y + 6}" '
        f'width="28" height="28" '
        f'viewBox="0 0 28 28" '
        f'xmlns="http://www.w3.org/2000/svg">'
        f'{icon}'
        f'</svg>'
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
