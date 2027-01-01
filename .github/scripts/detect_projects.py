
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
# 2. Technology Logo Configuration
# -----------------------------------------

LANGUAGE_LOGOS = {
    "HTML": "html5/html5-original.svg",
    "CSS": "css3/css3-original.svg",
    "JavaScript": "javascript/javascript-original.svg",
    "TypeScript": "typescript/typescript-original.svg",
    "Python": "python/python-original.svg",
    "Java": "java/java-original.svg",
    "PHP": "php/php-original.svg",
    "C": "c/c-original.svg",
    "C++": "cplusplus/cplusplus-original.svg",
    "C#": "csharp/csharp-original.svg",
    "Shell": "bash/bash-original.svg",
    "Go": "go/go-original.svg",
    "Ruby": "ruby/ruby-original.svg",
    "Rust": "rust/rust-original.svg",
    "Kotlin": "kotlin/kotlin-original.svg",
    "Swift": "swift/swift-original.svg"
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
            f"GitHub API error {error.code}: "
            f"{error.reason}"
        )

        raise

    except urllib.error.URLError as error:

        print(
            f"Network error: {error.reason}"
        )

        raise

    except json.JSONDecodeError as error:

        print(
            f"Invalid GitHub API response: {error}"
        )

        raise


# -----------------------------------------
# 4. Detect Featured Repositories
# -----------------------------------------

def get_featured_projects():

    query = (
        f"user:{USERNAME} "
        "topic:featured "
        "is:public"
    )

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
            f"Detected {len(projects)} "
            "featured projects."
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
# 5. Detect Repository Languages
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
            f"Could not detect languages "
            f"for {repo}: {error}"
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
# 7. Helper Functions
# -----------------------------------------

def shorten(value, limit):

    value = value or "No description provided"

    value = " ".join(value.split())

    if len(value) > limit:

        return value[:limit - 3] + "..."

    return value


# -----------------------------------------
# 8. Generate Technology Logo Cards
# -----------------------------------------

def language_badges(languages):

    if not languages:

        return "No languages detected"

    cards = []

    for language in languages:

        logo_path = LANGUAGE_LOGOS.get(language)

        if not logo_path:

            continue

        logo_url = (
            "https://cdn.jsdelivr.net/gh/devicons/"
            "devicon/icons/"
            + logo_path
        )

        safe_language = html.escape(
            language,
            quote=True
        )

        card = (
            '<td bgcolor="#FFFFFF" '
            'align="center" '
            'valign="middle" '
            'width="76" '
            'height="76" '
            'style="padding:7px;">'

            f'<img src="{logo_url}" '
            f'alt="{safe_language} logo" '
            'width="30" height="30" />'

            '<br/>'

            f'<strong><font color="#17213A">'
            f'{safe_language}'
            '</font></strong>'

            '</td>'
        )

        cards.append(card)

    if not cards:

        return "No supported technology logos"

    return (
        '<table cellpadding="0" '
        'cellspacing="5" border="0">'
        '<tr>'
        + "".join(cards) +
        '</tr>'
        '</table>'
    )


# -----------------------------------------
# 9. Generate Full-Width HTML Table
# -----------------------------------------

def generate_table(projects, clickable=True):

    lines = []

    lines.append(
        '<table width="100%" '
        'cellpadding="12" '
        'cellspacing="0" '
        'border="0">'
    )

    # Table Header
    lines.append(
        '<thead>'
        '<tr bgcolor="#10172D">'
        '<th width="25%" align="left">'
        'Project'
        '</th>'
        '<th width="40%" align="left">'
        'Description'
        '</th>'
        '<th width="35%" align="left">'
        'Technologies'
        '</th>'
        '</tr>'
        '</thead>'
    )

    lines.append("<tbody>")

    if not projects:

        lines.append(
            '<tr bgcolor="#17213A">'
            '<td colspan="3" align="center">'
            'No featured projects yet. '
            'Add the featured topic to a public repository.'
            '</td>'
            '</tr>'
        )

    else:

        for index, project in enumerate(projects):

            name = html.escape(
                project.get("name", "Unnamed")
            )

            description = html.escape(
                shorten(
                    project.get("description"),
                    100
                )
            )

            repository_url = html.escape(
                project.get("html_url", ""),
                quote=True
            )

            languages = project.get(
                "_languages",
                []
            )

            badges = language_badges(languages)

            # Alternating Backgrounds
            row_background = (
                "#17213A"
                if index % 2 == 0
                else "#1C2945"
            )

            # Project Name
            if clickable:

                project_name = (
                    f'<a href="{repository_url}">'
                    f'<strong>{name}</strong>'
                    f'</a>'
                )

            else:

                project_name = (
                    f'<strong>{name}</strong>'
                )

            # Project Row
            lines.append(
                f'<tr bgcolor="{row_background}">'

                f'<td width="25%" valign="middle">'
                f'{project_name}'
                f'</td>'

                f'<td width="40%" valign="middle">'
                f'{description}'
                f'</td>'

                f'<td width="35%" valign="middle">'
                f'{badges}'
                f'</td>'

                f'</tr>'
            )

    lines.append("</tbody>")

    lines.append("</table>")

    return "\n".join(lines)


# -----------------------------------------
# 10. Generate README Content
# -----------------------------------------

def generate_markdown(projects):

    lines = []

    # Featured Projects
    lines.append(
        "### 🚀 Featured Projects"
    )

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

    # Explore Project Repositories
    lines.append(
        "### 🔗 Explore Project Repositories"
    )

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

        file.write(
            "\n".join(lines)
        )

    print(
        f"Generated {OUTPUT_MD} successfully."
    )


# -----------------------------------------
# 11. Main Program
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
