
import os
import html
import urllib.request
import urllib.parse
import json

USERNAME = "therishabhdev"
OUTPUT_MD = "detected_projects.md"
OUTPUT_SVG = "featured-projects.svg"

TOKEN = os.getenv("GITHUB_TOKEN")

# Find public repositories with the featured topic
query = f"user:{USERNAME} topic:featured is:public"

params = urllib.parse.urlencode({
    "q": query,
    "sort": "updated",
    "order": "desc",
    "per_page": 100
})

url = f"https://api.github.com/search/repositories?{params}"

headers = {
    "Accept": "application/vnd.github+json",
    "User-Agent": USERNAME
}

if TOKEN:
    headers["Authorization"] = f"Bearer {TOKEN}"

request = urllib.request.Request(url, headers=headers)

with urllib.request.urlopen(request) as response:
    data = json.loads(response.read().decode("utf-8"))

projects = data.get("items", [])

print(f"Detected {len(projects)} featured projects.")


# Programming language colors
language_colors = {
    "HTML": "#E34F26",
    "CSS": "#1572B6",
    "JavaScript": "#F7DF1E",
    "TypeScript": "#3178C6",
    "Python": "#3776AB",
    "Java": "#ED8B00",
    "PHP": "#777BB4",
    "Ruby": "#CC342D",
    "Go": "#00ADD8",
    "Shell": "#89E051",
    "Vue": "#41B883",
    "Kotlin": "#7F52FF",
    "Swift": "#F05138",
    "Dart": "#0175C2"
}


def get_project_languages(project):

    owner = project["owner"]["login"]
    repo = project["name"]

    language_url = (
        f"https://api.github.com/repos/{owner}/{repo}/languages"
    )

    request = urllib.request.Request(
        language_url,
        headers=headers
    )

    try:
        with urllib.request.urlopen(request) as response:
            data = json.loads(
                response.read().decode("utf-8")
            )

        return [
            language
            for language, size in sorted(
                data.items(),
                key=lambda item: item[1],
                reverse=True
            )
        ]

    except Exception as error:
        print(f"Language detection failed for {repo}: {error}")
        return []


def svg_text(x, y, value, size=15,
             color="#111827", weight="400"):

    safe_value = html.escape(str(value))

    return (
        f'<text x="{x}" y="{y}" '
        f'font-family="Arial, sans-serif" '
        f'font-size="{size}" '
        f'fill="{color}" '
        f'font-weight="{weight}">{safe_value}</text>'
    )


# Prepare project data
project_data = []

for project in projects:

    name = project.get("name", "Untitled")

    description = (
        project.get("description")
        or "No description provided"
    )

    languages = get_project_languages(project)[:3] or ["Other"]

    project_data.append({
        "name": name,
        "description": description,
        "url": project.get("html_url", ""),
        "languages": languages
    })

    print(f"Processed project: {name}")


# SVG table dimensions
width = 1000
header_height = 68
row_height = 76
padding = 20

height = (
    header_height
    + max(len(project_data), 1) * row_height
    + padding
)

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{width}" height="{height}" '
    f'viewBox="0 0 {width} {height}">',

    '<rect width="100%" height="100%" '
    'rx="18" fill="#F1F5F9"/>',

    # Navy header
    '<rect x="10" y="10" width="980" '
    'height="58" rx="12" fill="#10172D"/>',

    svg_text(36, 47, "PROJECT", 16, "#FFFFFF", "700"),
    svg_text(300, 47, "DESCRIPTION", 16, "#FFFFFF", "700"),
    svg_text(680, 47, "LANGUAGES", 16, "#FFFFFF", "700")
]


if project_data:

    for index, project in enumerate(project_data):

        y = header_height + index * row_height

        background = (
            "#FFFFFF" if index % 2 == 0
            else "#E8EDFF"
        )

        # Project row background
        parts.append(
            f'<rect x="10" y="{y}" width="980" '
            f'height="68" rx="10" fill="{background}"/>'
        )

        # Project name
        name = project["name"]

        if len(name) > 25:
            name = name[:22] + "..."

        parts.append(
            svg_text(
                36, y + 40,
                name, 15,
                "#10172D", "700"
            )
        )

        # Project description
        description = project["description"]

        if len(description) > 48:
            description = description[:45] + "..."

        parts.append(
            svg_text(
                300, y + 40,
                description, 13,
                "#475569"
            )
        )

        # Language badges
        badge_x = 680
        badge_limit = 975

        for language in project["languages"]:

            badge_width = max(
                65,
                len(language) * 8 + 20
            )

            # Keep badges within the table
            if badge_x + badge_width > badge_limit:
                break

            color = language_colors.get(
                language, "#64748B"
            )

            text_color = (
                "#111827"
                if language == "JavaScript"
                else "#FFFFFF"
            )

            parts.append(
                f'<rect x="{badge_x}" y="{y + 17}" '
                f'width="{badge_width}" height="34" '
                f'rx="17" fill="{color}"/>'
            )

            parts.append(
                f'<text x="{badge_x + badge_width / 2}" '
                f'y="{y + 39}" '
                f'text-anchor="middle" '
                f'font-family="Arial, sans-serif" '
                f'font-size="12" '
                f'font-weight="700" '
                f'fill="{text_color}">'
                f'{html.escape(language)}</text>'
            )

            badge_x += badge_width + 8

else:

    parts.append(
        svg_text(
            36, 115,
            "No featured projects found yet.",
            18, "#64748B", "600"
        )
    )


parts.append("</svg>")


# Generate the SVG image
with open(OUTPUT_SVG, "w", encoding="utf-8") as file:
    file.write("\n".join(parts))


# Generate Markdown with clickable project links
with open(OUTPUT_MD, "w", encoding="utf-8") as file:

    file.write(
        "![Featured Projects](./featured-projects.svg)\n\n"
    )

    file.write("### 🔗 Explore Project Repositories\n\n")

    if project_data:

        for project in project_data:

            name = project["name"].replace("[", "\\[").replace("]", "\\]")
            description = (
                project["description"]
                .replace("\n", " ")
            )

            project_url = project["url"]

            file.write(
                f"- **[{name}]({project_url})** "
                f"— {description}\n"
            )

    else:

        file.write("No featured projects found yet.\n")


print(f"Successfully detected {len(project_data)} projects.")
print(f"Generated {OUTPUT_SVG}")
print(f"Generated {OUTPUT_MD}")
