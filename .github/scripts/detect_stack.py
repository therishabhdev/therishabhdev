
import json
import os
import urllib.request
import base64
from urllib.parse import quote

USERNAME = "therishabhdev"
TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "GitHub-Technology-Detector"
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


# Badge colors and logos
BADGES = {
    "HTML": ("E34F26", "html5"),
    "HTML5": ("E34F26", "html5"),
    "CSS": ("1572B6", "css3"),
    "CSS3": ("1572B6", "css3"),
    "JavaScript": ("F7DF1E", "javascript"),
    "TypeScript": ("3178C6", "typescript"),
    "React": ("61DAFB", "react"),
    "Tailwind CSS": ("06B6D4", "tailwindcss"),
    "Next.js": ("000000", "nextdotjs"),
    "Python": ("3776AB", "python"),
    "Java": ("ED8B00", "openjdk"),
    "Vite": ("646CFF", "vite"),
    "ESLint": ("4B32C3", "eslint"),
    "Prettier": ("F7B93E", "prettier"),
    "Vitest": ("6E9F18", "vitest"),
    "Jest": ("C21325", "jest"),
}


def github_api(url):
    request = urllib.request.Request(
        url,
        headers=HEADERS
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())


def get_repositories():
    url = (
        f"https://api.github.com/users/{USERNAME}"
        "/repos?type=owner&per_page=100"
    )

    return github_api(url)


def get_languages(repo):
    url = (
        f"https://api.github.com/repos/"
        f"{USERNAME}/{repo}/languages"
    )

    return github_api(url)


def get_package_json(repo, branch):
    url = (
        f"https://api.github.com/repos/"
        f"{USERNAME}/{repo}/contents/package.json?ref={branch}"
    )

    try:
        data = github_api(url)
        content = base64.b64decode(
            data["content"]
        ).decode("utf-8")

        return json.loads(content)

    except Exception:
        return {}


def detect_technologies():
    technologies = set()
    tools = set()

    repositories = get_repositories()

    for repo in repositories:

        if repo["fork"] or repo["private"]:
            continue

        name = repo["name"]

        if name == USERNAME:
            continue

        print(f"Checking repository: {name}")

        languages = get_languages(name)

        for language in languages:
            technologies.add(language)

        package = get_package_json(
            name,
            repo["default_branch"]
        )

        dependencies = {}

        dependencies.update(
            package.get("dependencies", {})
        )

        dependencies.update(
            package.get("devDependencies", {})
        )

        if "react" in dependencies:
            technologies.add("React")

        if "tailwindcss" in dependencies:
            technologies.add("Tailwind CSS")

        if "typescript" in dependencies:
            technologies.add("TypeScript")

        if "next" in dependencies:
            technologies.add("Next.js")

        if "vite" in dependencies:
            tools.add("Vite")

        if "eslint" in dependencies:
            tools.add("ESLint")

        if "prettier" in dependencies:
            tools.add("Prettier")

        if "vitest" in dependencies:
            tools.add("Vitest")

        if "jest" in dependencies:
            tools.add("Jest")

    return sorted(technologies), sorted(tools)


def create_badge(name):
    color, logo = BADGES.get(
        name,
        ("555555", "")
    )

    label = quote(name, safe="")
    logo_part = f"&logo={logo}&logoColor=white" if logo else ""

    return (
        f"![{name}]"
        f"(https://img.shields.io/badge/"
        f"{label}-{color}?style=for-the-badge{logo_part})"
    )


def generate_readme_section(technologies, tools):
    lines = []

    lines.append("### Frontend Development")
    lines.append("")

    if technologies:
        for item in technologies:
            lines.append(create_badge(item))
    else:
        lines.append("*Technologies will appear here automatically.*")

    lines.append("")
    lines.append("### Development Tools")
    lines.append("")

    if tools:
        for item in tools:
            lines.append(create_badge(item))
    else:
        lines.append("*Development tools will appear here automatically.*")

    return "\n".join(lines)


if __name__ == "__main__":

    technologies, tools = detect_technologies()

    output = generate_readme_section(
        technologies,
        tools
    )

    print("\nDetected Technologies:")
    print(output)

    with open(
        "detected_stack.md",
        "w",
        encoding="utf-8"
    ) as file:
        file.write(output)

    print("\nTechnology detection completed!")
