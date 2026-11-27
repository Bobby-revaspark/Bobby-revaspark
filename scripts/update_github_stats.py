"""Refresh the profile card with public counts for the repository owner."""

import json
import os
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

CARD = Path(__file__).resolve().parents[1] / "assets" / "github.svg"


def render_card(repositories, followers):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="153" viewBox="0 0 920 153" font-family="monospace" role="img" aria-labelledby="title desc">
  <title id="title">GitHub activity</title>
  <desc id="desc">Public repositories: {repositories}. Followers: {followers}.</desc>
  <rect width="920" height="153" fill="#0c1412"/>
  <path d="M0 0H920" stroke="#70f5a3" stroke-width="3"/>
  <rect x=".5" y=".5" width="919" height="152" fill="none" stroke="#294737"/>
  <text x="35" y="63" fill="#70f5a3" font-size="38" font-weight="800">$ github activity</text>
  <text x="37" y="115" fill="#dbf5e7" font-size="19">Public repositories</text>
  <text x="258" y="115" fill="#70f5a3" font-size="30" font-weight="800">{repositories}</text>
  <text x="485" y="115" fill="#dbf5e7" font-size="19">Followers</text>
  <text x="610" y="115" fill="#70f5a3" font-size="30" font-weight="800">{followers}</text>
</svg>
"""


def main():
    owner = quote(os.environ["GITHUB_REPOSITORY_OWNER"], safe="")
    request = Request(
        f"https://api.github.com/users/{owner}",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
        },
    )
    with urlopen(request, timeout=20) as response:
        profile = json.load(response)

    repositories = int(profile["public_repos"])
    followers = int(profile["followers"])
    CARD.write_text(render_card(f"{repositories:,}", f"{followers:,}"), encoding="utf-8")


if __name__ == "__main__":
    main()
