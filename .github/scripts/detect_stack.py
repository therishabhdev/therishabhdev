import json
import os
import urllib.request
import base64

USERNAME = "therishabhdev"
TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "GitHub-Technology-Detector"
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


def github_api(url):
    request = urllib.request.Request(url, headers=HEADERS)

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
        content = base64.b64decode(data["content"]).decode("utf-8")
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

        dependencies.update(package.get("dependencies", {}))
        dependencies.update(package.get("devDependencies", {}))

        if "react" in dependencies:
            technologies.add("React")

        if "tailwindcss" in dependencies:
            technologies.add("Tailwind CSS")

        if "vite" in dependencies:
            tools.add("Vite")

        if "eslint" in dependencies:
            tools.add("ESLint")

        if "prettier" in dependencies:
            tools.add("Prettier")

        if "typescript" in dependencies:
            technologies.add("TypeScript")

        if "next" in dependencies:
            technologies.add("Next.js")

        if "vitest" in dependencies:
            tools.add("Vitest")

        if "jest" in dependencies:
            tools.add("Jest")

    return sorted(technologies), sorted(tools)


def generate_readme_section(technologies, tools):
    lines = []

    lines.append("### Frontend Development")
    lines.append("")

    for item in technologies:
        lines.append(f"- {item}")

    lines.append("")
    lines.append("### Development Tools")
    lines.append("")

    for item in tools:
        lines.append(f"- {item}")

    return "\n".join(lines)


if __name__ == "__main__":
    technologies, tools = detect_technologies()

    output = generate_readme_section(
        technologies,
        tools
    )

    print("\nDetected Technologies:")
    print(output)

    with open("detected_stack.md", "w", encoding="utf-8") as file:
        file.write(output)
