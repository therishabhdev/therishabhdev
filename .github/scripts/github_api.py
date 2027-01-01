import json
import os
import urllib.error
import urllib.parse
import urllib.request


# =========================================
# 1. GitHub Configuration
# =========================================

USERNAME = "therishabhdev"

TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": USERNAME,
}

if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"


# =========================================
# 2. GitHub API Request Handler
# =========================================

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

        raise RuntimeError(
            f"GitHub API error {error.code}: {error.reason}"
        ) from error

    except urllib.error.URLError as error:

        raise RuntimeError(
            f"GitHub connection error: {error.reason}"
        ) from error

    except json.JSONDecodeError as error:

        raise RuntimeError(
            f"Invalid GitHub API response: {error}"
        ) from error


# =========================================
# 3. Get Featured Repositories
# =========================================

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

    data = github_request(url)

    projects = data.get("items", [])

    print(
        f"Found {len(projects)} featured projects."
    )

    return projects


# =========================================
# 4. Get All Public Repositories
# =========================================

def get_all_public_projects():

    projects = []

    page = 1

    while True:

        params = urllib.parse.urlencode({
            "type": "owner",
            "sort": "updated",
            "direction": "desc",
            "per_page": 100,
            "page": page
        })

        url = (
            f"https://api.github.com/users/{USERNAME}/repos?"
            f"{params}"
        )

        repositories = github_request(url)

        if not repositories:
            break

        for repository in repositories:

            # Ignore forks, archived repositories,
            # and the profile repository itself.

            if (
                repository.get("fork")
                or repository.get("archived")
                or repository.get("private")
                or repository.get("name") == USERNAME
            ):
                continue

            projects.append(repository)

        if len(repositories) < 100:
            break

        page += 1

    print(
        f"Found {len(projects)} public project repositories."
    )

    return projects
