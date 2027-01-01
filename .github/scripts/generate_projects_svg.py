import math
from pathlib import Path
from xml.sax.saxutils import escape

from svg_components import (
    NAVY,
    CARD_DARK,
    CARD_LIGHT,
    WHITE,
    SECONDARY,
    BORDER,
    LANGUAGE_CONFIG,
    text_element,
    rounded_rect,
    language_card
)


# =========================================
# 1. Dashboard Configuration
# =========================================

WIDTH = 1000

LEFT = 40
RIGHT = 960

ROW_HEIGHT = 112


# =========================================
# 2. Text Formatting
# =========================================

def shorten(value, limit=65):

    value = value or "No description provided"

    value = " ".join(value.split())

    if len(value) > limit:

        return value[:limit - 3] + "..."

    return value


# =========================================
# 3. Featured Project Card
# =========================================

def project_row(project, index, y):

    parts = []

    background = (
        CARD_DARK
        if index % 2 == 0
        else CARD_LIGHT
    )

    # Project card background

    parts.append(
        rounded_rect(
            LEFT,
            y,
            920,
            96,
            background,
            radius=12,
            stroke=BORDER
        )
    )

    # Project information

    name = escape(
        project.get("name", "Unnamed")
    )

    description = shorten(
        project.get("description")
    )

    repository_url = escape(
        project.get("html_url", ""),
        {'"': "&quot;"}
    )

    # Clickable project name

    parts.append(
        f'<a href="{repository_url}" target="_blank">'
        f'<text x="64" y="{y + 35}" '
        f'font-family="Arial, Helvetica, sans-serif" '
        f'font-size="19" '
        f'font-weight="bold" '
        f'fill="{WHITE}">'
        f'{name}'
        f'</text>'
        f'</a>'
    )

    # Project description

    parts.append(
        text_element(
            64,
            y + 65,
            description,
            size=12,
            color=SECONDARY
        )
    )

    # Technology heading

    parts.append(
        text_element(
            650,
            y + 22,
            "TECHNOLOGIES",
            size=9,
            color=SECONDARY,
            weight="bold"
        )
    )

    # Get detected languages

    languages = project.get(
        "_languages",
        []
    )

    supported = [
        language
        for language in languages
        if language in LANGUAGE_CONFIG
    ][:3]

    # Display language cards

    if not supported:

        parts.append(
            text_element(
                650,
                y + 57,
                "No supported languages",
                size=11,
                color=SECONDARY
            )
        )

    else:

        for language_index, language in enumerate(supported):

            x = 650 + language_index * 102

            parts.append(
                language_card(
                    x,
                    y + 27,
                    language
                )
            )

    return "".join(parts)


# =========================================
# 4. Explore Repository Item
# =========================================

def explore_project(project, index, x, y):

    name = escape(
        project.get("name", "Unnamed")
    )

    repository_url = escape(
        project.get("html_url", ""),
        {'"': "&quot;"}
    )

    parts = []

    parts.append(
        f'<a href="{repository_url}" target="_blank">'
        f'<text x="{x}" y="{y}" '
        f'font-family="Arial, Helvetica, sans-serif" '
        f'font-size="13" '
        f'fill="{WHITE}">'
        f'&#8226; {name}'
        f'</text>'
        f'</a>'
    )

    return "".join(parts)


# =========================================
# 5. Generate Complete SVG Dashboard
# =========================================

