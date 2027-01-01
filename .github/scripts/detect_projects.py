from pathlib import Path

from github_api import (
    get_featured_projects,
    get_all_public_projects
)

from project_languages import get_project_languages
from generate_projects_svg import generate_svg


# =========================================
# 1. Prepare Featured Projects
# =========================================

def prepare_projects(projects):

    prepared_projects = []

    for project in projects:

        repository_name = project.get(
            "name",
            "Unnamed"
        )

        print(
            f"Detecting technologies for: {repository_name}"
        )

        languages = get_project_languages(project)

        project["_languages"] = languages

        prepared_projects.append(project)

    return prepared_projects


# =========================================
# 2. Main Function
# =========================================

def main():

    print("\nGenerating GitHub Project Dashboard...\n")

    # Fetch only repositories with featured topic.

    print("Fetching featured repositories...")

    featured_projects = get_featured_projects()

    featured_projects = prepare_projects(
        featured_projects
    )

    # Fetch all eligible public repositories.

    print("\nFetching all public repositories...")

    all_projects = get_all_public_projects()

    # Generate dashboard SVG.

    root = Path(__file__).resolve().parents[2]

    output_file = root / "featured-projects.svg"

    generate_svg(
        featured_projects,
        all_projects,
        output_file
    )

    print("\n===================================")
    print("GitHub Project Dashboard Generated")
    print("===================================")

    print(
        f"Featured projects: {len(featured_projects)}"
    )

    print(
        f"All public projects: {len(all_projects)}"
    )

    print(
        f"Output file: {output_file}"
    )


# =========================================
# 3. Entry Point
# =========================================

if __name__ == "__main__":

    main()
