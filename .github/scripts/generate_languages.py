
import json
import os
import urllib.request
import urllib.error
from collections import defaultdict
from xml.sax.saxutils import escape

# -----------------------------------------
# GitHub Profile Configuration
# -----------------------------------------

USERNAME = "therishabhdev"
OUTPUT_FILE = "most-used-languages.svg"

# RishabhDev Academy colours
BACKGROUND = "#10172D"
CARD = "#17213A"
BLUE = "#315BFF"
PURPLE = "#8B5CF6"
CYAN = "#22D3EE"
WHITE = "#FFFFFF"
MUTED = "#AAB8D4"
TRACK = "#293653"

PALETTE = [
    BLUE,
    PURPLE,
    CYAN,
    "#FFD43B",
    "#F97316",
    "#22C55E",
    "#EC4899"
]


# -----------------------------------------
# 1. GitHub API Request
# -----------------------------------------

def github_request(url):

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "RishabhDev-Language-Stats"
    }

    token = os.environ.get("GITHUB_TOKEN")

    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(
        url,
        headers=headers
    )

    with urllib.request.urlopen(request, timeout=30) as response:

        return json.loads(
            response.read().decode("utf-8")
        )


# -----------------------------------------
# 2. Collect Languages From Repositories
# -----------------------------------------

def collect_languages():

    totals = defaultdict(int)

    page = 1

    while True:

        url = (
            f"https://api.github.com/users/{USERNAME}/repos"
            f"?type=owner&per_page=100&page={page}"
        )

        try:
            repos = github_request(url)

        except (urllib.error.URLError, ValueError) as error:

            raise RuntimeError(
                f"Could not fetch repositories: {error}"
            ) from error

        if not repos:
            break

        for repo in repos:

            # Ignore forks, archived repositories,
            # and the profile repository itself.

            if (
                repo.get("fork")
                or repo.get("archived")
                or repo.get("name") == USERNAME
            ):
                continue

            languages_url = repo.get("languages_url")

            if not languages_url:
                continue

            try:

                languages = github_request(languages_url)

                print(f"\nRepository: {repo['name']}")

                for language, size in languages.items():

                    print(f"  {language}: {size} bytes")

                    totals[language] += size

            except (urllib.error.URLError, ValueError) as error:

                print(
                    f"Could not read {repo['name']}: {error}"
                )

        if len(repos) < 100:
            break

        page += 1

    return sorted(
        totals.items(),
        key=lambda item: item[1],
        reverse=True
    )


# -----------------------------------------
# 3. Generate Custom SVG Language Card
# -----------------------------------------

def create_svg(languages):

    width = 900
    height = 430

    if not languages:

        raise RuntimeError(
            "No language data found in public repositories."
        )

    # Show top six languages
    top_languages = languages[:6]

    # Calculate total bytes of displayed languages
    total = sum(
        size for _, size in top_languages
    )

    if total <= 0:
        raise RuntimeError("Invalid language statistics.")

    parts = []

    # SVG Start
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
    )

    # Gradients and clipping
    parts.append("""
    <defs>

      <linearGradient id="heading" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#315BFF"/>
        <stop offset="100%" stop-color="#22D3EE"/>
      </linearGradient>

      <clipPath id="barClip">
        <rect x="55" y="174" width="790" height="18" rx="9"/>
      </clipPath>

    </defs>
    """)

    # Main background
    parts.append(
        f'<rect width="{width}" height="{height}" '
        f'rx="24" fill="{BACKGROUND}"/>'
    )

    # Border
    parts.append(
        f'<rect x="1" y="1" width="898" height="428" '
        f'rx="23" fill="none" stroke="#263653"/>'
    )

    # Heading
    parts.append(
        '<text x="55" y="58" fill="url(#heading)" '
        'font-family="Arial, sans-serif" font-size="29" '
        'font-weight="700">'
        'Most Used Languages'
        '</text>'
    )

    # Subtitle
    parts.append(
        f'<text x="55" y="91" fill="{MUTED}" '
        'font-family="Arial, sans-serif" font-size="13">'
        'A breakdown of languages across my public repositories'
        '</text>'
    )

    # Background progress bar
    parts.append(
        f'<rect x="55" y="174" width="790" height="18" '
        f'rx="9" fill="{TRACK}"/>'
    )

    # Language distribution bar
    x = 55

    parts.append('<g clip-path="url(#barClip)">')

    for index, (language, size) in enumerate(top_languages):

        percentage = size / total * 100

        segment_width = 790 * percentage / 100

        color = PALETTE[
            index % len(PALETTE)
        ]

        parts.append(
            f'<rect x="{x:.2f}" y="174" '
            f'width="{segment_width:.2f}" '
            f'height="18" fill="{color}"/>'
        )

        x += segment_width

    parts.append('</g>')

    # Language details positions
    positions = [
        (55, 250),
        (470, 250),
        (55, 315),
        (470, 315),
        (55, 380),
        (470, 380)
    ]

    # Display language names and percentages
    for index, (language, size) in enumerate(top_languages):

        px, py = positions[index]

        percentage = size / total * 100

        color = PALETTE[
            index % len(PALETTE)
        ]

        # Language colour indicator
        parts.append(
            f'<circle cx="{px + 9}" cy="{py - 5}" '
            f'r="7" fill="{color}"/>'
        )

        # Language name
        parts.append(
            f'<text x="{px + 27}" y="{py}" '
            f'fill="{WHITE}" '
            f'font-family="Arial, sans-serif" '
            f'font-size="17" font-weight="600">'
            f'{escape(language)}'
            f'</text>'
        )

        # Language percentage
        parts.append(
            f'<text x="{px + 27}" y="{py + 23}" '
            f'fill="{MUTED}" '
            f'font-family="Arial, sans-serif" '
            f'font-size="14">'
            f'{percentage:.2f}%'
            f'</text>'
        )

    # SVG End
    parts.append('</svg>')

    # Save generated SVG
    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(parts))

    print(f"\nSuccessfully generated {OUTPUT_FILE}")


# -----------------------------------------
# 4. Main Program
# -----------------------------------------

if __name__ == "__main__":

    print("Collecting GitHub repository languages...")

    language_data = collect_languages()

    print("\nDetected Languages:")

    for language, size in language_data:

        print(f"{language}: {size} bytes")

    create_svg(language_data)

    print("\nLanguage statistics updated successfully!")