def generate_svg(featured_projects, all_projects, output_path):

    # Sort featured projects by latest update

    featured_projects = sorted(
        featured_projects,
        key=lambda item: item.get("updated_at", ""),
        reverse=True
    )

    # Sort all public projects by latest update

    all_projects = sorted(
        all_projects,
        key=lambda item: item.get("updated_at", ""),
        reverse=True
    )

    featured_count = len(featured_projects)

    all_count = len(all_projects)

    # =====================================
    # Calculate Dashboard Height
    # =====================================

    featured_height = max(
        130,
        featured_count * ROW_HEIGHT + 20
    )

    explore_rows = math.ceil(
        all_count / 2
    )

    explore_height = max(
        100,
        explore_rows * 36 + 30
    )

    height = (
        160
        + featured_height
        + 85
        + explore_height
        + 45
    )

    parts = []

    # =====================================
    # SVG Header
    # =====================================

    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="100%" '
        f'height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" '
        f'role="img" '
        f'aria-label="GitHub Projects Dashboard">'
    )

    # =====================================
    # Main Background
    # =====================================

    parts.append(
        rounded_rect(
            0,
            0,
            WIDTH,
            height,
            NAVY,
            radius=18
        )
    )

    # =====================================
    # Dashboard Header
    # =====================================

    parts.append(
        text_element(
            40,
            52,
            "MY PROJECT DASHBOARD",
            size=25,
            weight="bold"
        )
    )

    parts.append(
        text_element(
            40,
            80,
            "Building, learning and improving through real projects.",
            size=13,
            color=SECONDARY
        )
    )

    # Total repository count badge

    parts.append(
        rounded_rect(
            810,
            32,
            150,
            34,
            "#23365F",
            radius=17
        )
    )

    parts.append(
        text_element(
            885,
            54,
            f"{all_count} REPOSITORIES",
            size=11,
            color=WHITE,
            weight="bold"
        )
    )

    # =====================================
    # Featured Projects Section
    # =====================================

    featured_y = 125

    parts.append(
        text_element(
            40,
            featured_y,
            f"FEATURED PROJECTS ({featured_count})",
            size=17,
            weight="bold"
        )
    )

    parts.append(
        text_element(
            40,
            featured_y + 23,
            "Selected projects from my repositories",
            size=11,
            color=SECONDARY
        )
    )

    # Display featured projects only

    if featured_projects:

        for index, project in enumerate(featured_projects):

            y = (
                featured_y
                + 43
                + index * ROW_HEIGHT
            )

            parts.append(
                project_row(
                    project,
                    index,
                    y
                )
            )

    else:

        parts.append(
            rounded_rect(
                40,
                featured_y + 43,
                920,
                70,
                CARD_DARK,
                radius=12,
                stroke=BORDER
            )
        )

        parts.append(
            text_element(
                65,
                featured_y + 84,
                "No featured projects found. Add the featured topic to a public repository.",
                size=13,
                color=SECONDARY
            )
        )

    # =====================================
    # Explore Project Repositories Section
    # =====================================

    explore_y = (
        featured_y
        + 43
        + featured_height
        + 20
    )

    # Divider

    parts.append(
        f'<line x1="40" '
        f'y1="{explore_y}" '
        f'x2="960" '
        f'y2="{explore_y}" '
        f'stroke="{BORDER}" '
        f'stroke-width="1" />'
    )

    # Section heading

    parts.append(
        text_element(
            40,
            explore_y + 35,
            f"EXPLORE PROJECT REPOSITORIES ({all_count})",
            size=17,
            weight="bold"
        )
    )

    parts.append(
        text_element(
            40,
            explore_y + 56,
            "Browse all my eligible public repositories on GitHub.",
            size=11,
            color=SECONDARY
        )
    )

    list_start_y = explore_y + 85

    # =====================================
    # Two-Column Repository List
    # =====================================

    for index, project in enumerate(all_projects):

        column = index % 2

        row = index // 2

        x = (
            55
            if column == 0
            else 520
        )

        y = (
            list_start_y
            + row * 36
        )

        parts.append(
            explore_project(
                project,
                index,
                x,
                y
            )
        )

    if not all_projects:

        parts.append(
            text_element(
                55,
                list_start_y,
                "No public repositories available yet.",
                size=12,
                color=SECONDARY
            )
        )

    # =====================================
    # Dashboard Footer
    # =====================================

    parts.append(
        text_element(
            40,
            height - 20,
            "RishabhDev  |  Learn. Build. Improve.",
            size=10,
            color=SECONDARY
        )
    )

    # =====================================
    # Close SVG
    # =====================================

    parts.append("</svg>")

    # =====================================
    # Save SVG File
    # =====================================

    Path(output_path).write_text(
        "\n".join(parts),
        encoding="utf-8"
    )

    print(
        f"Generated SVG dashboard with "
        f"{featured_count} featured projects "
        f"and {all_count} public repositories."
    )
