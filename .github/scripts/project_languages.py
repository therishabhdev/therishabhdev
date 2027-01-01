
from github_api import github_request


# =========================================
# 1. Detect Languages Used in a Repository
# =========================================

def get_project_languages(project):

    owner = project["owner"]["login"]
    repository = project["name"]

    url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/languages"
    )

    try:

        data = github_request(url)

        # Sort languages by code size.

        sorted_languages = sorted(
            data.items(),
            key=lambda item: item[1],
            reverse=True
        )

        # Return the three most-used languages.

        languages = [
            language
            for language, size in sorted_languages[:3]
        ]

        print(
            f"Detected languages for {repository}: "
            f"{', '.join(languages) if languages else 'None'}"
        )

        return languages

    except RuntimeError as error:

        print(
            f"Language detection failed for "
            f"{repository}: {error}"
        )

        return []
