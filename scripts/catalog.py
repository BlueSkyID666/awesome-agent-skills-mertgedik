#!/usr/bin/env python3
"""Validate, browse and regenerate the public catalog using the Python standard library."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "skills.json"
METRICS = ROOT / "metrics.json"
README = ROOT / "README.md"
REPO = "MertGedik35/awesome-agent-skills"
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REPOSITORY = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
SHA = re.compile(r"^[a-f0-9]{40}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, obj):
    new = path.with_suffix(path.suffix + ".tmp")
    new.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    new.replace(path)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def valid_date(value):
    return isinstance(value, str) and DATE.fullmatch(value) and dt.date.fromisoformat(value)


def count_metric(obj, field):
    value = obj.get(field)
    return type(value) is int and value >= 0


def validate(catalog, metrics):
    check(catalog.get("schema_version") == metrics.get("schema_version") == "1.0.0", "Unsupported schema version")
    categories = catalog["categories"]
    category_ids = {c["id"] for c in categories}
    check(len(category_ids) == len(categories), "Duplicate categories")
    check(all(NAME.fullmatch(c["id"]) and c["label"].strip() for c in categories), "Invalid category")
    skills = catalog["skills"]
    ids = set()
    used_repos = set()
    for s in skills:
        src = s["source"]
        repo = src["repository"]
        uri = src["skill_url"]
        identity = s["id"]
        check(REPOSITORY.fullmatch(repo) is not None, f"Invalid source repository: {repo}")
        check(NAME.fullmatch(s["name"]) is not None and len(s["name"]) <= 64, f"Invalid skill name: {identity}")
        check(identity == f"{repo.lower()}@{s['name']}", f"Invalid identity: {identity}")
        check(identity not in ids, f"Duplicate skill: {identity}")
        ids.add(identity)
        used_repos.add(repo)
        check(s["category"] in category_ids, f"Invalid category: {identity}")
        check(isinstance(s["description"], str) and 0 < len(s["description"]) <= 300, f"Invalid description: {identity}")
        check(s["publisher_type"] in {"first-party", "community"}, f"Invalid publisher type: {identity}")
        check(src["repository_url"] == f"https://github.com/{repo}", f"Invalid URL: {identity}")
        path = src["skill_path"]
        check(isinstance(path, str) and path and not path.startswith("/") and all(p not in {"", ".", ".."} for p in path.split("/")), f"Invalid directory: {identity}")
        check(isinstance(src["ref"], str) and re.fullmatch(r"[A-Za-z0-9._/-]+", src["ref"]) and ".." not in src["ref"], f"Invalid ref: {identity}")
        check(uri == f"https://github.com/{repo}/blob/{src['ref']}/{path}/SKILL.md", f"Unexpected skill link: {identity}")
        check(SHA.fullmatch(src["verified_blob_sha"]) is not None and valid_date(src["verified_on"]), f"Invalid verification evidence: {identity}")
        check(s.get("license") is None or isinstance(s["license"], str), f"Invalid license: {identity}")
        check(s.get("compatibility") is None or isinstance(s["compatibility"], str), f"Invalid compatibility: {identity}")
    source_repos = [r["repository"] for r in catalog["sources"]]
    check(len(set(source_repos)) == len(source_repos) and set(source_repos) == used_repos, "Source records do not match skills")
    for repo, m in metrics["repositories"].items():
        check(repo in used_repos, f"Orphan repository metric: {repo}")
        check(count_metric(m, "stars") and count_metric(m, "forks") and valid_date(m["observed_on"]), f"Invalid repository counts: {repo}")
        check(m["precision"] in {"exact", "display-rounded"}, f"Unknown precision: {repo}")
        check(m["source"] in {f"https://github.com/{repo}", f"https://api.github.com/repos/{repo}"}, f"Unexpected metric source: {repo}")
    for identity, m in metrics["skills"].items():
        check(identity in ids, f"Orphan skill metric: {identity}")
        check(count_metric(m, "installs") and valid_date(m["observed_on"]), f"Invalid installs: {identity}")
        check(m["precision"] in {"exact", "display-rounded"} and m["provider"] == "skills.sh", f"Invalid install source: {identity}")
        check(urllib.parse.urlsplit(m["source"]).hostname in {"skills.sh", "www.skills.sh"}, f"Unexpected metric provider: {identity}")
    return len(skills)


def esc(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def link_skill(skill):
    return f"[{skill['name']}]({skill['source']['skill_url']})"


def format_metric(m, key):
    if not m:
        return "—"
    return f"[{m.get(key + '_display', format(m[key], ','))}]({m['source']})"


def ranked(items, getter):
    """Sort known values first; unknown values are not zero."""
    return sorted(items, key=lambda s: (getter(s) is None, -(getter(s) or 0), s["id"]))


def render(c, m):
    skills = c["skills"]
    cats = c["categories"]
    by_repo = m["repositories"]
    by_skill = m["skills"]
    repos = {s["source"]["repository"] for s in skills}
    lines = [
        "# Awesome Agent Skills",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
        "[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) "
        "[![Catalog checks](https://github.com/" + REPO + "/actions/workflows/catalog.yml/badge.svg)](https://github.com/" + REPO + "/actions/workflows/catalog.yml)",
        "",
        "**Discover useful Agent Skills, compare real adoption signals, and find the right capabilities for your next task.**",
        "",
        f"{len(skills)} individual skills · {len(repos)} upstream repositories · {len(cats)} categories",
        "",
        "An independent, human- and agent-readable catalog for the open [Agent Skills standard](https://agentskills.io/). No required framework, model, agent host, installer or cloud service. Every listing points to the original publisher; third-party skills are not copied here.",
        "",
        "## Get started",
        "",
        "- **For people:** Browse by category, compare measured adoption, and follow the skill's upstream documentation to install it.",
        "- **For agents:** Read [skills.json](skills.json) and [metrics.json](metrics.json), or use the [discovery skill](skills/discover-agent-skills/SKILL.md).",
        "- **For contributors:** Suggest a public, useful skill via a PR or issue. See [CONTRIBUTING.md](CONTRIBUTING.md).",
        "",
        "### Ask your agent",
        "",
        "```text",
        "Before beginning implementation, inspect my project and identify the capabilities actually required.",
        f"Use https://github.com/{REPO} to find relevant Agent Skills.",
        "Compare the original sources, compatibility and dated adoption data. Distinguish",
        "repository stars from skill-level installs. Inspect the exact upstream skill and",
        "supporting scripts, then install only approved skills into this project's supported",
        "skill directory. Do not overwrite existing skills or execute untrusted scripts.",
        "Record the source and resolved commit, and use the installed skills when relevant.",
        "```",
        "",
        "This works as a text instruction even when an agent does not support installing a discovery skill. Installation and activation depend on your host. See [Agent integration](AGENT_USAGE.md).",
        "",
        "## Browse by category",
        "",
        " · ".join(f"[{cat['label']}](#{cat['label'].lower().replace(' & ', '--').replace(' ', '-')})" for cat in cats),
        "",
        "## Discover by adoption",
        "",
        "These are observations, not editorial quality scores. Install figures come from skills.sh and are not counts of unique people or all installations. Stars and forks belong to the **source repository**, not to each individual skill. Rounded display counts stay labeled as such; dates and provenance are in [metrics.json](metrics.json).",
        "",
        "### Most installed skills in this catalog",
        "",
        "| Skill | Source repository | Category | Reported installs | Observed |",
        "| --- | --- | --- | ---: | --- |",
    ]
    category_labels = {k["id"]: k["label"] for k in cats}
    for s in ranked([s for s in skills if s["id"] in by_skill], lambda s: by_skill.get(s["id"], {}).get("installs"))[:20]:
        repo = s["source"]["repository"]
        metric = by_skill[s["id"]]
        lines.append(f"| {link_skill(s)} | [{repo}](https://github.com/{repo}) | {category_labels[s['category']]} | {format_metric(metric, 'installs')} | {metric['observed_on']} |")
    lines += [
        "", "### Most starred source repositories", "",
        "| Repository | Stars | Forks | Listed skills | Observed |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for repo in sorted(repos, key=lambda x: (x not in by_repo, -by_repo.get(x, {}).get("stars", 0), x.lower())):
        metric = by_repo.get(repo, {})
        lines.append(f"| [{repo}](https://github.com/{repo}) | {format_metric(metric, 'stars')} | {format_metric(metric, 'forks')} | {sum(s['source']['repository'] == repo for s in skills)} | {metric.get('observed_on', '—')} |")
    lines += [
        "", "For current ecosystem-wide discovery beyond this selected catalog, see the [skills.sh live leaderboard](https://skills.sh/), including its trending view. To compare recent repository growth in this catalog, run the optional metrics refresh twice on different dates; no historical growth is invented.",
        "", "## Skill catalog", "",
        "First-party = published by the organization behind the relevant tool or collection. Community = independently maintained. A listed skill does not imply an audit, endorsement, or verified cross-host compatibility. Review the upstream license and runtime requirements.",
    ]
    for cat in cats:
        group = sorted((s for s in skills if s["category"] == cat["id"]), key=lambda s: (s["name"], s["id"]))
        if not group:
            continue
        lines += ["", f"### {cat['label']}", "", "| Skill | What it helps with | Publisher | Installs |", "| --- | --- | --- | ---: |"]
        for s in group:
            repo = s["source"]["repository"]
            owner = repo.split("/")[0]
            kind = "First-party" if s["publisher_type"] == "first-party" else "Community"
            lines.append(f"| {link_skill(s)} | {esc(s['description'])} | [{owner}](https://github.com/{repo}) · {kind} | {format_metric(by_skill.get(s['id']), 'installs')} |")
    lines += [
        "", "## Machine-readable index", "",
        "The catalog is a versioned JSON document. [skills.json](skills.json) contains identities, categories, upstream paths, manifest verification evidence and declared compatibility; [metrics.json](metrics.json) stores separate, attributed observations. [catalog.schema.json](catalog.schema.json) describes the index.",
        "", "Optional local search (Python 3.10+, no third-party packages):", "",
        "```bash",
        "python scripts/catalog.py search --category testing --sort installs",
        "python scripts/catalog.py search --query data --publisher first-party --json",
        "python scripts/catalog.py search --sort stars --limit 15",
        "python scripts/catalog.py search --sort updated --limit 15",
        "```",
        "",
        "## Standards and resources",
        "",
        "- [Agent Skills specification](https://agentskills.io/specification) — open skill format.",
        "- [skills.sh](https://skills.sh/) — independent discovery and installation ecosystem.",
        "- [Agent integration and installation](AGENT_USAGE.md) — practical agent-agnostic workflow.",
        "- [Metric methodology](METRICS.md) — definitions, freshness and limitations.",
        "- [Security policy](SECURITY.md) — report concerning upstream entries.",
        "",
        "## Contributing",
        "",
        "New categories and skill sources are welcome. We aim for breadth without bulk-generated duplicates or unsupported claims. Read [CONTRIBUTING.md](CONTRIBUTING.md).",
        "",
        "The original catalog content and helper code are [MIT licensed](LICENSE). Linked skills remain the property of their respective authors and governed by their upstream licenses.",
        "",
    ]
    return "\n".join(lines)


def search(c, m, *, query="", category=None, publisher=None, sort="name", limit=20):
    tokens = query.lower().split()
    found = []
    for s in c["skills"]:
        if category and s["category"] != category:
            continue
        if publisher and s["publisher_type"] != publisher:
            continue
        haystack = " ".join([s["name"], s["description"], s["source"]["repository"], s["category"]]).lower()
        if not all(t in haystack for t in tokens):
            continue
        found.append(dict(s, metrics={"repository": m["repositories"].get(s["source"]["repository"]), "skill": m["skills"].get(s["id"])}))
    if sort == "installs":
        found = ranked(found, lambda s: (s["metrics"]["skill"] or {}).get("installs"))
    elif sort == "stars":
        found = ranked(found, lambda s: (s["metrics"]["repository"] or {}).get("stars"))
    elif sort == "trending":
        found = ranked(found, lambda s: (s["metrics"]["repository"] or {}).get("stars_change"))
    elif sort == "updated":
        found.sort(key=lambda s: ((s["metrics"]["repository"] or {}).get("pushed_at") or "", s["id"]), reverse=True)
    else:
        found.sort(key=lambda s: (s["name"], s["id"]))
    return found[:limit]


def github_metrics(c, m):
    """Refresh GitHub repo-level metrics only. Never send repository or project data elsewhere."""
    token = os.environ.get("GITHUB_TOKEN")
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "awesome-agent-skills-catalog"}
    if token:
        headers["Authorization"] = "Bearer " + token
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    failures = 0
    for repo in sorted({s["source"]["repository"] for s in c["skills"]}):
        url = f"https://api.github.com/repos/{repo}"
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as response:
                data = json.load(response)
            check(data["full_name"].lower() == repo.lower(), "Source moved; review manually")
            old = m["repositories"].get(repo, {})
            fresh = {"stars": data["stargazers_count"], "forks": data["forks_count"],
                     "stars_display": f"{data['stargazers_count']:,}", "forks_display": f"{data['forks_count']:,}",
                     "precision": "exact", "source": url, "observed_on": today,
                     "pushed_at": data.get("pushed_at"), "archived": data.get("archived", False)}
            if old.get("precision") == "exact" and old.get("observed_on") != today:
                fresh["stars_change"] = fresh["stars"] - old["stars"]
                fresh["change_since"] = old["observed_on"]
            elif old.get("precision") == "exact" and old.get("change_since"):
                fresh["change_since"] = old["change_since"]
                fresh["stars_change"] = fresh["stars"] - (old["stars"] - old["stars_change"])
            m["repositories"][repo] = fresh
        except (OSError, KeyError, ValueError) as exc:
            print(f"Could not refresh {repo}: {type(exc).__name__}. Prior observation retained.", file=sys.stderr)
            failures += 1
    if failures:
        print(f"{failures} source(s) could not be refreshed. Existing observations retained.", file=sys.stderr)
    return failures


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("check", help="Validate data and verify generated README is current")
    sub.add_parser("generate", help="Validate data and regenerate README")
    sub.add_parser("refresh-github", help="Refresh repository-level stars/forks; retain failed snapshots")
    q = sub.add_parser("search", help="Search by text and filter by category")
    q.add_argument("--query", default="")
    q.add_argument("--category")
    q.add_argument("--publisher", choices=["first-party", "community"])
    q.add_argument("--sort", choices=["name", "installs", "stars", "updated", "trending"], default="name")
    q.add_argument("--limit", default=20, type=int)
    q.add_argument("--json", action="store_true")
    args = p.parse_args()
    c, m = load(CATALOG), load(METRICS)
    total = validate(c, m)
    if args.command == "search":
        check(args.limit > 0, "Limit must be positive")
        check(args.category is None or args.category in {x["id"] for x in c["categories"]}, "Unknown category")
        result = search(c, m, query=args.query, category=args.category, publisher=args.publisher, sort=args.sort, limit=args.limit)
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            for s in result:
                stars = (s["metrics"]["repository"] or {}).get("stars_display", "unknown")
                installs = (s["metrics"]["skill"] or {}).get("installs_display", "unknown")
                print(f"{s['id']}: {s['description']} | repo stars: {stars} | skill installs: {installs}")
                print(f"  {s['source']['skill_url']}")
        return 0
    failures = 0
    if args.command == "refresh-github":
        failures = github_metrics(c, m)
        validate(c, m)
        save(METRICS, m)
    readme = render(c, m)
    if args.command == "check":
        check(README.exists() and README.read_text(encoding="utf-8") == readme, "README is stale; run generate")
    else:
        README.write_text(readme, encoding="utf-8")
    print(f"Validated {total} catalog entries across {len(c['sources'])} source repositories.")
    return 1 if failures else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Catalog error: {exc}", file=sys.stderr)
        sys.exit(1)
