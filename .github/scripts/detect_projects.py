
import json
import os
import urllib.request
import urllib.parse

USERNAME = "therishabhdev"
TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "GitHub-Featured-Projects-Detector"
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def get_featured_repositories():
    query = f"user:{USERNAME} topic:featured"

    params = urllib.parse.urlencode({
        "q": query,
        "sort": "updated",
        "per_page": 100
    })

    url = f"https://api.github.com/search/repositories?{params}"

    request = urllib.request.Request(url, headers=HEADERS)

    with urllib.request.urlopen(request) as response:
        data = json.loads(response.read())

    return data.get("items", [])


def clean_text(value):
    return str(value or "").replace("|", "\\|").replace("\n", " ").strip()


def generate_projects_markdown(repositories):
    lines = []

    if not repositories:
        lines.append("*No featured projects yet. Check back soon!*")
        return "\n".join(lines)

    lines.append("| Project | Description | Primary Language |")
    lines.append("|---|---|---|")

    for repo in repositories:
        name = clean_text(repo["name"])
        description = clean_text(repo.get("description"))
        language = clean_text(repo.get("language")) or "Not specified"
        url = repo["html_url"]

        lines.append(
            f"| [{name}]({url}) | {description or 'No description'} | {language} |"
        )

    return "\n".join(lines)


if __name__ == "__main__":
    repositories = get_featured_repositories()

    markdown = generate_projects_markdown(repositories)

    with open("detected_projects.md", "w", encoding="utf-8") as file:
        file.write(markdown)

    print(f"Detected {len(repositories)} featured projects.")
    print(markdown)
