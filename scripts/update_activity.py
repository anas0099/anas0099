"""Rewrite the open-source activity block in README.md from the GitHub API.

Lists my pull requests to public repositories I don't own, grouped by
repository. Closed-without-merge PRs are left out. Runs daily from
.github/workflows/activity.yml; also works locally with GITHUB_TOKEN set.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import OrderedDict

USER = "anas0099"
README = os.path.join(os.path.dirname(__file__), "..", "README.md")
START, END = "<!-- activity:start -->", "<!-- activity:end -->"


def search_prs():
    query = f"is:pr author:{USER} is:public -user:{USER}"
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
        {"q": query, "per_page": 100, "sort": "created", "order": "desc"}
    )
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)["items"]


def render(items):
    groups = OrderedDict()
    merged = open_ = 0
    for pr in items:
        repo = pr["repository_url"].split("/repos/", 1)[1]
        if pr["pull_request"].get("merged_at"):
            state = "MERGED"
            merged += 1
        elif pr["state"] == "open":
            state = "OPEN"
            open_ += 1
        else:
            continue
        line = f"- [#{pr['number']} {pr['title']}]({pr['html_url']}) `{state}`"
        groups.setdefault(repo, []).append(line)

    total = merged + open_
    out = [f"**{total} pull requests** to repositories I don't own · {merged} merged · {open_} open", ""]
    for repo, lines in groups.items():
        out += [f"**[{repo}](https://github.com/{repo})**", ""] + lines + [""]
    out.append("<sub>Updated daily from the GitHub API by a workflow in this repo.</sub>")
    return "\n".join(out)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    block = f"{START}\n\n{render(search_prs())}\n\n{END}"
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if new == text:
        print("no change")
        return 0
    with open(README, "w", encoding="utf-8") as f:
        f.write(new)
    print("README updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
