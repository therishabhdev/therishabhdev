
import os
import html
import urllib.request
import urllib.parse
import json

USERNAME = "therishabhdev"
OUTPUT_MD = "detected_projects.md"
OUTPUT_SVG = "featured-projects.svg"

TOKEN = os.getenv("GITHUB_TOKEN")

# GitHub API: find public repositories with the featured topic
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


def shorten(text, limit):
    text = text or "No description provided"
    if len(text) > limit:
        return text[:limit - 3] + "..."
    return text


def svg_text(x, y, value, size=16, color="#111827", weight="400"):
    safe_value = html.escape(str(value))
    return (
        f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" '
        f'font-size="{size}" fill="{color}" '
        f'font-weight="{weight}">{safe_value}</text>'
    )


# SVG table dimensions
width = 1000
header_height = 68
row_height = 76
padding = 28
height = header_height + max(len(projects), 1) * row_height + padding

def get_project_languages(project):
    owner = project["owner"]["login"]
    repo = project["name"]

    url = f"https://api.github.com/repos/{owner}/{repo}/languages"

    request = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read().decode("utf-8"))

        # Sort languages by the amount of code detected
        return [
            language
            for language, size in sorted(
                data.items(),
                key=lambda item: item[1],
                reverse=True
            )
        ]

    except Exception as error:
        print(f"Could not detect languages for {repo}: {error}")
        return []

parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{width}" height="{height}" '
    f'viewBox="0 0 {width} {height}">',
    '<rect width="100%" height="100%" rx="18" fill="#F1F5F9"/>',

    # Table header
    '<rect x="10" y="10" width="980" height="58" '
    'rx="12" fill="#10172D"/>',

    svg_text(36, 47, "PROJECT", 16, "#FFFFFF", "700"),
    svg_text(320, 47, "DESCRIPTION", 16, "#FFFFFF", "700"),
    svg_text(760, 47, "LANGUAGES", 16, "#FFFFFF", "700")
]

if projects:
    for index, project in enumerate(projects):
        y = header_height + index * row_height

        background = "#FFFFFF" if index % 2 == 0 else "#E8EDFF"

        parts.append(
            f'<rect x="10" y="{y}" width="980" height="68" '
            f'rx="10" fill="{background}"/>'
        )

        name = shorten(project.get("name"), 25)
        description = shorten(project.get("description"), 55)

languages = get_project_languages(project)

# Show up to three detected languages
languages = languages[:3] or ["Other"]

language_colors = {
    "HTML": "#E34F26",
    "CSS": "#1572B6",
    "JavaScript": "#F7DF1E",
    "TypeScript": "#3178C6",
    "Python": "#3776AB",
    "Java": "#ED8B00"
}

badge_x = 760

for language in languages:
    badge_width = max(65, len(language) * 8 + 20)

    color = language_colors.get(language, "#DDD6FE")

    text_color = "#111827" if language == "JavaScript" else "#FFFFFF"

    parts.append(
        f'<rect x="{badge_x}" y="{y + 17}" '
        f'width="{badge_width}" height="34" '
        f'rx="17" fill="{color}"/>'
    )

    parts.append(svg_text(
        badge_x + badge_width / 2,
        y + 39,
        language,
        12,
        text_color,
        "700"
    ).replace(
        'x="',
        'text-anchor="middle" x="',
        1
    ))

    badge_x += badge_width + 8


else:
    parts.append(svg_text(
        36, 115, "No featured projects found yet.",
        18, "#64748B", "600"
    ))

parts.append("</svg>")

# Generate the colored SVG image
with open(OUTPUT_SVG, "w", encoding="utf-8") as file:
    file.write("\n".join(parts))

# README section displays the generated image
with open(OUTPUT_MD, "w", encoding="utf-8") as file:
    file.write(
        "![Featured Projects](./featured-projects.svg)\n"
    )

print(f"Successfully detected {len(projects)} featured projects.")
print(f"Generated {OUTPUT_SVG}")
