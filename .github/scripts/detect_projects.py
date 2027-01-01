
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
    svg_text(830, 47, "LANGUAGE", 16, "#FFFFFF", "700")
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
        language = project.get("language") or "Other"

        parts.append(svg_text(
            36, y + 40, name, 17, "#315BFF", "700"
        ))

        parts.append(svg_text(
            320, y + 40, description, 14, "#374151"
        ))

        parts.append(
            f'<rect x="820" y="{y + 17}" width="145" height="34" '
            f'rx="17" fill="#DDD6FE"/>'
        )

        parts.append(svg_text(
            892, y + 39, shorten(language, 16),
            13, "#5B21B6", "700"
        ))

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
