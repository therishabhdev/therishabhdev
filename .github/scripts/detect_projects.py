
import os
import html
import urllib.request
import urllib.parse
import json

USERNAME = "therishabhdev"
OUTPUT_MD = "detected_projects.md"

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


# Language badge colors
language_colors = {
    "HTML": "E34F26",
    "CSS": "1572B6",
    "JavaScript": "F7DF1E",
    "TypeScript": "3178C6",
    "Python": "3776AB",
    "Java": "ED8B00",
    "PHP": "777BB4",
    "Ruby": "CC342D",
    "Go": "00ADD8",
    "Shell": "89E051",
    "Vue": "41B883",
    "Kotlin": "7F52FF",
    "Swift": "F05138",
    "Dart": "0175C2"
}


# Detect repository languages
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
        print(
            f"Could not detect languages for {repo}: {error}"
        )
        return []


# Generate colorful language badge
def create_language_badge(language):

    color = language_colors.get(language, "64748B")

    encoded_language = urllib.parse.quote(
        language,
        safe=""
    )

    badge_url = (
        "https://img.shields.io/badge/"
        f"{encoded_language}-{color}"
        "?style=flat-square"
    )

    safe_language = html.escape(language, quote=True)

    return (
        f'<img src="{badge_url}" '
        f'alt="{safe_language}" />'
    )


# Generate full-width HTML Featured Projects table
with open(OUTPUT_MD, "w", encoding="utf-8") as file:

    file.write("""
<table width="100%">
<thead>
<tr>
<th width="25%" align="left">Project</th>
<th width="40%" align="left">Description</th>
<th width="35%" align="left">Languages</th>
</tr>
</thead>
<tbody>
""")

    if projects:

        for project in projects:

            name = html.escape(
                project.get("name", "Untitled")
            )

            description = html.escape(
                project.get("description")
                or "No description provided"
            )

            project_url = html.escape(
                project.get("html_url", ""),
                quote=True
            )

            # Detect repository languages
            languages = get_project_languages(project)

            # Display up to three languages
            languages = languages[:3] or ["Other"]

            # Generate language badges
            badges = " ".join(
                create_language_badge(language)
                for language in languages
            )

            # Add clickable project row
            file.write(
                "<tr>"
                f'<td><a href="{project_url}">'
                f"<strong>{name}</strong></a></td>"
                f"<td>{description}</td>"
                f"<td>{badges}</td>"
                "</tr>\n"
            )

            print(f"Project processed: {name}")

    else:

        file.write("""
<tr>
<td colspan="3">No featured projects found yet.</td>
</tr>
""")

    file.write("""
</tbody>
</table>
""")


print(
    f"Successfully detected {len(projects)} featured projects."
)
print(f"Generated full-width {OUTPUT_MD}")
