
import os
import json
import html
import urllib.request
import urllib.parse
import urllib.error

# -----------------------------------------
# 1. Configuration
# -----------------------------------------

USERNAME = "therishabhdev"

OUTPUT_MD = "detected_projects.md"
OUTPUT_SVG = "featured-projects.svg"

BACKGROUND = "#10172D"
BLUE = "#315BFF"
PURPLE = "#8B5CF6"
CYAN = "#22D3EE"
WHITE = "#FFFFFF"
MUTED = "#AAB8D4"

PALETTE = [
    BLUE,
    PURPLE,
    CYAN,
    "#FFD43B",
    "#F97316",
    "#22C55E"
]

TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": USERNAME
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


# -----------------------------------------
# 2. GitHub API Request
# -----------------------------------------

def github_request(url):

    request = urllib.request.Request(
        url,
        headers=HEADERS
    )

    with urllib.request.urlopen(request, timeout=30) as response:

        return json.loads(
            response.read().decode("utf-8")
        )


# -----------------------------------------
# 3. Detect Featured Repositories
# -----------------------------------------

def get_featured_projects():

    query = f"user:{USERNAME} topic:featured is:public"

    params = urllib.parse.urlencode({
        "q": query,
        "sort": "updated",
        "order": "desc",
        "per_page": 100
    })

    url = (
        "https://api.github.com/search/repositories?"
        + params
    )

    try:

        data = github_request(url)

        projects = data.get("items", [])

        print(
            f"Detected {len(projects)} featured projects."
        )

        return projects

    except (urllib.error.URLError, ValueError) as error:

        raise RuntimeError(
            f"Could not fetch featured projects: {error}"
        ) from error


# -----------------------------------------
# 4. Detect Repository Languages
# -----------------------------------------

def get_project_languages(project):

    owner = project["owner"]["login"]
    repo = project["name"]

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo}/languages"
    )

    try:

        data = github_request(url)

        languages = sorted(
            data.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return [
            language
            for language, size in languages[:3]
        ]

    except (urllib.error.URLError, ValueError) as error:

        print(
            f"Could not detect languages for {repo}: {error}"
        )

        return []


# -----------------------------------------
# 5. Helper Functions
# -----------------------------------------

def shorten(value, limit):

    value = value or "No description provided"

    value = " ".join(value.split())

    if len(value) > limit:

        return value[:limit - 3] + "..."

    return value


def markdown_safe(value):

    value = str(value or "")

    return (
        value
        .replace("|", "\\|")
        .replace("\n", " ")
        .replace("\r", " ")
    )


def svg_text(x, y, value, size=16, color=WHITE, weight="400"):

    safe_value = html.escape(str(value))

    return (
        f'<text x="{x}" y="{y}" '
        f'font-family="Arial, sans-serif" '
        f'font-size="{size}" '
        f'fill="{color}" '
        f'font-weight="{weight}">'
        f'{safe_value}</text>'
    )


# -----------------------------------------
# 6. Generate Featured Projects SVG
# -----------------------------------------

def generate_svg(projects):

    width = 1000
    header_height = 85
    row_height = 105

    height = max(
        280,
        header_height + len(projects) * row_height + 35
    )

    parts = []

    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
    )

    # Background
    parts.append(
        f'<rect width="100%" height="100%" '
        f'rx="20" fill="{BACKGROUND}"/>'
    )

    # Border
    parts.append(
        f'<rect x="1" y="1" width="998" '
        f'height="{height - 2}" rx="19" '
        f'fill="none" stroke="#293653"/>'
    )

    # Heading
    parts.append(
        '<text x="35" y="48" '
        'font-family="Arial, sans-serif" '
        'font-size="27" font-weight="700" '
        'fill="#FFFFFF">'
        'Featured Projects'
        '</text>'
    )

    parts.append(
        f'<text x="35" y="72" '
        f'font-family="Arial, sans-serif" '
        f'font-size="12" fill="{MUTED}">'
        'Selected repositories from GitHub'
        '</text>'
    )

    if not projects:

        parts.append(
            '<text x="35" y="160" '
            'font-family="Arial, sans-serif" '
            'font-size="19" fill="#AAB8D4">'
            'No featured projects found yet.'
            '</text>'
        )

    else:

        for index, project in enumerate(projects):

            y = header_height + index * row_height

            background = (
                "#17213A"
                if index % 2 == 0
                else "#1C2945"
            )

            parts.append(
                f'<rect x="20" y="{y}" '
                f'width="960" height="90" '
                f'rx="12" fill="{background}"/>'
            )

            name = shorten(
                project.get("name"),
                35
            )

            description = shorten(
                project.get("description"),
                85
            )

            languages = get_project_languages(project)

            language_text = (
                " • ".join(languages)
                if languages
                else "Other"
            )

            color = PALETTE[
                index % len(PALETTE)
            ]

            # Project name
            parts.append(
                svg_text(
                    42,
                    y + 34,
                    name,
                    20,
                    color,
                    "700"
                )
            )

            # Description
            parts.append(
                svg_text(
                    42,
                    y + 60,
                    description,
                    13,
                    MUTED
                )
            )

            # Languages
            parts.append(
                svg_text(
                    42,
                    y + 80,
                    language_text,
                    12,
                    WHITE
                )
            )

    parts.append("</svg>")

    with open(
        OUTPUT_SVG,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(parts))

    print(f"Generated {OUTPUT_SVG}")


# -----------------------------------------
# 7. Generate Explore Project Repositories
# -----------------------------------------

def generate_markdown(projects):

    lines = []

    # Featured Projects image
    lines.append(
        "![Featured Projects](./featured-projects.svg)"
    )

    lines.append("")

    # Explore heading
    lines.append(
        "### 🔗 Explore Project Repositories"
    )

    lines.append("")

    if not projects:

        lines.append(
            "No featured projects yet. "
            "Add the `featured` topic to a public repository "
            "to display it here."
        )

    else:

        # Dynamic table header
        lines.append(
            "| **Project** | **Description** | **Primary Languages** |"
        )

        lines.append(
            "|---|---|---|"
        )

        for project in projects:

            name = markdown_safe(
                project.get("name", "Unnamed")
            )

            description = markdown_safe(
                shorten(
                    project.get("description"),
                    90
                )
            )

            repository_url = project.get(
                "html_url",
                ""
            )

            languages = get_project_languages(project)

            language_text = (
                ", ".join(languages)
                if languages
                else "Other"
            )

            language_text = markdown_safe(
                language_text
            )

            lines.append(
                f"| [{name}]({repository_url}) "
                f"| {description} "
                f"| {language_text} |"
            )

    lines.append("")

    with open(
        OUTPUT_MD,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(lines))

    print(f"Generated {OUTPUT_MD}")


# -----------------------------------------
# 8. Main Program
# -----------------------------------------

if __name__ == "__main__":

    print("Detecting featured GitHub repositories...")

    projects = get_featured_projects()

    generate_svg(projects)

    generate_markdown(projects)

    print("\nFeatured projects dashboard updated successfully!")
