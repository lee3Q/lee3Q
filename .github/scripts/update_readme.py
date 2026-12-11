#!/usr/bin/env python3
"""Refresh the profile's public merged-PR links and contribution counts."""

from __future__ import annotations

import json
import os
import re
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

USERNAME = "lee3Q"
FLAGSHIP_REPO = "Q00/ouroboros"
SEARCH_QUERY = f"is:pr author:{USERNAME} is:merged is:public -user:{USERNAME}"

# These projects have curated evidence in addition to their live PR history.
FEATURED_REPOS = {
    "Yeachan-Heo/gajae-code": (
        "Gajae Code",
        "Improved event-stream parsing, retry handling, and cancellation.",
        (7597, 7588, 7347),
    ),
    "duke-git/lancet": (
        "Lancet",
        "Buffered settlement channels in Go promise combinators.",
        (428,),
    ),
    "lz4/lz4": (
        "LZ4",
        "Fixed CLI pass-through and propagated benchmark output failures.",
        (2062, 2177),
    ),
}

FEATURED_ONE_OFFS = ("python-pillow/Pillow", "dexie/Dexie.js", "sqlfluff/sqlfluff")


def get_github_token() -> str | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    try:
        return subprocess.check_output(
            ["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL
        ).strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def gh_api_get(url: str, token: str | None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-readme-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch_merged_prs(token: str | None) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for page in range(1, 11):
        parameters = urllib.parse.urlencode({
            "q": SEARCH_QUERY,
            "per_page": 100,
            "page": page,
            "sort": "created",
            "order": "asc",
        })
        data = gh_api_get(f"https://api.github.com/search/issues?{parameters}", token)
        if data["incomplete_results"] or data["total_count"] > 1000:
            raise RuntimeError("GitHub search did not return a complete PR history")
        items.extend(data["items"])
        if len(items) >= data["total_count"] or len(data["items"]) < 100:
            break
    if len(items) != data["total_count"] or len({pr["id"] for pr in items}) != len(items):
        raise RuntimeError("GitHub search results changed during pagination")
    return items


def markdown_text(value: str) -> str:
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", value)


def merged_pr_link(repo: str, count: int) -> str:
    query = urllib.parse.quote(f"is:pr author:{USERNAME} is:merged")
    label = "merged PR" if count == 1 else "merged PRs"
    return f"[{count} {label}](https://github.com/{repo}/pulls?q={query})"


def details(summary: str, lines: list[str]) -> str:
    return "\n".join(["<details>", f"<summary>{summary}</summary>", "", *lines, "", "</details>"])


def build_sections(items: list[dict[str, Any]]) -> dict[str, str]:
    by_repo: dict[str, dict[int, dict[str, Any]]] = {}
    for pr in items:
        repo = pr["repository_url"].removeprefix("https://api.github.com/repos/")
        by_repo.setdefault(repo, {})[pr["number"]] = pr

    if FLAGSHIP_REPO not in by_repo:
        raise RuntimeError(f"No merged PRs found for {FLAGSHIP_REPO}")

    recurring = sorted(
        (repo for repo in by_repo if repo != FLAGSHIP_REPO and len(by_repo[repo]) > 1),
        key=lambda repo: (-len(by_repo[repo]), repo.lower()),
    )
    featured = []
    other_recurring = []
    for repo in recurring:
        prs = by_repo[repo]
        count = merged_pr_link(repo, len(prs))
        if repo in FEATURED_REPOS:
            name, summary, selected = FEATURED_REPOS[repo]
            links = " · ".join(
                f"[#{number}]({prs[number]['html_url']})" for number in selected if number in prs
            )
            evidence = f" {links}" if links else ""
            featured.append(
                f"- **[{name}](https://github.com/{repo})** · {count}\n\n"
                f"  {summary}{evidence}"
            )
        else:
            other_recurring.append(f"- **{markdown_text(repo.split('/')[1])}** · {count}")
    if other_recurring:
        featured.extend(["", details("More projects with recurring contributions", other_recurring)])

    one_offs = []
    other_one_offs = []
    for repo in sorted(by_repo, key=lambda repo: repo.split("/")[1].lower()):
        if repo == FLAGSHIP_REPO or len(by_repo[repo]) != 1:
            continue
        pr = next(iter(by_repo[repo].values()))
        name = markdown_text(repo.split("/")[1])
        entry = f"- **{name}** · [{markdown_text(pr['title'])}]({pr['html_url']})"
        if repo in FEATURED_ONE_OFFS:
            one_offs.append(entry)
        else:
            other_one_offs.append(entry)
    if other_one_offs:
        one_offs.extend(["", details("More projects with one merged PR", other_one_offs)])

    search_url = f"https://github.com/search?q={urllib.parse.quote(SEARCH_QUERY)}&type=pullrequests"
    return {
        "AUTO-SUMMARY": (
            f"[{len(items)} public merged PRs across {len(by_repo)} repositories]({search_url})"
            " outside my personal GitHub namespace."
        ),
        "AUTO-PRIMARY": (
            f"{merged_pr_link(FLAGSHIP_REPO, len(by_repo[FLAGSHIP_REPO]))} in Ouroboros"
            " · [Project architecture](https://github.com/Q00/ouroboros/blob/main/docs/how-ouroboros-works.md)"
        ),
        "AUTO-RECURRING": "\n\n".join(featured),
        "AUTO-ONE-OFF": "\n".join(one_offs),
    }


def replace_marker_block(content: str, marker: str, body: str) -> str:
    pattern = rf"(<!-- {marker}:START -->).*?(<!-- {marker}:END -->)"
    updated, matches = re.subn(
        pattern, lambda match: f"{match[1]}\n{body}\n{match[2]}", content, flags=re.DOTALL
    )
    if matches != 1:
        raise RuntimeError(f"Expected one {marker} block, found {matches}")
    return updated


def main() -> None:
    readme_path = Path(__file__).resolve().parents[2] / "README.md"
    original = readme_path.read_text(encoding="utf-8")
    updated = original
    for marker, body in build_sections(fetch_merged_prs(get_github_token())).items():
        updated = replace_marker_block(updated, marker, body)
    if updated != original:
        readme_path.write_text(updated, encoding="utf-8")
        print("Updated README.md")
    else:
        print("README.md is already up to date")


if __name__ == "__main__":
    main()
