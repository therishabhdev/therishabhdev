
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
TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": USERNAME
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


# -----------------------------------------
# 2. Technology Badge Configuration
# -----------------------------------------

LANGUAGE_BADGES = {
    "HTML": {
        "slug": "html5",
        "color": "E34F26",
        "logo_color": "FFFFFF"
    },
    "CSS": {
        "slug": "css3",
        "color": "1572B6",
        "logo_color": "FFFFFF"
    },
    "JavaScript": {
        "slug": "javascript",
        "color": "F7DF1E",
        "logo_color": "000000"
    },
    "TypeScript": {
        "slug": "typescript",
        "color": "3178C6",
        "logo_color": "FFFFFF"
    },
    "Python": {
        "slug": "python",
        "color": "3776AB",
        "logo_color": "FFD43B"
    },
    "Java": {
        "slug": "java",
        "color": "007396",
        "logo_color": "FFFFFF"
    },
    "PHP": {
        "slug": "php",
        "color": "777BB4",
        "logo_color": "FFFFFF"
    },
    "C": {
        "slug": "c",
        "color": "A8B9CC",
        "logo_color": "000000"
    },
    "C++": {
        "slug": "cplusplus",
        "color": "00599C",
        "logo_color": "FFFFFF"
    },
    "C#": {
        "slug": "csharp",
        "color": "239120",
        "logo_color": "FFFFFF"
    },
    "Shell": {
        "slug": "gnubash",
        "color": "4EAA25",
        "logo_color": "FFFFFF"
    },
    "Go": {
        "slug": "go",
        "color": "00ADD8",
        "logo_color": "000000"
    },
    "Ruby": {
        "slug": "ruby",
        "color": "CC342D",
        "logo_color": "FFFFFF"
    },
    "Rust": {
        "slug": "rust",
        "color": "000000",
        "logo_color": "FFFFFF"
    },
    "Kotlin": {
        "slug": "kotlin",
        "color": "7F52FF",
        "logo_color": "FFFFFF"
    },
    "Swift": {
        "slug": "swift",
        "color": "F05138",
        "logo_color": "FFFFFF"
    }
}


# -----------------------------------------
# 3. GitHub API Request
# -----------------------------------------

def github_request(url):
    request = urllib.request.Request(
        url,
        headers=HEADERS
    )

    try:
        with urllib.request.urlopen(
            request,
            timeout=30
        ) as response:

            return json.loads(
                response.read().decode("utf-8")
            )

    except urllib.error.HTTPError as error:
        print(
            f"GitHub API error {error.code}: {error.reason}"
        )
        raise

    except urllib.error.URLError as error:
        print(f"Network error: {error.reason}")
        raise

    except json.JSONDecodeError as error:
        print(f"Invalid GitHub API response: {error}")
        raise


# -----------------------------------------
# 4. Detect Featured Projects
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

    except (
        urllib.error.URLError,
        urllib.error.HTTPError,
        ValueError
    ) as error:

        raise RuntimeError(
            f"Could not fetch featured projects: {error}"
        ) from error


# -----------------------------------------
# 5. Detect Project Languages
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

    except (
        urllib.error.URLError,
        urllib.error.HTTPError,
        ValueError
    ) as error:

        print(
            f"Could not detect languages for {repo}: {error}"
        )

        return []


# -----------------------------------------
# 6. Prepare Project Data
# -----------------------------------------

def prepare_projects(projects):

    for project in projects:

        project["_languages"] = (
            get_project_languages(project)
        )

    return projects


# -----------------------------------------
# 7. Description Formatting
# -----------------------------------------

def shorten(value, limit):

    value = value or "No description provided"

    value = " ".join(value.split())

    if len(value) > limit:

        return value[:limit - 3] + "..."

    return value


def escape_markdown_table(value):

    value = html.escape(str(value))

    return (
        value
        .replace("|", "&#124;")
        .replace("\n", " ")
    )


# -----------------------------------------
# 8. Generate Technology Badges
# -----------------------------------------

def language_badges(languages):

    if not languages:

        return "Not detected"

    badges = []

    for language in languages:

        config = LANGUAGE_BADGES.get(language)

        if not config:
            continue

        badge_url = (
            "https://img.shields.io/badge/"
            + urllib.parse.quote(language, safe="")
            + "-"
            + config["color"]
            + "?"
            + urllib.parse.urlencode({
                "style": "for-the-badge",
                "logo": config["slug"],
                "logoColor": config["logo_color"]
            })
        )

        badge = (
            f"![{language} badge]({badge_url})"
        )

        badges.append(badge)

    if not badges:

        return "No supported technology badges"

    return " ".join(badges)


# -----------------------------------------
# 9. Generate Project Table
# -----------------------------------------

def generate_table(projects, clickable=True):

    lines = []

    lines.append(
        "| Project | Description | Technologies |"
    )

    lines.append(
        "|:--|:--|:--|"
    )

    if not projects:

        lines.append(
            "| No featured projects yet | "
            "Add the `featured` topic to a public repository | - |"
        )

    else:

        for project in projects:

            name = escape_markdown_table(
                project.get("name", "Unnamed")
            )

            description = escape_markdown_table(
                shorten(
                    project.get("description"),
                    100
                )
            )

            repository_url = project.get(
                "html_url",
                ""
            )

            languages = project.get(
                "_languages",
                []
            )

            badges = language_badges(languages)

            if clickable and repository_url:

                safe_url = html.escape(
                    repository_url,
                    quote=True
                )

                project_name = (
                    f"[**{name}**]({safe_url})"
                )

            else:

                project_name = f"**{name}**"

            lines.append(
                f"| {project_name} "
                f"| {description} "
                f"| {badges} |"
            )

    return "\n".join(lines)


# -----------------------------------------
# 10. Generate README Content
# -----------------------------------------

def generate_markdown(projects):

    lines = []

    lines.append("### 🚀 Featured Projects")
    lines.append("")

    lines.append(
        generate_table(
            projects,
            clickable=False
        )
    )

    lines.append("")
    lines.append("---")
    lines.append("")

    lines.append("### 🔗 Explore Project Repositories")
    lines.append("")

    lines.append(
        generate_table(
            projects,
            clickable=True
        )
    )

    lines.append("")

    with open(
        OUTPUT_MD,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(lines))

    print(
        f"Generated {OUTPUT_MD} successfully."
    )


# -----------------------------------------
# 11. Main Execution
# -----------------------------------------

if __name__ == "__main__":

    print(
        "Detecting featured GitHub repositories..."
    )

    projects = get_featured_projects()

    projects = prepare_projects(projects)

    generate_markdown(projects)

    print(
        "\nFeatured Projects and Explore Project "
        "Repositories updated successfully!"
    )
