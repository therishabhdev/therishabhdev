
import os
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


def create_language_badge(language):

    color = language_colors.get(language, "64748B")

    encoded_language = urllib.parse.quote(language)

    badge_url = (
        "https://img.shields.io/badge/"
        f"?label={encoded_language}"
        f"&message={encoded_language}"
        f"&color={color}"
        "&style=flat-square"
    )

    return f"![{language}]({badge_url})"


# Generate Markdown table rows
markdown_rows = []

for project in projects:

    name = project.get("name", "Untitled")

    description = (
        project.get("description")
        or "No description provided"
    )

    description = description.replace("|", "-").replace("\n", " ")

    project_url = project.get("html_url", "")

    # Detect repository languages
    languages = get_project_languages(project)

    languages = languages[:3] or ["Other"]

    # Create colorful language badges
    language_badges = [
        create_language_badge(language)
        for language in languages
    ]

    # Create clickable project name
    markdown_rows.append(
        f"| [{name}]({project_url}) "
        f"| {description} "
        f"| {' '.join(language_badges)} |"
    )

    print(f"Project processed: {name}")


# Generate Featured Projects Markdown
with open(OUTPUT_MD, "w", encoding="utf-8") as file:

    file.write(
        "| **Project** | **Description** | **Languages** |\n"
        "|:---|:---|:---|\n"
    )

    if markdown_rows:
        file.write("\n".join(markdown_rows))
    else:
        file.write(
            "| No featured projects found | - | - |\n"
        )

print(f"Successfully detected {len(projects)} featured projects.")
print(f"Generated {OUTPUT_MD}")
